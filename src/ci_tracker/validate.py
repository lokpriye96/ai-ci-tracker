"""Step 3 - Validate: the guard-rails that stop LLM errors reaching the database.

Every extracted event gets a list of `checks`. Hard failures reject the event;
soft failures send it to the human review queue. Only clean events are
marked "Verified" (passed rules); run_pipeline.py then holds them for analyst approval.
"""
from __future__ import annotations

import re
from datetime import date, datetime, timedelta
from urllib.parse import urlparse

from .config import (BLOCKED_DOMAINS, COMPANIES, EVENT_TYPES, PRIMARY_DOMAINS,
                     STRATEGIC_THEMES, TRACKING_START)


_STOP = {"the", "a", "an", "and", "of", "to", "in", "for", "with", "on", "its", "by", "as", "at",
         "is", "has", "will", "from", "that", "this", "it", "be", "are", "was"}


def _words(s: str) -> list[str]:
    return re.sub(r"[^a-z0-9$%.]+", " ", (s or "").lower()).split()


def canonical_company(name: str) -> str | None:
    n = (name or "").lower()
    for company, aliases in COMPANIES.items():
        if any(a.lower() in n for a in aliases):
            return company
    return None


def source_tier(url: str) -> str:
    host = urlparse(url or "").netloc.lower()
    if any(host.endswith(d) for d in BLOCKED_DOMAINS):
        return "Blocked"
    if any(host.endswith(d) for d in PRIMARY_DOMAINS):
        return "Primary"
    return "Secondary"


def quote_in_text(quote: str, text: str, min_overlap: float = 0.9) -> bool:
    """Anti-hallucination check: is the evidence quote really in the article?
    Allows for small punctuation/whitespace differences."""
    q, t = _words(quote), " ".join(_words(text))
    if not q or not t:
        return False
    if " ".join(q) in t:
        return True
    hits = sum(1 for w in q if w in t)
    return hits / len(q) >= min_overlap and len(q) >= 5


def validate_event(ev: dict, today: date | None = None) -> dict:
    """Return the event with `checks`, `validation_status` and `confidence` set."""
    today = today or date.today()
    hard, soft = [], []
    # LLMs sometimes return null or numbers; normalise every text field to a string
    for k in ("company", "event_date", "date_precision", "event_type", "counterparty",
              "counterparty_type", "headline", "summary", "strategic_theme", "industry_focus",
              "value_note", "evidence_quote", "confidence", "source_name", "source_url"):
        v = ev.get(k)
        ev[k] = "" if v is None else str(v).strip()

    company = canonical_company(ev.get("company", ""))
    if not company and not ev.get("company"):
        # the LLM left company blank: fall back to the competitor whose news query found the article
        company = canonical_company(str(ev.get("_article_company") or ""))
    if not company:
        hard.append("company not in tracked list")
    ev["company"] = company or ev.get("company", "")
    other = other_company_in_headline(ev) if company else None
    if other:
        # e.g. an article comparing TCS and HCLTech: the HCLTech news must not be filed under TCS
        hard.append(f"headline is about {other}, not {company}")

    if not ev["event_type"]:
        soft.append("event type missing")      # the model left it blank: a person decides, the story is not lost
    elif ev["event_type"] not in EVENT_TYPES:
        hard.append(f"unknown event_type '{ev.get('event_type')}'")

    try:
        d = datetime.strptime(ev.get("event_date", ""), "%Y-%m-%d").date()
        if d > today + timedelta(days=1):
            hard.append("event date is in the future")
        elif d < TRACKING_START:
            hard.append("event before tracking window")
    except (ValueError, TypeError):
        hard.append("event_date not YYYY-MM-DD")

    tier = source_tier(ev.get("source_url", ""))
    ev["source_tier"] = tier
    if not ev.get("source_url"):
        hard.append("no source URL")
    elif tier == "Blocked":
        hard.append("source domain not accepted")

    if ev.get("strategic_theme") not in STRATEGIC_THEMES:
        soft.append("theme outside taxonomy")

    article_text = ev.get("_article_text", "")
    if not article_text:
        soft.append("article text unavailable (headline only)")
    elif not quote_in_text(ev.get("evidence_quote", ""), article_text):
        soft.append("evidence quote not found in article (possible hallucination)")

    try:
        ev["deal_value_usd_m"] = (None if ev.get("deal_value_usd_m") in (None, "")
                                  else float(ev["deal_value_usd_m"]))
    except (TypeError, ValueError):
        ev["deal_value_usd_m"] = None
        soft.append("deal value not a number")
    if ev.get("deal_value_usd_m") is not None and not re.search(
            r"\$|usd|dollar", article_text, re.I):
        soft.append("USD value given but article shows no USD figure")

    if str(ev.get("confidence", "")).lower() == "low":
        soft.append("model confidence low")

    ev["checks"] = "; ".join(hard + soft) or "all checks passed"
    if hard:
        ev["validation_status"] = "Rejected"
    elif soft:
        ev["validation_status"] = "Needs review"
    else:
        ev["validation_status"] = "Verified"
    if ev["validation_status"] != "Verified" and ev.get("confidence") == "High":
        ev["confidence"] = "Medium"
    return ev


ONE_OFF_TYPES = {"Acquisition", "Investment", "Divestiture"}


# words too common in this domain to tell two announcements apart
_GENERIC = {"ai", "agentic", "genai", "generative", "new", "enterprise", "enterprises", "global", "unit",
            "engineering", "platform", "services", "deal", "multi", "year", "launches", "launch",
            "partners", "partner", "partnership", "announces", "unveils", "reports", "revenue", "s",
            "help", "helps", "q1", "q2", "q3", "q4"}


def _cp_aliases(cp: str) -> set[str]:
    """'Hewlett Packard Enterprise (HPE)' -> {'hewlett packard enterprise', 'hpe'} (name, bracket, initials)."""
    out = set()
    for part in re.split(r"[()]", (cp or "").lower()):
        p = re.sub(r"[^a-z0-9 ]+", " ", part).split()
        if p:
            out.add(" ".join(p))
            if len(p) >= 2:
                out.add("".join(w[0] for w in p))
    return {a for a in out if len(a) >= 2}


def _same_cp(a: str, b: str) -> bool:
    return any(x == y or (min(len(x), len(y)) >= 4 and (x in y or y in x))
               for x in _cp_aliases(a) for y in _cp_aliases(b))


def _money_m(r: dict) -> set[int]:
    """USD amounts in the headline and summary, in $M ('$3.1 billion' -> 3100)."""
    s = f"{r.get('headline', '')} {r.get('summary', '')}".lower()
    out = set()
    for m in re.finditer(r"(?:\$|usd|us\$)\s?([\d.,]+)\s*(billion|bn|b|million|mn|m)\b", s):
        try:
            v = float(m.group(1).replace(",", "").rstrip("."))
        except ValueError:
            continue
        out.add(round(v * (1000 if m.group(2).startswith("b") else 1)))
    return out


def _bigrams(r: dict) -> set[tuple[str, str]]:
    company_words = set(_words(str(r.get("company", ""))))
    w = [t.strip(".") for t in _words(f"{r.get('headline', '')} {r.get('summary', '')}")]
    skip = _STOP | company_words
    return {(x, y) for x, y in zip(w, w[1:])
            if x and y and x not in skip and y not in skip and not {x, y} <= _GENERIC}


def _value(r: dict) -> float | None:
    try:
        v = float(r.get("deal_value_usd_m") or 0)
    except (TypeError, ValueError):
        return None
    return v or None


def is_duplicate(ev: dict, existing: list[dict], window_days: int = 30) -> bool:
    """True when `ev` repeats an announcement already in `existing` (same company only).

    - a deal (acquisition, investment, divestiture) with the same counterparty happens once;
    - one source article with the same counterparty is one announcement;
    - a priced deal with the same counterparty and the same USD value is one deal, at any date;
    - same counterparty within 30 days, whatever type the model gave it ('Deal' vs 'Partnership');
      counterparty names match on full name, bracketed short name or initials (HPE);
    - two financial disclosures within 10 days are one results release, or within 90 days
      when they quote the same USD figure ($876M);
    - near-identical headline, or same type with matching summaries, within the window;
    - within 7 days, at least three shared distinctive two-word phrases ('forward deployed'),
      or, same type within 3 days, two phrases found in no other event ('project helix')."""
    try:
        d = datetime.strptime(ev["event_date"], "%Y-%m-%d").date()
    except (KeyError, ValueError, TypeError):
        return False
    cp = ev.get("counterparty") or ""
    head = set(_words(ev.get("headline", "")))
    pool = [o for o in existing if o.get("company") == ev.get("company")]
    phrase_df: dict = {}
    for o in pool + [ev]:
        for b in _bigrams(o):
            phrase_df[b] = phrase_df.get(b, 0) + 1
    ev_phrases = _bigrams(ev)
    ev_money = _money_m(ev)
    for old in pool:
        try:
            od = datetime.strptime(str(old["event_date"]), "%Y-%m-%d").date()
        except (KeyError, ValueError):
            continue
        gap = abs((od - d).days)
        same_cp = bool(cp and old.get("counterparty") and _same_cp(cp, str(old.get("counterparty"))))
        same_type = old.get("event_type") == ev.get("event_type")
        same_url = bool(ev.get("source_url")) and ev.get("source_url") == old.get("source_url")
        if same_cp and ev.get("event_type") in ONE_OFF_TYPES and old.get("event_type") in ONE_OFF_TYPES:
            return True
        if same_cp and same_url:
            return True
        if same_cp and _value(ev) and (_value(ev) == _value(old) or ev_money & _money_m(old)):
            return True   # a priced deal with one client is signed once, whenever an article repeats it
        if same_type and ev.get("event_type") == "Financial disclosure" and (
                gap <= 10 or (gap <= 90 and ev_money & _money_m(old))):
            return True
        if gap > window_days:
            continue
        if same_cp:
            return True
        old_head = set(_words(str(old.get("headline", ""))))
        overlap = len(head & old_head) / max(1, len(head | old_head))
        summ_a = set(_words(ev.get("summary", ""))) - _STOP
        summ_b = set(_words(str(old.get("summary", "")))) - _STOP
        summ_overlap = len(summ_a & summ_b) / max(1, min(len(summ_a), len(summ_b)))
        if overlap > 0.6 or (same_url and same_type):
            return True
        if same_type and gap <= 14 and summ_overlap >= 0.5:
            return True
        shared = {b for b in ev_phrases & _bigrams(old) if phrase_df.get(b, 0) <= 4}
        if gap <= 7 and len(shared) >= 3:
            return True
        if same_type and gap <= 3 and len({b for b in shared if phrase_df.get(b, 0) <= 2}) >= 2:
            return True
    return False


def other_company_in_headline(ev: dict) -> str | None:
    """Name of another tracked competitor the headline is about, when it never names `ev`'s own company."""
    head = str(ev.get("headline", ""))
    def named(aliases):
        return any(re.search(rf"(?<![A-Za-z]){re.escape(a)}(?![A-Za-z])", head,
                             0 if a.isupper() else re.I) for a in aliases)
    if named(COMPANIES.get(ev.get("company"), [])):
        return None
    for company, aliases in COMPANIES.items():
        if company != ev.get("company") and named(aliases):
            return company
    return None


def _overlap(a: dict, b: dict) -> float:
    """Share of the shorter event's distinctive words (headline + summary) found in the other."""
    drop = _STOP | set(_words(str(a.get("company", ""))))
    wa, wb = (set(_words(f"{r.get('headline', '')} {r.get('summary', '')}")) - drop for r in (a, b))
    return len(wa & wb) / max(1, min(len(wa), len(wb)))


def decided_before(ev: dict, decided: list[dict]) -> dict | None:
    """The past rejection or removal that `ev` repeats, if any.

    - the same article telling the same story again (at least half of the distinctive words match;
      another event from the same article is a new event and stays);
    - the same story from another site within 30 days of one the analyst rejected. Items rejected
      as "Not verifiable" are the exception: a new source may be the proof that was missing."""
    for old in decided:
        if old.get("company") != ev.get("company") or _overlap(ev, old) < 0.5:
            continue
        if old.get("source_url") and old.get("source_url") == ev.get("source_url"):
            return old
        if old.get("action") != "Rejected at review" or "not verifiable" in (old.get("reason") or "").lower():
            continue
        try:
            gap = abs((datetime.strptime(str(ev["event_date"]), "%Y-%m-%d")
                       - datetime.strptime(str(old["event_date"]), "%Y-%m-%d")).days)
        except (KeyError, ValueError):
            continue
        if gap <= 30:
            return old
    return None


def queue_repeats(queue: list[dict], db: list[dict]) -> dict[str, str]:
    """Undecided review-queue rows that repeat a published event or an earlier queue row,
    or that belong to another competitor. Returns {event_id: reason}. Rows that already
    carry an analyst decision or note (including 'Not applied: ...') are left for the analyst."""
    out, seen = {}, []
    for row in queue:
        if (row.get("decision") or "").strip() or (row.get("analyst_note") or "").strip():
            seen.append(row)
            continue
        other = other_company_in_headline(row)
        match = next((o for o in db if is_duplicate(row, [o])), None) or \
            next((o for o in seen if is_duplicate(row, [o])), None)
        if other:
            out[row["event_id"]] = f"Headline is about {other}, not {row.get('company')}"
        elif match:
            where = "published event" if match in db else "queue row"
            out[row["event_id"]] = f"Duplicate of {where} {match['event_id']}: {match.get('headline', '').strip()}"
        else:
            seen.append(row)
    return out
