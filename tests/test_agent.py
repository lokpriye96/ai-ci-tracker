"""Offline tests for the verification agent: a scripted model and fake pages, no network."""
import csv
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
from ci_tracker import agent as ag  # noqa: E402
from ci_tracker.llm import QuotaExhausted  # noqa: E402

TODAY = date(2027, 1, 1)
URL = "https://www.prnewswire.com/infosys-nhs.html"
TEXT = ("LONDON, Oct. 14, 2025 /PRNewswire/ -- Infosys today announced that it has been awarded a 15-year contract "
        "by the NHS Business Services Authority to deliver the Future NHS Workforce Solution with AI-driven tools.")
EV = {"event_id": "INF-019", "company": "Infosys", "event_date": "2026-01-13", "event_type": "Deal / GCC",
      "counterparty": "U.K. National Health Service", "headline": "Infosys signs $1.6B deal with U.K. NHS",
      "summary": "Infosys secured a $1.6-billion contract with the U.K. National Health Service.", "strategic_theme":
      "Large AI-led deal", "source_name": "CRN", "source_url": "https://www.crn.com/a", "evidence_quote": "", "checks": ""}
OLD = {"event_id": "INF-003", "company": "Infosys", "event_date": "2026-02-18", "event_type": "Launch",
       "counterparty": "", "headline": "Infosys unveils AI First Value Framework", "summary": "", "source_tier": "Primary",
       "strategic_theme": "Large AI-led deal", "source_url": "https://x.example/3"}
MEM = {"published": [OLD], "waiting": [EV], "decided": []}
GOOD = {"recommendation": "approve", "reason_code": "", "duplicate_of": "", "event_date": "2025-10-14", "source_url": URL,
        "source_name": "PR Newswire", "evidence_quote": "it has been awarded a 15-year contract by the NHS Business Services Authority",
        "ai_role": "central", "reason": "Original release found; the January article only mentioned the deal."}


def scripted(*turns):
    it = iter(turns)
    return lambda prompt, **kw: next(it)


def act(action, **inp):
    return {"thought": "t", "action": action, "input": inp}


def page(url, company):
    return ag.Page(url=url, title="Infosys chosen by NHSBSA", published="2025-10-14", text=TEXT, official=True)


def run(*turns, **kw):
    hits = [{"title": "Infosys chosen by NHSBSA", "source": "PR Newswire", "date": "2025-10-14", "url": URL}]
    return ag.investigate(EV, MEM, llm=scripted(*turns), search=lambda q: hits, open_page=page, today=TODAY, **kw)


def test_agent_finds_the_original_announcement():
    r = run(act("search", query="Infosys NHS contract"), act("open", url=URL), act("finish", **GOOD))
    assert (r.recommendation, r.event_date, r.source_url, r.source_tier) == ("approve", "2025-10-14", URL, "Primary")
    assert r.checks == "all checks passed" and r.steps == 3


@pytest.mark.parametrize("wrong, why", [
    ({"event_date": "2025-10-20"}, "does not show 2025-10-20"),
    ({"evidence_quote": "Infosys will replace every payroll system in the whole of Europe"}, "not copied exactly"),
    ({"source_url": "https://www.infosys.com/never-opened"}, "a page you opened"),
    ({"event_date": "2025-05-01"}, "before 1 June 2025"),
    ({"ai_role": "positioning"}, "reject as NO_AI_ANGLE"),
])
def test_an_unproven_answer_never_reaches_the_analyst_as_approve(wrong, why):
    bad = act("finish", **{**GOOD, **wrong})
    r = run(act("search", query="a"), act("open", url=URL), bad, bad, bad)
    assert r.recommendation == "ask" and why in r.checks


def test_a_failed_check_goes_back_to_the_agent_and_can_be_fixed():
    r = run(act("search", query="a"), act("open", url=URL), act("finish", **{**GOOD, "event_date": "2026-01-13"}),
            act("finish", **GOOD))
    assert r.recommendation == "approve" and any("sent back" in t for t in r.trace)


def test_duplicate_must_name_a_real_matching_event():
    dup = lambda i: {"recommendation": "reject", "reason_code": "DUPLICATE", "duplicate_of": i, "reason": "x"}
    assert "not an existing event" in ag.check_finish(dup("INF-999"), EV, {}, MEM, 0, TODAY)[0]
    assert "does not look like" in ag.check_finish(dup("INF-003"), EV, {}, MEM, 0, TODAY)[0]
    real = {**EV, "event_id": "INF-050"}
    assert ag.check_finish(dup("INF-050"), EV, {}, {**MEM, "published": [real]}, 0, TODAY) == []
    assert ag.check_finish({"recommendation": "reject", "reason_code": "UNVERIFIABLE"}, EV, {}, MEM, 1, TODAY)


def test_agent_cannot_open_links_it_was_not_shown_or_loop_for_ever():
    opened = []
    spy = lambda u, c: opened.append(u) or page(u, c)
    r = ag.investigate(EV, MEM, max_steps=4, llm=lambda p, **k: act("open", url="https://evil.example/x"),
                       search=lambda q: [], open_page=spy, today=TODAY)
    assert not opened and r.recommendation == "ask" and r.steps == 4


def test_quota_stops_the_run_cleanly():
    def out(prompt, **kw):
        raise QuotaExhausted("daily quota used up")
    with pytest.raises(QuotaExhausted):
        ag.investigate(EV, MEM, llm=out, search=lambda q: [], open_page=page, today=TODAY)


def test_page_reader_gets_date_text_and_wire_copy():
    body = ('<html><head><title>News</title><script type="application/ld+json">{"datePublished":"2025-10-14T03:02:00Z"}'
            f'</script></head><body><nav>Infosys menu</nav><p>{TEXT}</p></body></html>')
    p = ag.parse_page("https://finance.yahoo.com/x", body, "Infosys")
    assert p.published == "2025-10-14" and p.official and "15-year contract" in p.text
    assert ag.dates_in("Oct. 14, 2025; 3 November 2025; 2026-01-07T10:00Z") == {"2025-10-14", "2025-11-03", "2026-01-07"}


def test_known_answer_set_matches_the_published_data():
    gold = list(csv.DictReader((ROOT / "tests/fixtures/agent_gold.csv").open(encoding="utf-8", newline="")))
    pub = {r["event_id"]: r for r in csv.DictReader((ROOT / "data/ci_events.csv").open(encoding="utf-8", newline=""))}
    for g in gold:
        assert (g["true_decision"] == "approve") == (g["event_id"] in pub)
        if g["event_id"] in pub:
            assert g["true_date"] == pub[g["event_id"]]["event_date"]


def test_an_earlier_article_makes_the_agent_look_again():
    media = "https://news.example/late"
    hits = [{"title": "Infosys wins NHS contract", "source": "Reuters", "date": "2025-10-14", "url": URL},
            {"title": "Infosys NHS deal explained", "source": "Blog", "date": "2025-10-16", "url": media}]
    late = lambda u, c: page(u, c) if u == URL else ag.Page(
        url=u, title="Infosys", published="2025-10-16", text=TEXT.replace("Oct. 14, 2025 /PRNewswire/", ""))
    first = act("finish", **{**GOOD, "source_url": media, "event_date": "2025-10-16"})
    r = ag.investigate(EV, MEM, llm=scripted(act("search", query="a"), act("open", url=media), first,
                                             act("open", url=URL), act("finish", **GOOD)),
                       search=lambda q: hits, open_page=late, today=TODAY)
    assert r.event_date == "2025-10-14" and r.source_tier == "Primary"


def test_dates_without_a_year_and_links_on_a_page():
    assert ag.short_dates_in("announced on January 28 with Factory", "2026-02-13") == {"2026-01-28"}
    assert ag.short_dates_in("announced on 20 December", "2027-01-01") == {"2026-12-20"}
    body = '<a href="/pr/wipro-factory">Wipro and Factory partner to accelerate agent-native development</a>'
    assert ag.parse_page("https://www.wipro.com/newsroom/", body, "Wipro").links[0][1] == "https://www.wipro.com/pr/wipro-factory"


def test_a_proven_answer_is_never_lost():
    media = ag.Page(url=URL, title="Infosys", published="2025-10-14", text=TEXT.replace("/PRNewswire/", ""), official=False)
    hits = [{"title": "Infosys chosen by NHSBSA", "source": "News", "date": "2025-10-14", "url": URL}]
    again = act("open", url=URL)
    r = ag.investigate(EV, MEM, max_steps=6, llm=scripted(act("search", query="a"), again, act("finish", **GOOD), again, again, again),
                       search=lambda q: hits, open_page=lambda u, c: media, today=TODAY)
    assert r.recommendation == "approve" and r.event_date == "2025-10-14" and r.source_tier == "Secondary"


def test_the_firms_own_newsroom_headline_can_prove_the_date():
    hits = {"x": {"title": "Infosys selected by NHS for workforce contract", "source": "Infosys", "date": "2025-10-13", "url": ""}}
    assert list(ag.official_dates(hits, EV)) == ["2025-10-13"]
    hits["x"]["source"] = "Some Blog"
    assert not ag.official_dates(hits, EV)
    q = {**EV, "company": "Cognizant", "counterparty": "Qualys"}
    assert not ag.same_story("Cognizant and Qualys Redefine AI-Era Managed Security Service",
                             "Cognizant Joins Qualys Global mROC Alliance to Deliver Managed Risk Operations", q)
