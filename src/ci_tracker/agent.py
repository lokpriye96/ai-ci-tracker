"""Step 4 - Verify: one AI agent that checks each waiting event before the analyst sees it.

The rest of the pipeline is a fixed workflow. This step is an agent: it gets a goal (find the original
announcement, recommend a decision) and chooses its own next action, in a loop, from four tools:
search, open, records, finish.

Three layers keep it honest:
  1. the agent recommends, using the analyst's written judgment and his past decisions as precedents;
  2. plain code checks the recommendation (page really opened, quote really on it, date really supported,
     duplicate ID real). A failed check goes back to the agent once, then to the analyst as "ask";
  3. only the analyst publishes. Nothing here writes to the published database.

Built for a free API tier: a cap on steps per event and calls per run. When the quota ends, the agent
stops cleanly and the remaining events wait for the next run.
"""
from __future__ import annotations

import html
import json
import re
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse

import requests

from .collect import BING_RSS, HEADERS, RSS_URL, _TextExtractor, parse_bing
from .config import COMPANIES, PRIMARY_DOMAINS, TRACKING_START
from .llm import QuotaExhausted, call_llm
from .validate import (_STOP, _overlap, _same_cp, _words, is_duplicate, quote_in_text, source_tier)

PROMPTS = Path(__file__).resolve().parents[2] / "prompts"
REASON_CODES = {"DUPLICATE", "WRONG_COMPANY", "RESULTS_NO_AI", "RECOGNITION", "INTERNAL",
                "NO_AI_ANGLE", "UNVERIFIABLE", "BUNDLE", "OUT_OF_WINDOW"}
WIRE = re.compile(r"/\s*PRNewswire\s*/|\(BUSINESS WIRE\)|GLOBE ?NEWSWIRE|\(ANTARA/PRNewswire\)|PRNewswire", re.I)
MONTHS = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct",
                                      "nov", "dec"), 1)}


# ---------------------------------------------------------------- reading pages

def dates_in(text: str) -> set[str]:
    """Every full date written in the text, as ISO dates ('Oct. 14, 2025', '14 October 2025', '2025-10-14')."""
    out = set()

    def add(y, m, d):
        try:
            out.add(date(int(y), int(m), int(d)).isoformat())
        except ValueError:
            pass
    for y, m, d in re.findall(r"\b(20\d\d)-(\d\d)-(\d\d)", text):
        add(y, m, d)
    mon = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
    for m, d, y in re.findall(rf"\b{mon}\s+(\d{{1,2}})(?:st|nd|rd|th)?,?\s+(20\d\d)", text, re.I):
        add(y, MONTHS[m.lower()], d)
    for d, m, y in re.findall(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+{mon},?\s+(20\d\d)", text, re.I):
        add(y, MONTHS[m.lower()], d)
    return out


@dataclass
class Page:
    url: str
    title: str = ""
    published: str = ""      # from the page's own metadata
    text: str = ""
    official: bool = False   # company or partner newsroom, wire service, filing, or a copy of a wire release
    error: str = ""


def parse_page(url: str, body: str, company: str) -> Page:
    """Title, published date and the part of the text that is about the company."""
    meta = re.findall(r'"datePublished"\s*:\s*"([^"]+)"', body)
    meta += re.findall(r'(?:article:published_time|name="(?:publish-?date|date|pubdate)")"?\s+content="([^"]+)"', body, re.I)
    meta += re.findall(r'<time[^>]+datetime="([^"]+)"', body, re.I)
    published = next((d for m in meta for d in sorted(dates_in(html.unescape(m)))), "")
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    ex = _TextExtractor()
    ex.feed(body)
    full = html.unescape(ex.text())
    # start just before the first paragraph that names the company, so menus do not use up the space
    hits = [m.start() for a in COMPANIES.get(company, [company])
            for m in re.finditer(rf"(?<![A-Za-z]){re.escape(a)}(?![A-Za-z])", full)]
    paras = [h for h in hits if len(full[full.rfind("\n", 0, h) + 1:(full.find("\n", h) + 1 or len(full))]) > 120]
    start = max(0, full.rfind("\n", 0, min(paras)) - 200) if paras else 0
    text = full[start:start + 5000]
    return Page(url=url, title=re.sub(r"\s+", " ", html.unescape(t.group(1))).strip()[:200] if t else "",
                published=published, text=text,
                official=source_tier(url) == "Primary" or bool(WIRE.search(full[start:start + 1500])))


def fetch_page(url: str, company: str) -> Page:
    try:
        r = requests.get(url, headers=HEADERS, timeout=25, allow_redirects=True)
        if r.status_code != 200:
            return Page(url=url, error=f"page not available (HTTP {r.status_code})")
        page = parse_page(url, r.text, company)
    except requests.RequestException as exc:
        return Page(url=url, error=f"page not available ({type(exc).__name__})")
    if len(page.text) < 200:
        page.error = "page opened but has no readable text"
    return page


def search_web(query: str) -> list[dict]:
    """News search: openable results first, then extra headlines that only help with dating."""
    out = []
    try:
        r = requests.get(BING_RSS, params={"q": query, "format": "rss", "setlang": "en-gb"},
                         headers=HEADERS, timeout=30)
        r.raise_for_status()
        out += [{"title": a.title, "source": a.source, "date": a.published, "url": a.url}
                for a in parse_bing("", r.content)[:8]]
    except (requests.RequestException, ET.ParseError):
        pass
    try:
        r = requests.get(RSS_URL.format(q=requests.utils.quote(query)), headers=HEADERS, timeout=30)
        r.raise_for_status()
        extra = []
        for it in ET.fromstring(r.content).iter("item"):
            d = sorted(dates_in(it.findtext("pubDate") or ""))
            extra.append({"title": html.unescape(it.findtext("title") or "")[:140], "source": it.findtext("source") or "",
                          "date": d[0] if d else "", "url": ""})
        out += sorted(extra[:20], key=lambda x: x["date"] or "9")[:5]
    except (requests.RequestException, ET.ParseError):
        pass
    return out


# ---------------------------------------------------------------- the tracker's own memory

def _line(r: dict, status: str) -> str:
    return (f"{r['event_id']} [{status}] {r.get('event_date', '')} {r.get('event_type', '')}: {r.get('headline', '')}"
            + (f" (with {r['counterparty']})" if r.get("counterparty") else ""))


def find_records(query: str, company: str, memory: dict, limit: int = 8) -> list[str]:
    """This firm's events that share the most words with the query."""
    drop = _STOP | set(_words(company)) | {"ai"}
    want = set(_words(query)) - drop
    scored = []
    for status, rows in (("published", memory["published"]), ("waiting", memory["waiting"]),
                         ("decided", memory["decided"])):
        for r in rows:
            if r.get("company") != company:
                continue
            have = set(_words(f"{r.get('headline', '')} {r.get('summary', '')} {r.get('counterparty', '')}")) - drop
            n = len(want & have)
            if n:
                label = status if status != "decided" else f"decided: {r.get('action', '')}, {r.get('reason', '')}"
                scored.append((n / (len(want) or 1), _line(r, label)))
    return [s for _, s in sorted(scored, key=lambda x: -x[0])[:limit]]


def find_precedents(ev: dict, memory: dict, limit: int = 5) -> str:
    """Past decisions by the analyst on the most similar cases, across all firms."""
    rej = [r for r in memory["decided"] if r.get("action") == "Rejected at review"]
    score = lambda r: (_overlap(ev, r) + 0.15 * (r.get("event_type") == ev.get("event_type")))
    top = [f"- REJECTED \"{r['headline']}\": {r['reason']}" for r in sorted(rej, key=score, reverse=True)[:limit]]
    same = [r for r in memory["published"] if r.get("strategic_theme") == ev.get("strategic_theme")]
    top += [f"- APPROVED \"{r['headline']}\" ({r['event_type']}, {r['source_tier'].lower()} source)"
            for r in sorted(same, key=score, reverse=True)[:3]]
    return "\n".join(top)


# ---------------------------------------------------------------- the loop

@dataclass
class Result:
    event_id: str
    recommendation: str = "ask"
    reason_code: str = ""
    duplicate_of: str = ""
    event_date: str = ""
    source_name: str = ""
    source_url: str = ""
    source_tier: str = ""
    evidence_quote: str = ""
    reason: str = ""
    checks: str = ""
    steps: int = 0
    trace: list[str] = field(default_factory=list)


def check_finish(ans: dict, ev: dict, pages: dict[str, Page], memory: dict, searches: int,
                 today: date | None = None) -> list[str]:
    """Plain-code checks on the agent's answer. An empty list means it may be shown to the analyst."""
    today = today or date.today()
    bad = []
    rec = ans.get("recommendation")
    if rec not in ("approve", "reject", "ask"):
        return ["recommendation must be approve, reject or ask"]
    if rec == "ask":
        return [] if ans.get("reason") else ["say what the analyst has to decide"]
    known = {r["event_id"]: r for k in ("published", "waiting", "decided") for r in memory[k]}
    if rec == "reject":
        code = ans.get("reason_code")
        if code not in REASON_CODES:
            bad.append(f"reason_code must be one of {', '.join(sorted(REASON_CODES))}")
        if code == "DUPLICATE":
            o = known.get(ans.get("duplicate_of") or "")
            if not o or o["event_id"] == ev["event_id"]:
                bad.append("duplicate_of is not an existing event ID")
            elif o.get("company") != ev["company"]:
                bad.append(f"{o['event_id']} belongs to {o.get('company')}, not {ev['company']}")
            elif not (_same_cp(ev.get("counterparty") or "", o.get("counterparty") or "")
                      or _overlap(ev, o) >= 0.25):
                bad.append(f"{o['event_id']} (\"{o.get('headline')}\") does not look like the same announcement")
        if code == "UNVERIFIABLE" and searches < 2:
            bad.append("search at least twice with different words before calling an event unverifiable")
        return bad
    # approve
    page = pages.get(ans.get("source_url") or "")
    if not page or page.error:
        return ["source_url must be a page you opened successfully"]
    full = f"{page.title}\n{page.text}"
    if not any(re.search(rf"(?<![A-Za-z]){re.escape(a)}(?![A-Za-z])", full) for a in COMPANIES[ev["company"]]):
        bad.append(f"the page does not name {ev['company']}")
    if not quote_in_text(ans.get("evidence_quote") or "", full) or len(_words(ans.get("evidence_quote") or "")) < 5:
        bad.append("evidence_quote is not copied exactly from that page (at least 5 words)")
    cp = re.sub(r"\(.*?\)", "", ev.get("counterparty") or "").strip()
    if cp and not any(w in full.lower() for w in _words(cp) if len(w) > 2 and w not in _STOP | {"group", "the", "inc"}):
        bad.append(f"the page does not mention {cp}: it may be another announcement")
    try:
        d = datetime.strptime(ans.get("event_date") or "", "%Y-%m-%d").date()
    except ValueError:
        return bad + ["event_date must be YYYY-MM-DD"]
    if d > today:
        bad.append("event_date is in the future")
    if d < TRACKING_START:
        bad.append("event_date is before 1 June 2025: reject as OUT_OF_WINDOW")
    if d.isoformat() not in dates_in(page.text) | {page.published}:
        bad.append(f"the page does not show {d.isoformat()} as its date (published: {page.published or 'not shown'})")
    fixed = {**ev, "event_date": d.isoformat(), "source_url": page.url}
    twin = next((o for o in memory["published"] if is_duplicate(fixed, [o])), None)
    if twin:
        bad.append(f"it looks like a repeat of {twin['event_id']} (\"{twin['headline']}\"): reject as DUPLICATE, "
                   f"or ask the analyst if it is different")
    return bad


def _as_dict(x) -> dict:
    return x if isinstance(x, dict) else {}


def investigate(ev: dict, memory: dict, max_steps: int = 8, llm=call_llm, search=search_web,
                open_page=fetch_page, pause: float = 0.0, today: date | None = None) -> Result:
    """Run the agent on one event. Raises QuotaExhausted so the caller can stop the whole run."""
    today = today or date.today()
    company = ev["company"]
    res = Result(event_id=ev["event_id"])
    template = (PROMPTS / "verification_agent.md").read_text(encoding="utf-8")
    judgment = (PROMPTS / "analyst_judgment.md").read_text(encoding="utf-8")
    shown = {ev["source_url"]}
    pages: dict[str, Page] = {}
    history: list[str] = []
    done: set[str] = set()
    searches, sent_back, nudge = 0, 0, ""
    others = {**memory, "waiting": [r for r in memory["waiting"] if r["event_id"] != ev["event_id"]]}
    event_text = "\n".join(f"{k}: {ev.get(k) or '-'}" for k in
                           ("event_id", "company", "event_type", "event_date", "counterparty", "headline",
                            "summary", "deal_value_usd_m", "strategic_theme", "source_name", "source_url",
                            "evidence_quote", "checks"))
    near = "\n".join(find_records(f"{ev['headline']} {ev.get('counterparty', '')} {ev.get('summary', '')}",
                                  company, others)) or "(none)"
    for step in range(1, max_steps + 1):
        left = max_steps - step + 1
        if left == 1:
            nudge = "This is your last step: you must use `finish` now."
        prompt = template.format(today=today.isoformat(), max_steps=max_steps, judgment=judgment,
                                 precedents=find_precedents(ev, others) or "(none)", event=event_text, records=near,
                                 history="\n\n".join(history) or "(nothing yet)", steps_left=left, nudge=nudge)
        if pause:
            time.sleep(pause)
        res.steps = step
        try:
            turn = _as_dict(llm(prompt, max_tokens=4096, thinking="medium"))
        except (ValueError, KeyError) as exc:      # unreadable answer: let it try again
            history.append(f"[{step}] Your last answer was not valid JSON ({type(exc).__name__}). Return only JSON.")
            continue
        action, inp = str(turn.get("action") or ""), _as_dict(turn.get("input"))
        key = json.dumps([action, inp], sort_keys=True)
        label = f"[{step}] {action} {json.dumps(inp, ensure_ascii=False)[:300]}"
        if key in done and action != "finish":
            history.append(f"{label}\nYou already did this. Choose a different action.")
            continue
        done.add(key)

        if action == "search":
            q = str(inp.get("query") or "")[:150]
            hits = search(q)
            searches += 1
            shown |= {h["url"] for h in hits if h["url"]}
            body = "\n".join(f"- {h['date'] or 'no date'} | {h['source']} | {h['title']} | "
                             f"{h['url'] or '(cannot be opened, date only)'}" for h in hits) or "No results."
            history.append(f"{label}\n{body}")
            res.trace.append(f"searched \"{q}\" ({len(hits)} results)")
        elif action == "open":
            url = str(inp.get("url") or "")
            host = urlparse(url).netloc.lower()
            own = url.startswith("https://") and any(host == d or host.endswith("." + d) for d in PRIMARY_DOMAINS)
            if url not in shown and not own:
                history.append(f"{label}\nNot opened: only URLs you were shown can be opened.")
                continue
            if source_tier(url) == "Blocked":
                history.append(f"{label}\nNot opened: this site is not an accepted source.")
                continue
            page = open_page(url, company)
            pages[url] = page
            if page.error:
                history.append(f"{label}\n{page.error}. Try another result.")
                res.trace.append(f"could not open {host}")
            else:
                history.append(f"{label}\nTitle: {page.title}\nPublished: {page.published or 'not shown'}\n"
                               f"Official release or wire copy: {'yes' if page.official else 'no'}\n"
                               f"Dates in text: {', '.join(sorted(dates_in(page.text))[:6]) or 'none'}\n"
                               f"<page>\n{page.text[:3500]}\n</page>")
                res.trace.append(f"opened {host}" + (" (official release)" if page.official else ""))
        elif action == "records":
            q = str(inp.get("query") or "")[:150]
            history.append(f"{label}\n" + ("\n".join(find_records(q, company, others)) or "No matching records."))
            res.trace.append(f"checked the tracker for \"{q}\"")
        elif action == "finish":
            ans = {k: str(v if v is not None else "").strip() for k, v in inp.items()}
            bad = check_finish(ans, ev, pages, others, searches, today)
            if bad and left > 1 and sent_back < 2:
                sent_back += 1
                history.append(f"{label}\nNot accepted by the checks: {'; '.join(bad)}. Fix it, or use \"ask\".")
                res.trace.append(f"answer sent back: {'; '.join(bad)}")
                continue
            _fill(res, ans, pages, bad)
            return res
        else:
            history.append(f"{label}\nUnknown action. Use search, open, records or finish.")
    res.reason = res.reason or "The agent used all its steps without a provable answer."
    res.checks = res.checks or "no accepted answer"
    return res


def _fill(res: Result, ans: dict, pages: dict[str, Page], bad: list[str]) -> None:
    res.recommendation = "ask" if bad else ans["recommendation"]
    res.reason = re.sub(r"\s+", " ", ans.get("reason", ""))[:300]
    res.checks = "; ".join(bad) if bad else "all checks passed"
    if res.recommendation == "reject":
        res.reason_code, res.duplicate_of = ans.get("reason_code", ""), ans.get("duplicate_of", "")
        if res.reason_code != "DUPLICATE":
            res.duplicate_of = ""
    page = pages.get(ans.get("source_url", ""))
    if page and not page.error:
        res.source_url, res.source_name = page.url, ans.get("source_name", "")
        res.source_tier = "Primary" if page.official else "Secondary"
    if res.recommendation == "approve":
        res.event_date, res.evidence_quote = ans["event_date"], ans.get("evidence_quote", "")


__all__ = ["investigate", "check_finish", "parse_page", "dates_in", "find_records", "Result", "Page",
           "QuotaExhausted"]
