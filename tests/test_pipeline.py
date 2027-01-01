"""Offline tests: run with  pytest -q  (no API key or internet needed)."""
import csv
import os
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
os.environ["CI_LLM_PROVIDER"] = "mock"
os.environ["CI_MOCK_RESPONSE"] = str(ROOT / "tests/fixtures/mock_llm_response.json")

from ci_tracker.collect import Article  # noqa: E402
from ci_tracker.config import EVENT_TYPES, STRATEGIC_THEMES  # noqa: E402
from ci_tracker.extract import build_prompt, extract_events  # noqa: E402
from ci_tracker.validate import (canonical_company, is_duplicate, quote_in_text,  # noqa: E402
                                 source_tier, validate_event)

TODAY = date(2026, 11, 11)
TEXT = (ROOT / "tests/fixtures/sample_article.txt").read_text(encoding="utf-8")
ARTICLE = Article("Infosys", "Infosys partners with ExampleAI Labs", "https://www.infosys.com/x",
                  "2026-11-02", "Infosys", TEXT)


def test_prompt_contains_article_and_rules():
    p = build_prompt(ARTICLE)
    assert "ExampleAI Labs" in p and "evidence_quote" in p and "Acquisition" in p


def test_end_to_end_mock_extraction_and_validation():
    events = [validate_event(e, TODAY) for e in extract_events(ARTICLE)]
    status = [e["validation_status"] for e in events]
    assert status == ["Verified", "Needs review", "Rejected"]
    assert "hallucination" in events[1]["checks"]
    assert "company not in tracked list" in events[2]["checks"]
    assert events[0]["source_tier"] == "Primary"


def test_company_aliases():
    assert canonical_company("Tata Consultancy Services Ltd") == "TCS"
    assert canonical_company("HCLSoftware") == "HCLTech"
    assert canonical_company("Deloitte") is None


def test_source_tiers():
    assert source_tier("https://www.prnewswire.com/news/abc") == "Primary"
    assert source_tier("https://www.business-standard.com/x") == "Secondary"
    assert source_tier("https://www.reddit.com/r/x") == "Blocked"


def test_quote_check_tolerates_punctuation():
    assert quote_in_text("Infosys today announced a strategic partnership, with ExampleAI Labs",
                         TEXT)
    assert not quote_in_text("Infosys will acquire a bank", TEXT)


def test_duplicate_detection_against_seed_db():
    with (ROOT / "data/ci_events.csv").open(encoding="utf-8") as f:
        db = list(csv.DictReader(f))
    dup = {"company": "Infosys", "event_date": "2026-02-18", "event_type": "Partnership",
           "counterparty": "Anthropic", "headline": "Infosys teams up with Anthropic"}
    new = {"company": "Infosys", "event_date": "2026-11-02", "event_type": "Partnership",
           "counterparty": "ExampleAI Labs", "headline": "Infosys partners with ExampleAI"}
    assert is_duplicate(dup, db)
    assert not is_duplicate(new, db)


def test_seed_db_respects_taxonomy():
    with (ROOT / "data/ci_events.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) >= 50
    for r in rows:
        assert r["event_type"] in EVENT_TYPES, r["event_id"]
        assert r["strategic_theme"] in STRATEGIC_THEMES, r["event_id"]
        assert r["source_url"].startswith("https://"), r["event_id"]
    assert len({r["event_id"] for r in rows}) == len(rows)


def test_gdelt_parsing_and_event_filter():
    from ci_tracker.collect import looks_like_event, parse_gdelt
    items = [
        {"url": "https://example.com/a", "title": "Infosys partners with ExampleAI on agentic AI",
         "seendate": "20261102T101500Z", "domain": "example.com"},
        {"url": "https://example.com/b", "title": "Infosys partners with ExampleAI on agentic AI",
         "seendate": "20261102T101500Z", "domain": "example.com"},  # duplicate headline
        {"url": "https://example.com/c", "title": "Infosys share price today: stock closes flat",
         "seendate": "20261103T080000Z", "domain": "example.com"},
    ]
    arts = parse_gdelt("Infosys", items)
    assert len(arts) == 2 and arts[0].published == "2026-11-02"
    assert [looks_like_event(a) for a in arts] == [True, False]


def test_llm_providers():
    from ci_tracker.llm import DEFAULT_MODELS
    assert set(DEFAULT_MODELS) == {"gemini", "anthropic", "openai"}


def test_bing_parsing_extracts_real_url():
    from ci_tracker.collect import parse_bing
    xml = b"""<rss><channel><item><title>TCS partners with ExampleAI on agentic AI</title>
    <link>http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;url=https%3a%2f%2fwww.example.com%2fnews%2ftcs&amp;c=1</link>
    <pubDate>Tue, 10 Nov 2026 08:00:00 GMT</pubDate></item></channel></rss>"""
    arts = parse_bing("TCS", xml)
    assert arts[0].url == "https://www.example.com/news/tcs" and arts[0].published == "2026-11-10"


def test_validation_survives_null_fields():
    ev = {"company": "TCS", "event_date": None, "event_type": "Partnership", "headline": None,
          "counterparty": None, "deal_value_usd_m": "n/a", "source_url": "https://www.tcs.com/x",
          "evidence_quote": None, "confidence": None, "_article_text": "TCS text"}
    out = validate_event(ev, TODAY)
    assert out["validation_status"] == "Rejected" and "event_date" in out["checks"]


def test_dedup_catches_same_event_without_counterparty():
    old = [{"company": "Capgemini", "event_date": "2026-11-09", "event_type": "Deal / GCC",
            "counterparty": "European Commission AI Office", "headline": "Capgemini leads EU AI consortium",
            "summary": "Capgemini will lead a consortium to support the European Commission AI Office on advanced AI risks."}]
    new = {"company": "Capgemini", "event_date": "2026-11-05", "event_type": "Deal / GCC", "counterparty": "",
           "headline": "", "summary": "Capgemini was selected by the European Commission AI Office to lead a consortium on advanced AI risks."}
    assert is_duplicate(new, old)


def test_blank_headline_gets_fallback():
    import json, os
    from pathlib import Path
    fx = Path("/tmp/blank_headline.json")
    fx.write_text(json.dumps({"events": [{"company": "Infosys", "headline": "",
                                          "summary": "Infosys partners with ExampleAI. More text."}]}))
    os.environ["CI_MOCK_RESPONSE"] = str(fx)
    try:
        ev = extract_events(ARTICLE)[0]
    finally:
        os.environ["CI_MOCK_RESPONSE"] = str(ROOT / "tests/fixtures/mock_llm_response.json")
    assert ev["headline"] == "Infosys partners with ExampleAI"


def test_old_deal_mentioned_again_is_duplicate():
    # e.g. a Nov 2026 article that refers back to the Jul 2025 WNS acquisition
    old = [{"company": "Capgemini", "event_date": "2025-07-07", "event_type": "Acquisition",
            "counterparty": "WNS", "headline": "Capgemini to acquire WNS for $3.3B"}]
    again = {"company": "Capgemini", "event_date": "2026-11-12", "event_type": "Acquisition",
             "counterparty": "WNS", "headline": "Capgemini completes WNS integration"}
    assert is_duplicate(again, old)


def test_one_article_one_event_per_counterparty():
    url = "https://example.com/techm-google"
    old = [{"company": "Tech Mahindra", "event_date": "2026-10-05", "event_type": "Partnership",
            "counterparty": "Google Cloud", "headline": "Tech Mahindra expands Google Cloud tie-up",
            "source_url": url}]
    split = {"company": "Tech Mahindra", "event_date": "2026-10-05", "event_type": "Talent / CoE",
             "counterparty": "Google Cloud", "headline": "Tech Mahindra trains staff on Gemini",
             "source_url": url}
    assert is_duplicate(split, old)


def test_blank_company_falls_back_to_article_company():
    ev = {"company": "", "_article_company": "Accenture", "event_date": "2026-11-10",
          "event_type": "Deal / GCC", "headline": "Qantas outsources roles", "source_url": "https://example.com/q",
          "strategic_theme": "Intelligent operations", "_article_text": "Qantas and Accenture"}
    assert validate_event(ev, TODAY)["company"] == "Accenture"


def test_new_ids_never_reuse_retired_ids():
    sys.path.insert(0, str(ROOT))
    from run_pipeline import next_id, read_csv, DB, RETIRED
    retired = {r["event_id"].split(" ")[0] for r in read_csv(RETIRED)}
    for company in ("Capgemini", "HCLTech", "Wipro", "Accenture", "Tech Mahindra"):
        assert next_id(company, read_csv(DB)) not in retired


def test_database_has_no_duplicate_ids_or_shared_sources():
    with (ROOT / "data/ci_events.csv").open(encoding="utf-8") as f:
        db = list(csv.DictReader(f))
    ids = [r["event_id"] for r in db]
    assert len(ids) == len(set(ids))
    cited = [(r["company"], r["source_url"]) for r in db]     # one release may name several firms, one event each
    assert len(cited) == len(set(cited)), "two events of one firm cite the same article"


def test_apply_review_publishes_approved_and_blocks_bad_rows(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT))
    import shutil
    import apply_review as ar
    for name in ("ci_events.csv", "retired_ids.csv"):
        shutil.copy(ROOT / "data" / name, tmp_path / name)
    db_fields, db = ar.read(tmp_path / "ci_events.csv")
    base = {k: "" for k in db_fields}
    good = dict(base, decision="Approve", event_id="TEST-001", company="Infosys",
                event_date="2026-11-20", event_type="Partnership", strategic_theme="Frontier-lab alliance",
                headline="Good event", summary="A summary.", source_name="Example", source_url="https://example.com/new-article",
                validation_status="Awaiting approval")
    same_article = dict(good, event_id="TEST-002", headline="Second event, same article")
    reused = dict(good, event_id="TEST-003", source_url=db[0]["source_url"], company=db[0]["company"])
    other_firm = dict(good, event_id="TEST-006", company="Wipro", headline="Same release, second firm named")
    bad = dict(good, decision="Reject", event_id="TEST-004", analyst_note="Mislabelled company")
    waiting = dict(good, decision="", event_id="TEST-005", source_url="https://example.com/other",
                   event_type="Launch", headline="Unrelated launch still waiting for review")
    q_fields = ["decision", "analyst_note"] + db_fields
    with (tmp_path / "review_queue.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=q_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows([good, same_article, reused, bad, waiting, other_firm])
    monkeypatch.setattr(ar, "DB", tmp_path / "ci_events.csv")
    monkeypatch.setattr(ar, "REVIEW", tmp_path / "review_queue.csv")
    monkeypatch.setattr(ar, "RETIRED", tmp_path / "retired_ids.csv")
    monkeypatch.setattr(ar, "RUN_LOG", tmp_path / "run_log.md")
    ar.main()
    _, new_db = ar.read(tmp_path / "ci_events.csv")
    _, queue = ar.read(tmp_path / "review_queue.csv")
    # one release can back one event per firm it names, but never two events of the same firm
    assert [r["event_id"] for r in new_db[len(db):]] == ["TEST-001", "TEST-006"]
    assert new_db[-1]["validation_status"] == "Verified"
    assert new_db[-1]["industry_focus"] == "Cross-industry", "a blank industry must not block an approval"
    assert {r["event_id"] for r in queue} == {"TEST-002", "TEST-003", "TEST-005"}
    assert all(r["analyst_note"].startswith("Not applied") for r in queue if r["event_id"] != "TEST-005")
    assert "TEST-004" in (tmp_path / "retired_ids.csv").read_text(encoding="utf-8")


def test_event_ids_are_unique_across_database_queue_and_retired_log():
    sys.path.insert(0, str(ROOT))
    from run_pipeline import read_csv, DB, RETIRED, REVIEW
    ids = [r["event_id"] for p in (DB, REVIEW, RETIRED) for r in read_csv(p)]
    assert len(ids) == len(set(ids)), "an event ID appears more than once"


def test_database_fields_are_complete_and_in_the_schema():
    from ci_tracker.config import COMPANIES, COUNTERPARTY_TYPES, TRACKING_START
    with (ROOT / "data/ci_events.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        assert r["company"] in COMPANIES, r["event_id"]
        assert r["counterparty_type"] in COUNTERPARTY_TYPES, r["event_id"]
        assert bool(r["counterparty"].strip()) == bool(r["counterparty_type"].strip()), f"{r['event_id']}: counterparty and its type must both be set or both be blank"
        assert r["date_precision"] in ("Day", "Reported"), r["event_id"]
        assert r["source_tier"] in ("Primary", "Secondary"), r["event_id"]
        assert r["validation_status"] == "Verified", r["event_id"]
        assert str(TRACKING_START) <= r["event_date"] <= date.today().isoformat(), r["event_id"]
        for k in ("headline", "summary", "industry_focus", "source_name", "source_url", "strategic_theme"):
            assert r[k].strip(), f"{r['event_id']}: empty {k}"
        if r["deal_value_usd_m"]:
            assert r["value_note"].strip(), f"{r['event_id']}: value without a note"



# --- repeats that slipped through before 14 Dec 2026 (real cases from the review queue) ---

def _ev(**kw):
    base = {"company": "Tech Mahindra", "event_date": "2026-12-09", "event_type": "Partnership",
            "counterparty": "", "headline": "", "summary": "", "source_url": "https://a.example/1",
            "deal_value_usd_m": ""}
    base.update(kw)
    return base


def test_counterparty_initials_and_other_type_are_one_announcement():
    old = _ev(counterparty="HPE", headline="Tech Mahindra Partners with HPE for Agentic AI Solutions")
    new = _ev(counterparty="Hewlett Packard Enterprise (HPE)", source_url="https://b.example/2",
              headline="Tech Mahindra and HPE partner for enterprise agentic AI")
    assert is_duplicate(new, [old])
    deal = _ev(company="TCS", event_type="Deal / GCC", counterparty="Agfa-Gevaert Group",
               headline="TCS wins multi-year AI IT transformation deal from Agfa")
    part = _ev(company="TCS", event_type="Partnership", counterparty="Agfa-Gevaert Group",
               source_url="https://b.example/3", headline="TCS secures agreement with Agfa-Gevaert")
    assert is_duplicate(part, [deal])


def test_results_release_reported_twice_is_one_event():
    old = _ev(company="TCS", event_type="Financial disclosure", event_date="2026-10-08",
              headline="TCS annualised AI revenue reaches $3.1B")
    new = _ev(company="TCS", event_type="Financial disclosure", event_date="2026-10-12",
              headline="TCS Announces Annualised AI Revenue Reaching $3.1 Billion")
    later = _ev(company="HCLTech", event_type="Financial disclosure", event_date="2026-12-04",
                headline="HCLTech reports $876M annualized advanced AI revenue")
    first = _ev(company="HCLTech", event_type="Financial disclosure", event_date="2026-10-12",
                headline="HCLTech's annualised 'Advanced AI' revenue reaches $876M")
    assert is_duplicate(new, [old]) and is_duplicate(later, [first])


def test_same_priced_deal_months_later_is_a_repeat():
    old = _ev(company="HCLTech", event_type="Deal / GCC", event_date="2026-07-03", deal_value_usd_m="1140",
              counterparty="Europe-HQ Fortune Global 50 firm (reported as Mercedes-Benz)",
              headline="HCLTech wins $1.14B AI operating-model deal")
    new = _ev(company="HCLTech", event_type="Client proof point", event_date="2026-10-12",
              deal_value_usd_m="1140.0", counterparty="Mercedes-Benz",
              headline="HCLTech secures USD 1.14 billion contract with Mercedes-Benz")
    assert is_duplicate(new, [old])


def test_distinctive_phrases_catch_reworded_launch():
    old = _ev(event_type="Launch", event_date="2026-12-07",
              headline="Tech Mahindra launches a Forward Deployed Engineering unit of 2,000+ AI engineers",
              summary="New unit embeds 2,000+ AI-native engineers within client organisations.")
    new = _ev(event_type="Launch", event_date="2026-12-07", source_url="https://b.example/4",
              headline="Tech Mahindra launches 2,000-strong AI engineering unit",
              summary="A forward-deployed engineering unit of over 2,000 AI-native specialists embedded within client organisations.")
    other = _ev(event_type="Launch", event_date="2026-12-08", source_url="https://c.example/5",
                headline="Tech Mahindra launches agentic AI platform on AWS",
                summary="A platform for enterprises to build and run agents on AWS.")
    assert is_duplicate(new, [old]) and not is_duplicate(other, [old])


def test_news_about_another_competitor_is_rejected():
    ev = {"company": "TCS", "event_date": "2026-10-12", "date_precision": "Day", "event_type": "Partnership",
          "counterparty": "Anthropic", "counterparty_type": "AI lab",
          "headline": "HCLTech and Anthropic Form Global Premier Partnership for Agentic AI",
          "summary": "x", "strategic_theme": "Agentic AI", "source_url": "https://www.businesstoday.in/x",
          "evidence_quote": "", "confidence": "High"}
    out = validate_event(ev, TODAY)
    assert out["validation_status"] == "Rejected" and "about HCLTech" in out["checks"]


def test_queue_repeats_keep_first_and_decided_rows():
    from ci_tracker.validate import queue_repeats
    db = [_ev(event_id="TEM-014", event_type="Launch", event_date="2026-12-07",
              headline="Tech Mahindra launches Project Helix", summary="Project Helix growth programme at AI Day")]
    q = [_ev(event_id="TEM-030", event_type="Launch", event_date="2026-12-08", source_url="https://q/1",
             headline="Tech Mahindra unveils Project Helix at AI Day", summary="Project Helix growth at AI Day"),
         _ev(event_id="TEM-031", decision="Approve", event_type="Launch", event_date="2026-12-08",
             source_url="https://q/2", headline="Tech Mahindra unveils Project Helix", summary="Project Helix")]
    out = queue_repeats(q, db)
    assert list(out) == ["TEM-030"] and "TEM-014" in out["TEM-030"]


# --- decision memory: rejected items came back after the 14 Dec 2026 review (real cases) ---

def test_rejected_story_is_not_queued_again():
    from ci_tracker.validate import decided_before
    url = "https://www.moneycontrol.com/tech-mahindra-brokerages"
    past = _ev(event_id="TEM-018", action="Rejected at review", reason="Duplicate of TEM-014", source_url=url,
               event_type="Launch", event_date="2026-12-08",
               headline="Tech Mahindra unveils new AI engineering unit for commercial deployment",
               summary="A new AI-focused engineering unit to help enterprises move AI projects from experimentation to commercial deployment.")
    again = _ev(event_id="TEM-025", source_url=url, event_type="Launch", event_date="2026-12-08",
                headline="Tech Mahindra launches new AI-focused engineering initiative",
                summary="A new AI-focused engineering initiative to help enterprises transition AI projects from experimentation to commercial deployment.")
    other = _ev(event_id="TEM-090", source_url=url, event_type="Launch", event_date="2026-12-08",
                headline="Tech Mahindra opens quantum lab in Helsinki", summary="A research lab for quantum algorithms.")
    assert decided_before(again, [past]) is past
    assert decided_before(other, [past]) is None          # new story, same article
    assert decided_before(dict(again, source_url="https://other.example/a"), [past]) is past   # another site, same month
    unproven = dict(past, reason="Not verifiable: single article, no company announcement found")
    assert decided_before(dict(again, source_url="https://other.example/a"), [unproven]) is None  # new proof may arrive


def test_duplicate_of_a_waiting_row_does_not_remove_the_original():
    from ci_tracker.validate import decided_before
    row = _ev(event_id="TEM-017", counterparty="HPE", headline="Tech Mahindra partners with HPE for agentic AI",
              summary="Agentic AI solutions with HPE.")
    removed = dict(row, event_id="TEM-024", action="Removed from review queue", source_url="https://b.example/2",
                   reason="Duplicate of queue row TEM-017")
    assert decided_before(row, [removed]) is None


def test_every_decision_is_remembered_in_full():
    from run_pipeline import read_csv, RETIRED, REVIEW
    from ci_tracker.validate import decided_before
    log = read_csv(RETIRED)
    assert all(r["company"] and r["headline"] and r["source_url"] and r["reason"] for r in log)
    back = [r["event_id"] for r in read_csv(REVIEW)
            if not r["decision"].strip() and not r["analyst_note"].strip() and decided_before(r, log)]
    assert not back, f"already decided, waiting again: {back}"


def test_source_with_only_known_articles_falls_through(monkeypatch):
    from ci_tracker import collect
    a = lambda u: collect.Article("Wipro", "Wipro launches AI platform", u, "2026-12-28", "x")
    monkeypatch.setattr(collect, "COMPANIES", {"Wipro": ["Wipro"]})
    monkeypatch.setattr(collect.time, "sleep", lambda s: None)
    monkeypatch.setattr(collect, "search_gdelt", lambda c, days: [a("https://known.example")])
    monkeypatch.setattr(collect, "search_bing", lambda c: [a("https://new.example")])
    monkeypatch.setattr(collect, "search_news", lambda *x, **k: [])
    out = collect.collect_all(with_text=False, skip_urls={"https://known.example"})
    assert [x.url for x in out] == ["https://new.example"]


def test_bing_feed_times_are_pacific_not_gmt():
    from ci_tracker.collect import bing_date
    # real case: Morningstar/PR Newswire copy of the 9 Dec 2026 Tech Mahindra-HPE release
    assert bing_date("Tue, 08 Dec 2026 19:24:00 GMT") == "2026-12-09"
    assert bing_date("Tue, 14 Oct 2025 03:02:00 GMT") == "2025-10-14"   # summer time, same day
    assert bing_date("not a date") == ""


def test_blank_event_type_goes_to_review_and_an_unknown_one_is_rejected():
    # real case, 1 Jan 2027: the backup model left the type blank on 7 items and the rules threw them out
    from ci_tracker.validate import validate_event
    ev = {"company": "TCS", "event_date": "2026-12-10", "headline": "TCS wins AI deal from Agfa", "summary": "x",
          "strategic_theme": "Intelligent operations", "source_url": "https://www.tcs.com/x", "confidence": "High",
          "evidence_quote": "TCS signed a multi-year AI deal", "_article_text": "TCS signed a multi-year AI deal with Agfa."}
    blank = validate_event({**ev, "event_type": None}, date(2027, 1, 1))
    assert blank["validation_status"] == "Needs review" and "event type missing" in blank["checks"]
    assert validate_event({**ev, "event_type": "Award"}, date(2027, 1, 1))["validation_status"] == "Rejected"


@pytest.mark.skipif(os.environ.get("GITHUB_ACTIONS") == "true", reason="checked before a release, so approving an event is never blocked")
def test_finding_1_matches_the_partner_map():
    """Finding 1 once said two firms had no model-lab tie-up when their announcements had been missed.
    Its counts must always equal what the partner map shows."""
    sys.path.insert(0, str(ROOT))
    from build_outputs import PARTNERS
    from ci_tracker.config import COMPANIES
    from ci_tracker.insights import KEY_FINDINGS
    with (ROOT / "data/ci_events.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ties = {c: {p for p in PARTNERS if any(p in r["counterparty"] for r in rows if r["company"] == c)} for c in COMPANIES}
    labs = {"OpenAI", "Anthropic"}
    either = [c for c in ties if ties[c] & labs]
    both = [c for c in ties if labs <= ties[c]]
    text, so_what = KEY_FINDINGS[0]["evidence"], KEY_FINDINGS[0]["so_what"]
    assert f"{len(either)} of 8 firms announced a tie-up with OpenAI or Anthropic, and {len(both)} with both" in text
    assert all(c in text for c in both)
    assert [c for c in ties if c not in either] == ["Tech Mahindra"] and "Tech Mahindra is the only firm with neither" in so_what
    full = [c for c in ties if len(ties[c]) == len(PARTNERS)]
    second = max(len(v) for c, v in ties.items() if c not in full)
    assert full == ["TCS"] and f"TCS is tied to all {len(PARTNERS)} partners on the map" in text
    nxt = [c for c in ties if len(ties[c]) == second]
    assert f"{' and '.join(nxt)} to {second} each" in text
    assert ("All 8 " "work with Google Cloud" in text) == all("Google Cloud" in v for v in ties.values())
