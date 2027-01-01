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
from urllib.parse import urljoin, urlparse

import requests

from .collect import BING_RSS, HEADERS, RSS_URL, _TextExtractor, parse_bing
from .config import COMPANIES, PRIMARY_DOMAINS, TRACKING_START
from .llm import QuotaExhausted, call_llm
from .validate import (_STOP, _overlap, _same_cp, _words, is_duplicate, quote_in_text, source_tier)

PROMPTS = Path(__file__).resolve().parents[2] / "prompts"
REASON_CODES = {"DUPLICATE", "WRONG_COMPANY", "RESULTS_NO_AI", "RECOGNITION", "INTERNAL",
                "NO_AI_ANGLE", "UNVERIFIABLE", "BUNDLE", "OUT_OF_WINDOW"}
WIRE = re.compile(r"PRNewswire|\(BUSINESS WIRE\)|GLOBE ?NEWSWIRE", re.I)
MONTHS = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct",
                                      "nov", "dec"), 1)}


NOT_READABLE = ("msn.com", "news.google.com")      # pages built by script: no text without a browser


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


def dateline(text: str) -> str:
    """The date a wire release gives itself: 'SYDNEY, Dec. 7, 2026 /PRNewswire/ --'."""
    wire = r"(?:/[^/\n]{0,20}PRNewswire[^/\n]{0,10}/|\(BUSINESS WIRE\)|\(GLOBE ?NEWSWIRE\))"
    m = re.search(r"([^\n]{0,80}20\d\d)[\s,\u2013\u2014-]{0,4}" + wire, text[:2500], re.I)
    found = dates_in(m.group(1)) if m else set()
    return found.pop() if len(found) == 1 else ""


def short_dates_in(text: str, published: str) -> set[str]:
    """Dates written without a year ('on January 28'), read as the last such day before the article."""
    if not published:
        return set()
    pub, out = date.fromisoformat(published), set()
    mon = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
    pairs = [(m, d) for m, d in re.findall(rf"\b{mon}\s+(\d{{1,2}})(?:st|nd|rd|th)?\b(?!,?\s+20\d\d)", text, re.I)]
    pairs += [(m, d) for d, m in re.findall(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+{mon}(?!\w|,?\s+20\d\d)", text, re.I)]
    for m, d in pairs:
        for y in (pub.year, pub.year - 1):
            try:
                day = date(y, MONTHS[m.lower()], int(d))
            except ValueError:
                continue
            if day <= pub:
                out.add(day.isoformat())
                break
    return out


@dataclass
class Page:
    url: str
    title: str = ""
    published: str = ""      # from the page's own metadata
    text: str = ""
    official: bool = False   # company or partner newsroom, wire service, filing, or a copy of a wire release
    links: list[tuple[str, str]] = field(default_factory=list)   # headlines on the page that lead to other pages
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
    links, seen = [], set()
    for href, label in re.findall(r'<a\s[^>]*?href="([^"#]+)"[^>]*>(.*?)</a>', body, re.S | re.I):
        label = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", label))).strip()
        link = urljoin(url, html.unescape(href))
        if len(label) >= 35 and link.startswith("https://") and link not in seen and link != url:
            seen.add(link)
            links.append((label[:160], link))
    return Page(url=url, links=links, title=re.sub(r"\s+", " ", html.unescape(t.group(1))).strip()[:200] if t else "",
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
        out += [{"title": a.title, "source": a.source, "date": a.published,
                 "url": "" if urlparse(a.url).netloc.endswith(NOT_READABLE) else a.url}
                for a in parse_bing("", r.content)[:10]]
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
        out += extra[:25]
    except (requests.RequestException, ET.ParseError):
        pass
    return out


def related(label: str, ev: dict) -> bool:
    """Is this headline about the event? It shares the partner's name, or two distinctive words."""
    drop = _STOP | set(_words(ev["company"])) | {"ai", "new", "agentic", "partners", "partnership", "launches"}
    words = set(_words(label)) - drop
    initials = re.compile(r"\b[A-Z][A-Z&]{2,}\b")           # NHS, ABB, HPE
    short = set(initials.findall(ev["headline"])) - {a.upper() for a in COMPANIES[ev["company"]]} - {"GCC", "CEO", "USD"}
    if short & set(initials.findall(label)):
        return True
    cp = {w for w in _words(re.sub(r"\(.*?\)", "", ev.get("counterparty") or "")) if len(w) > 1} - drop - {"group", "inc"}
    return bool(cp & words) or len((set(_words(ev["headline"])) - drop) & words) >= 2


def same_story(a: str, b: str, ev: dict) -> bool:
    """Two headlines about one announcement: they share words beyond the names of the firm and its partner."""
    drop = _STOP | set(_words(" ".join([ev["company"], *COMPANIES[ev["company"]], ev.get("counterparty") or ""])))
    wa, wb = set(_words(a)) - drop, set(_words(b)) - drop
    return len(wa & wb) >= 2 and len(wa & wb) / max(1, min(len(wa), len(wb))) >= 0.4


def is_official(url: str) -> bool:
    return source_tier(url) == "Primary" or "pr-newswire" in url or "business-wire" in url


def official_dates(hits: dict[str, dict], ev: dict) -> dict[str, dict]:
    """Dates at which the firm, its partner or a wire service itself published a headline about the event
    (their sites often block automated reading, but the news index still shows the headline and date)."""
    names = [a.lower() for a in COMPANIES[ev["company"]] if len(a) > 3]
    names += [ev["company"].lower(), "newswire", "business wire"]
    cp = re.sub(r"\(.*?\)", "", ev.get("counterparty") or "").strip().lower()
    names += [cp] if len(cp) > 3 else []
    return {h["date"]: h for h in hits.values() if h["date"] and related(h["title"], ev)
            and (is_official(h["url"]) or any(n in h["source"].lower() for n in names))}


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


def _alike(a: dict, b: dict) -> bool:
    return (_same_cp(a.get("counterparty") or "", b.get("counterparty") or "") or _overlap(a, b) >= 0.25
            or is_duplicate(a, [b]))


def _near(a: dict, b: dict, days: int) -> bool:
    try:
        return abs((date.fromisoformat(a["event_date"]) - date.fromisoformat(b["event_date"])).days) <= days
    except (KeyError, ValueError):
        return False


def rare_words(text: str, memory: dict) -> set[str]:
    """Names that single out one story ('hypervault', 'resonance'): long words the tracker's other events hardly use."""
    rows = memory["published"] + memory["decided"]
    used: dict[str, int] = {}
    for r in rows:
        for w in set(_words(f"{r.get('headline', '')} {r.get('summary', '')}")):
            used[w] = used.get(w, 0) + 1
    return {w for w in _words(text) if len(w) >= 7 and w.isalpha() and used.get(w, 0) <= 1}


def reported_dates(hits: dict[str, dict], ev: dict) -> set[str]:
    """Dates on which at least two different outlets ran a headline naming the firm, the partner and the story."""
    seen: dict[str, set[str]] = {}
    for h in hits.values():
        if h["date"] and related(h["title"], ev):
            seen.setdefault(h["date"], set()).add(h["source"].lower())
    return {d for d, who in seen.items() if len(who) >= 2}


def check_finish(ans: dict, ev: dict, pages: dict[str, Page], memory: dict, searches: int,
                 today: date | None = None, hits: dict[str, dict] | None = None) -> list[str]:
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
            elif not _alike(ev, o):
                if not _near(ev, o, 30):
                    bad.append(f"{o['event_id']} (\"{o.get('headline')}\") is worded differently and far apart in time. "
                               f"If it is the same announcement, give the same answer again")
        proof = list(official_dates(hits or {}, ev).values())
        if code == "UNVERIFIABLE" and (proof or is_official(ev.get("source_url") or "")):
            where = f"\"{proof[0]['title']}\" ({proof[0]['source']}, {proof[0]['date']})" if proof else ev["source_url"]
            bad.append(f"an official announcement exists: {where}. A page that does not open is not an unverifiable "
                       f"event: recommend \"ask\" and point the analyst to it")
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
    if cp and not any(w in full.lower() for w in _words(cp) if len(w) > 1 and w not in _STOP | {"group", "inc", "u.k", "us"}):
        bad.append(f"the page does not mention {cp}: it may be another announcement")
    try:
        d = datetime.strptime(ans.get("event_date") or "", "%Y-%m-%d").date()
    except ValueError:
        return bad + ["event_date must be YYYY-MM-DD"]
    if d > today:
        bad.append("event_date is in the future")
    if d < TRACKING_START:
        bad.append("event_date is before 1 June 2025: reject as OUT_OF_WINDOW")
    if d.isoformat() not in dates_in(page.text) | short_dates_in(page.text, page.published) | {page.published} \
            | set(official_dates(hits or {}, ev)) | reported_dates(hits or {}, ev):
        bad.append(f"the page does not show {d.isoformat()} as its date (published: {page.published or 'not shown'})")
    own = dateline(page.text)
    if own and own != d.isoformat():
        bad.append(f"the release itself is dated {own}: use that date")
    role = (ans.get("ai_role") or "").lower()
    if role not in ("central", "supporting", "positioning"):
        bad.append("ai_role must be central, supporting or positioning")
    elif role == "positioning":
        bad.append("AI is only positioning here: reject as NO_AI_ANGLE")
    elif role == "supporting":
        bad.append("AI is not central to this move: recommend \"ask\" and say what the analyst should weigh")
    fixed = {**ev, "event_date": d.isoformat(), "source_url": page.url}
    twin = next((o for o in memory["published"] if is_duplicate(fixed, [o])), None)
    if twin:
        bad.append(f"it looks like a repeat of {twin['event_id']} (\"{twin['headline']}\"): reject as DUPLICATE, "
                   f"or ask the analyst if it is different")
    return bad


def second_look(ans: dict, ev: dict, pages: dict[str, Page], hits: dict[str, dict], searches: int,
                memory: dict | None = None) -> str:
    """Questions a careful analyst would ask before approving. Each is put to the agent once; it may then
    improve its answer or confirm it."""
    page = pages.get(ans.get("source_url") or "")
    if ans.get("recommendation") != "approve" or not page:
        return ""
    tried = set(pages)
    mine = [h for h in hits.values() if related(h["title"], ev)
            and any(re.search(rf"(?<![A-Za-z]){re.escape(a)}(?![A-Za-z])", h["title"]) for a in COMPANIES[ev["company"]])]
    memory = memory or {"published": [], "decided": []}
    names = rare_words(f"{ev['headline']} {ev.get('summary', '')}", memory) if memory["published"] else set()
    age = lambda h: (date.fromisoformat(ans["event_date"]) - date.fromisoformat(h["date"])).days
    early = sorted((h for h in mine if h["date"] and h["date"] < ans["event_date"]
                    and (age(h) <= 60 or names & set(_words(h["title"])))), key=lambda h: h["date"])
    # an official release states its own date; an earlier blog or teaser does not change it
    partner = {w for w in _words(re.sub(r"\(.*?\)", "", ev.get("counterparty") or "")) if len(w) > 1} - _STOP - {"group", "inc"}
    early = [h for h in early if same_story(h["title"], page.title or ev["headline"], ev)
             and (not partner or partner & set(_words(h["title"])))
             or names & set(_words(h["title"]))]
    if early and not (page.official and ans["event_date"] in {dateline(page.text)} | dates_in(page.text) | {page.published}):
        h = early[0]
        if h["date"] in official_dates(hits, ev):
            return (f"An earlier article exists: {h['date']} \"{h['title']}\", published by {h['source']} itself. "
                    f"That is the announcement date: finish again with event_date {h['date']}.")
        return (f"An earlier article exists: {h['date']} \"{h['title']}\" ({h['source']}). If it is the same "
                f"announcement, the date should be {h['date']} or earlier: open "
                f"{h['url'] or 'a page about it'} and correct your answer. If not, finish again.")
    told = f"{page.title} {ans.get('reason', '')} {ans.get('evidence_quote', '')}"
    for o in memory["published"]:
        if o["company"] == ev["company"] and _near({"event_date": ans["event_date"]}, o, 45):
            same = rare_words(o["headline"], memory) & set(_words(told)) - {w for n in COMPANIES[ev["company"]] for w in _words(n)}
            if not _near({"event_date": ans["event_date"]}, o, 10):
                same -= set(_words(ev.get("counterparty") or ""))   # a later deal with the same partner is normal
            if same:
                return (f"A repeat? {o['event_id']} \"{o['headline']}\" ({o['event_date']}) is already published and also "
                        f"about {', '.join(sorted(same))}. If it is the same announcement, reject as DUPLICATE of "
                        f"{o['event_id']}. If not, finish again.")
    if not page.official:
        better = next((h for h in hits.values() if h["url"] and h["url"] not in tried and is_official(h["url"])
                       and related(h["title"], ev)), None)
        if better:
            return f"Your source is a media article, but this looks like the official release: open {better['url']}."
        if searches < 2:
            return ("Your source is a media article. Search once more with the partner's name and the words "
                    "\"press release\" to find the official release. If there is none, finish again.")
    return ""


def _rank(hits: list[dict], ev: dict) -> list[dict]:
    """Best first: official, then the same story as the event, then the earliest; unreadable ones last."""
    return sorted(hits, key=lambda h: (not h["url"], not is_official(h["url"]),
                                       not same_story(h["title"], ev["headline"], ev), h["date"] or "9"))


def _hit(h: dict) -> str:
    return (f"- {h['date'] or 'no date'} | {h['source']}{' [OFFICIAL]' if is_official(h['url']) else ''} | {h['title']} | "
            f"{h['url'] or '(cannot be opened, date only)'}")


def _page_text(page: Page, ev: dict, shown: set[str]) -> str:
    """What the agent is shown of a page; links about the event become pages it may open."""
    if page.error:
        return page.error
    links = [(t, u) for t, u in page.links if related(t, ev)][:6]
    shown |= {u for _, u in links}
    return (f"Title: {page.title}\nPublished: {page.published or 'not shown'}\n"
            f"Official release or wire copy: {'yes' if page.official else 'no'}\n"
            f"Date the release gives itself: {dateline(page.text) or 'none'}\n"
            f"Other dates in the text: {', '.join(sorted(dates_in(page.text))[:6]) or 'none'}\n"
            f"<page>\n{page.text[:3500]}\n</page>"
            + ("\nRelated links on the page:\n" + "\n".join(f"- {t} | {u}" for t, u in links) if links else ""))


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
    searches, sent_back, nudge = 1, 0, ""      # the opening search counts as the first
    hits_seen: dict[str, dict] = {}
    insisted, doubt = ("", ""), ""
    asked: set[str] = set()
    best: tuple[dict, str] | None = None      # last answer that passed every check

    def status() -> str:
        good = [f"- read: {u} (published {p.published or 'not shown'}, {'official' if p.official else 'media'})"
                for u, p in pages.items() if not p.error]
        fail = [f"- failed, do not try again: {u}" for u, p in pages.items() if p.error]
        return "\n".join(good + fail) or "- no page opened yet"
    others = {**memory, "waiting": [r for r in memory["waiting"] if r["event_id"] != ev["event_id"]]}
    event_text = "\n".join(f"{k}: {ev.get(k) or '-'}" for k in
                           ("event_id", "company", "event_type", "event_date", "counterparty", "headline",
                            "summary", "deal_value_usd_m", "strategic_theme", "source_name", "source_url",
                            "evidence_quote", "checks"))
    near = "\n".join(find_records(f"{ev['headline']} {ev.get('counterparty', '')} {ev.get('summary', '')}",
                                  company, others)) or "(none)"
    partner = re.sub(r"\(.*?\)", "", ev.get("counterparty") or "").strip()
    opening: dict[str, dict] = {}
    for q in dict.fromkeys([ev["headline"][:120], f"{company} {partner or ev['headline'][:60]} press release"]):
        opening.update({h["url"] or h["title"]: h for h in search(q)})
    near_hits = _rank([h for h in opening.values() if related(h["title"], ev)], ev)[:16]
    hits_seen.update({h["url"] or h["title"]: h for h in near_hits})
    shown |= {h["url"] for h in near_hits if h["url"]}
    history.append("[0] Opening search, done for you:\n" + ("\n".join(map(_hit, near_hits)) or "No related results."))
    article = open_page(ev["source_url"], company)        # the article the pipeline read, also free
    pages[ev["source_url"]] = article
    history.append("[0] The article this event came from:\n" + _page_text(article, ev, shown))
    parts = dict(today=today.isoformat(), judgment=judgment, event=event_text, records=near,
                 precedents=find_precedents(ev, others) or "(none)")
    decide = (PROMPTS / "verification_decide.md").read_text(encoding="utf-8")
    repeats, closing, problem = 0, False, ""
    for step in range(1, max_steps + 1):
        left = max_steps - step + 1
        closing = closing or left <= 2
        prompt = (decide.format(**parts, history="\n\n".join(history), status=status(), problem=problem) if closing else
                  template.format(**parts, max_steps=max_steps, history="\n\n".join(history), steps_left=left - 2,
                                  nudge=nudge, status=status()))
        if pause:
            time.sleep(pause)
        res.steps = step
        try:
            turn = _as_dict(llm(prompt, max_tokens=4096, thinking="medium", temperature=0.4 if repeats else 0))
        except (ValueError, KeyError) as exc:      # unreadable answer: let it try again
            history.append(f"[{step}] Your last answer was not valid JSON ({type(exc).__name__}). Return only JSON.")
            continue
        if closing and "recommendation" in turn:   # the closing form returns the answer itself
            turn = {"action": "finish", "input": turn}
        action, inp = str(turn.get("action") or ""), _as_dict(turn.get("input"))
        key = json.dumps([action, inp], sort_keys=True)
        label = f"[{step}] {action} {json.dumps(inp, ensure_ascii=False)[:300]}"
        if closing and action != "finish":
            repeats += 1
            continue
        if action != "finish" and (key in done or (action == "open" and inp.get("url") in pages)
                                   or (action == "search" and searches >= 4)):
            if best and not best[1].startswith(("An earlier article", "A repeat?")):
                break         # going round in circles with a proven answer in hand: stop here
            repeats += 1
            closing = repeats >= 2 or (action == "search" and searches >= 4)
            history.append(f"{label}\nNot done again: the result is above. Open a page you have not read, or `finish`.")
            res.trace.append("repeated an action")
            continue
        done.add(key)

        if action == "search":
            q = str(inp.get("query") or "")[:150]
            hits = _rank(search(q), ev)[:14]
            searches += 1
            shown |= {h["url"] for h in hits if h["url"]}
            hits_seen.update({h["url"] or h["title"]: h for h in hits})
            body = "\n".join(map(_hit, hits)) or "No results."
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
                history.append(f"{label}\n{_page_text(page, ev, shown)}")
                res.trace.append(f"opened {host}" + (" (official release)" if page.official else ""))
        elif action == "records":
            q = str(inp.get("query") or "")[:150]
            history.append(f"{label}\n" + ("\n".join(find_records(q, company, others)) or "No matching records."))
            res.trace.append(f"checked the tracker for \"{q}\"")
        elif action == "finish":
            ans = {k: str(v if v is not None else "").strip() for k, v in inp.items()}
            bad = check_finish(ans, ev, pages, others, searches, today, hits_seen)
            claim = (ans.get("reason_code"), ans.get("duplicate_of"))
            if bad and claim == insisted and all("worded differently" in b for b in bad):
                bad, doubt = [], f"worded differently from {ans['duplicate_of']}, please compare"
            insisted = claim
            twin = next((r for k in ("published", "waiting", "decided") for r in others[k]
                         if r["event_id"] == ans.get("duplicate_of")), None)
            if not bad and ans.get("reason_code") == "DUPLICATE" and twin and not _alike(ev, twin):
                doubt = f"worded differently from {ans['duplicate_of']}, please compare"
            if bad and not best and left > 1 and sent_back < 2:
                sent_back += 1
                problem = f"\nYour last answer was not accepted: {'; '.join(bad)}. Correct exactly that.\n"
                history.append(f"{label}\nNot accepted by the checks: {'; '.join(bad)}. Fix it, or use \"ask\".")
                res.trace.append(f"answer sent back: {'; '.join(bad)}")
                continue
            look = "" if bad else second_look(ans, ev, pages, hits_seen, searches, others)
            if not bad:
                best = (ans, look)
            elif best:        # a later attempt failed: keep the answer that was proven
                ans, look = best
                bad = []
            kind = look[:25]
            if look and kind not in asked and left > 2:
                asked.add(kind)
                history.append(f"{label}\nBefore this goes to the analyst: {look}")
                res.trace.append(f"second look: {look[:160]}")
                continue
            return _close(res, ans, pages, bad, look, doubt)
        else:
            history.append(f"{label}\nUnknown action. Use search, open, records or finish.")
    if best:
        return _close(res, best[0], pages, [], best[1])
    res.reason = res.reason or "The agent used all its steps without a provable answer."
    res.checks = res.checks or "no accepted answer"
    return res


def _close(res: Result, ans: dict, pages: dict[str, Page], bad: list[str], look: str, doubt: str = "") -> Result:
    _fill(res, ans, pages, bad)
    if look.startswith(("An earlier article", "A repeat?")):
        doubt = re.split(r"\. (?:If it is|That is)", look)[0]
    if doubt and not bad:
        res.checks = "checks passed; note: " + doubt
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
        if page.official and source_tier(page.url) != "Primary":     # a wire release copied on another site
            m = WIRE.search(page.text[:1500])
            wire = ("Business Wire" if m and "BUSINESS" in m[0].upper() else
                    "GlobeNewswire" if m and "GLOBE" in m[0].upper() else "PR Newswire")
            site = re.sub(r"^(PR ?Newswire|Business ?Wire|GlobeNewswire)\s*(via|/|,|-)?\s*", "", res.source_name, flags=re.I)
            res.source_name = f"{wire} via {site or urlparse(page.url).netloc.removeprefix('www.')}"
    if res.recommendation == "approve":
        res.event_date, res.evidence_quote = ans["event_date"], ans.get("evidence_quote", "")


__all__ = ["investigate", "check_finish", "parse_page", "dates_in", "find_records", "Result", "Page",
           "QuotaExhausted"]
