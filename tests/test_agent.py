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
    assert "worded differently" in ag.check_finish(dup("INF-003"), EV, {}, MEM, 0, TODAY)[0]
    real = {**EV, "event_id": "INF-050"}
    assert ag.check_finish(dup("INF-050"), EV, {}, {**MEM, "published": [real]}, 0, TODAY) == []
    assert ag.check_finish({"recommendation": "reject", "reason_code": "UNVERIFIABLE"}, EV, {}, MEM, 1, TODAY)


def test_agent_cannot_open_links_it_was_not_shown_or_loop_for_ever():
    opened = []
    spy = lambda u, c: opened.append(u) or page(u, c)
    r = ag.investigate(EV, MEM, max_steps=4, llm=lambda p, **k: act("open", url="https://evil.example/x"),
                       search=lambda q: [], open_page=spy, today=TODAY)
    assert opened == [EV["source_url"]] and r.recommendation == "ask" and r.steps == 4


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


def _setup_review(tmp_path, monkeypatch, decision, rec):
    import apply_review as ar
    from ci_tracker.review import AGENT_FIELDS, write_csv
    (tmp_path / "data").mkdir()
    (tmp_path / "outputs").mkdir()
    src = {r["event_id"]: r for r in csv.DictReader((ROOT / "data/ci_events.csv").open(encoding="utf-8", newline=""))}
    fields = list(next(iter(src.values())))
    row = {**src["INF-017"], "event_id": "INF-900", "event_date": "2026-01-13", "source_url": "https://late.example/a",
           "headline": "Infosys signs a workforce deal", "counterparty": "", "counterparty_type": "",
           "decision": decision, "analyst_note": "", "evidence_quote": "", "checks": ""}
    for name, rows, f in (("ci_events.csv", [src["INF-001"]], fields), ("retired_ids.csv", [], ["event_id"]),
                          ("review_queue.csv", [row], ["decision", "analyst_note"] + fields + ["evidence_quote", "checks"]),
                          ("agent_review.csv", [{"event_id": "INF-900", **rec}] if rec else [], AGENT_FIELDS)):
        write_csv(tmp_path / "data" / name, rows, f)
    (tmp_path / "data" / "retired_ids.csv").unlink()
    for k, n in (("DB", "ci_events.csv"), ("REVIEW", "review_queue.csv"), ("RETIRED", "retired_ids.csv"), ("AGENT", "agent_review.csv")):
        monkeypatch.setattr(ar, k, tmp_path / "data" / n)
    monkeypatch.setattr(ar, "RUN_LOG", tmp_path / "outputs" / "run_log.md")
    ar.main()
    return lambda n: list(csv.DictReader((tmp_path / "data" / n).open(encoding="utf-8", newline=""))) if (tmp_path / "data" / n).exists() else []


APPROVE = {"recommendation": "approve", "event_date": "2026-01-07", "source_name": "Infosys", "source_tier": "Primary",
           "source_url": "https://www.infosys.com/x", "evidence_quote": "q", "reason": "r"}


def test_accept_publishes_with_the_agents_date_and_source(tmp_path, monkeypatch):
    get = _setup_review(tmp_path, monkeypatch, "Accept", APPROVE)
    ev = get("ci_events.csv")[-1]
    assert (ev["event_id"], ev["event_date"], ev["source_url"]) == ("INF-900", "2026-01-07", "https://www.infosys.com/x")
    assert get("agent_feedback.csv")[0]["agreed"] == "yes" and not get("review_queue.csv") and not get("agent_review.csv")


def test_approve_keeps_the_row_as_it_stands_and_reject_scores_the_agent(tmp_path, monkeypatch):
    get = _setup_review(tmp_path, monkeypatch, "Approve", APPROVE)
    assert get("ci_events.csv")[-1]["event_date"] == "2026-01-13"


def test_analyst_can_overrule_the_agent(tmp_path, monkeypatch):
    get = _setup_review(tmp_path, monkeypatch, "Reject", APPROVE)
    assert get("retired_ids.csv")[0]["event_id"] == "INF-900" and get("agent_feedback.csv")[0]["agreed"] == "no"


def test_accept_without_a_recommendation_changes_nothing(tmp_path, monkeypatch):
    get = _setup_review(tmp_path, monkeypatch, "Accept", {"recommendation": "ask", "reason": "unclear"})
    assert len(get("ci_events.csv")) == 1 and get("review_queue.csv")[0]["analyst_note"].startswith("Not applied")


def test_a_release_s_own_dateline_wins_over_the_copy_s_publish_date():
    assert ag.dateline("SYDNEY, Dec. 7, 2026 /PRNewswire/ -- Tyro has chosen Cognizant") == "2026-12-07"
    assert ag.dateline("TEANECK, N.J.--(BUSINESS WIRE)-- no date here, 7 Dec 2026") == ""
    wire = ag.Page(url=URL, title="Infosys", published="2025-10-13", text=TEXT, official=True)
    bad = ag.check_finish({**GOOD, "event_date": "2025-10-13"}, EV, {URL: wire}, MEM, 2, TODAY)
    assert any("dated 2025-10-14" in b for b in bad)


def test_closing_form_gets_a_stuck_agent_to_decide():
    seen = []

    def model(prompt, **kw):
        seen.append("investigation of the EVENT below is closed" in prompt)
        return dict(GOOD) if seen[-1] else act("open", url=URL)     # keeps re-opening until the form changes
    hits = [{"title": "Infosys chosen by NHSBSA", "source": "PR Newswire", "date": "2025-10-14", "url": URL}]
    r = ag.investigate(EV, MEM, llm=model, search=lambda q: hits, open_page=page, today=TODAY)
    assert seen == [False, False, False, True] and r.recommendation == "approve"


def test_short_partner_names_and_other_partners_are_told_apart():
    bp = {**EV, "company": "Wipro", "counterparty": "BP", "headline": "Wipro wins BP finance transformation deal"}
    pg = ag.Page(url=URL, title="bp moves finance work to Wipro", published="2026-11-25",
                 text="Wipro will run finance operations for bp using AI agents across its global business units.")
    ans = {**GOOD, "event_date": "2026-11-25", "evidence_quote": "Wipro will run finance operations for bp using AI agents"}
    assert ag.check_finish(ans, bp, {URL: pg}, {"published": [], "waiting": [], "decided": []}, 2, TODAY) == []
    afs = {**EV, "company": "Accenture", "counterparty": "Reflection", "headline": "Accenture Federal Services partners with Reflection"}
    other = {"x": {"title": "Accenture Federal Services Partners with Databricks to deliver AI for government",
                   "source": "Business Wire", "date": "2026-11-30", "url": ""}}
    pg = ag.Page(url=URL, title="Accenture Federal Services partners with Reflection to deliver AI for government",
                 published="2026-12-03", text="x", official=False)
    assert "earlier" not in ag.second_look({**GOOD, "event_date": "2026-12-03"}, afs, {URL: pg}, other, 3)


# --- mistakes found when the analyst's side checked the first real run (1 Jan 2027) ---
NONE = {"published": [], "waiting": [], "decided": []}


def _dup(i):
    return {"recommendation": "reject", "reason_code": "DUPLICATE", "duplicate_of": i, "reason": "same launch"}


def test_duplicate_with_other_wording_is_accepted_when_close_in_time_or_insisted_on():
    ev = {**EV, "company": "Capgemini", "event_id": "CAP-014", "counterparty": "", "event_date": "2025-07-02", "event_type": "Launch", "source_tier": "Primary",
          "headline": "Capgemini launches strategic AI framework for enterprises", "summary": "A framework for business value."}
    old = {**ev, "event_id": "CAP-015", "event_date": "2025-07-03", "headline": "Capgemini launches its Resonance AI Framework",
           "summary": "Resonance helps firms scale."}
    assert ag.check_finish(_dup("CAP-015"), ev, {}, {**NONE, "published": [old]}, 2, TODAY) == []
    far = {**old, "event_date": "2026-03-01", "headline": "Resonance goes live", "summary": ""}
    mem = {**NONE, "published": [far]}
    r = ag.investigate(ev, mem, llm=scripted(act("finish", **_dup("CAP-015")), act("finish", **_dup("CAP-015"))),
                       search=lambda q: [], open_page=page, today=TODAY)
    assert r.recommendation == "reject" and "please compare" in r.checks


def test_a_page_that_does_not_open_is_not_an_unverifiable_event():
    ev = {**EV, "company": "Wipro", "counterparty": "CrowdStrike", "headline": "Wipro partners with CrowdStrike for AI-powered security",
          "source_url": "https://www.businesswire.com/news/home/1/en"}
    ans = {"recommendation": "reject", "reason_code": "UNVERIFIABLE", "reason": "page did not open"}
    assert any("official announcement exists" in b for b in ag.check_finish(ans, ev, {}, NONE, 3, TODAY))


def test_a_recap_article_is_traced_back_to_the_original_announcement():
    ev = {**EV, "company": "TCS", "counterparty": "TPG", "event_date": "2026-05-19", "event_type": "Partnership",
          "headline": "TCS launches HyperVault AI infrastructure business with TPG", "summary": ""}
    hits = {str(i): {"title": f"TCS, TPG partner to invest in HyperVault AI data centre {i}", "source": f"Outlet {i}",
                     "date": "2025-11-20", "url": f"https://n.example/{i}"} for i in range(2)}
    late = ag.Page(url=URL, title="TCS aims to be the largest AI tech firm", published="2026-05-19",
                   text="TCS launched HyperVault with TPG, an AI infrastructure business, it said in the annual report.")
    ans = {**GOOD, "event_date": "2026-05-19", "evidence_quote": "TCS launched HyperVault with TPG, an AI infrastructure business"}
    mem = {**NONE, "published": [{**OLD, "company": "TCS"}]}
    assert "2025-11-20" in ag.second_look(ans, ev, {URL: late}, hits, 3, mem)
    assert ag.check_finish({**ans, "event_date": "2025-11-20"}, ev, {URL: late}, mem, 3, TODAY, hits) == []


def test_possible_repeat_of_a_published_event_is_questioned():
    ev = {**EV, "company": "Capgemini", "counterparty": "", "headline": "Capgemini launches strategic AI framework", "summary": ""}
    old = {**OLD, "company": "Capgemini", "event_id": "CAP-015", "event_date": "2025-07-03",
           "headline": "Capgemini launches its Resonance AI Framework"}
    pg = ag.Page(url=URL, title="Capgemini unveils AI framework", published="2025-07-02", text="x", official=True)
    ans = {**GOOD, "event_date": "2025-07-02", "reason": "Capgemini launched its Resonance AI Framework."}
    assert ag.second_look(ans, ev, {URL: pg}, {}, 3, {**NONE, "published": [old]}).startswith("A repeat? CAP-015")


def test_same_deal_under_another_partner_name_is_questioned():
    # real case, 1 Jan 2027: HCL-027 "Guardian India" was approved although HCL-008 "Guardian Life" is the same deal
    ev = {**EV, "company": "HCLTech", "counterparty": "Guardian India", "event_date": "2026-07-16", "event_type": "Acquisition",
          "headline": "HCLTech to acquire Guardian India global capability center", "summary": ""}
    old = {**OLD, "company": "HCLTech", "event_id": "HCL-008", "event_date": "2026-07-16", "counterparty": "Guardian Life",
           "headline": "HCLTech signs 7-year AI deal and buys Guardian's India GCC"}
    pg = ag.Page(url=URL, title="HCLTech and Guardian sign new expanded partnership", published="2026-07-16", text="x", official=True)
    ans = {**GOOD, "event_date": "2026-07-16", "reason": "HCLTech is acquiring Guardian's India GCC."}
    assert ag.second_look(ans, ev, {URL: pg}, {}, 3, {**NONE, "published": [old]}).startswith("A repeat? HCL-008")
    later = {**ans, "event_date": "2026-08-20"}     # a later deal with the same partner is normal, not a repeat
    assert ag.second_look(later, ev, {URL: pg}, {}, 3, {**NONE, "published": [old]}) == ""


def test_delegated_decisions_do_not_count_as_the_analysts(tmp_path):
    from ci_tracker.review import FEEDBACK_FIELDS, score_line, write_csv
    (tmp_path / "data").mkdir()
    rows = [{"event_id": "A", "agreed": "yes", "decided_by": "Analyst"}, {"event_id": "B", "agreed": "no", "decided_by": "Analyst"},
            {"event_id": "C", "agreed": "yes", "decided_by": "AI assistant, delegated by the analyst"}]
    write_csv(tmp_path / "data" / "agent_feedback.csv", [{f: r.get(f, "") for f in FEEDBACK_FIELDS} for r in rows], FEEDBACK_FIELDS)
    assert "1 of its 2" in score_line(tmp_path)


def test_free_quota_used_up_switches_to_the_backup_model(monkeypatch):
    from ci_tracker import llm
    asked = []

    class Reply:
        def __init__(self, url):
            self.status_code = 200 if llm.BACKUP_GEMINI_MODEL in url else 429
            self.text = "" if self.status_code == 200 else "GenerateRequestsPerDayPerProjectPerModel"

        def json(self):
            return {"candidates": [{"content": {"parts": [{"text": '{"events": []}'}]}}]}

    monkeypatch.setenv("CI_LLM_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "x")
    monkeypatch.delenv("CI_LLM_MODEL", raising=False)
    monkeypatch.setattr(llm, "_GEMINI_MODEL_CACHE", {"name": "gemini-3.5-flash-lite"})
    monkeypatch.setattr(llm.requests, "post", lambda url, **kw: asked.append(url) or Reply(url))
    assert llm.call_llm("x") == {"events": []} and len(asked) == 2
    llm.call_llm("x")
    assert len(asked) == 3      # stays on the backup for the rest of the run
