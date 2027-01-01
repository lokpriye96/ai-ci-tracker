"""The six questions on the Insights tab must always match the event database."""
import csv
import json
import os
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src")]
from ci_tracker import questions as q  # noqa: E402

ROWS = list(csv.DictReader((ROOT / "data/ci_events.csv").open(encoding="utf-8")))
IDS = {r["event_id"]: r for r in ROWS}
OUT = {x["key"]: x for x in q.build(ROWS)}


# Analyst-table checks: run before a release, skipped in the automatic workflows, so that approving a new
# event is never blocked. The page places a new contract by its theme until the analyst sorts it.
release_only = pytest.mark.skipif(os.environ.get("GITHUB_ACTIONS") == "true", reason="checked before a release")


@release_only
def test_every_client_contract_is_sorted_by_the_analyst():
    assert {r["event_id"] for r in ROWS if r["event_type"] == "Deal / GCC"} == set(q.CONTRACTS)


@release_only
def test_every_industry_label_is_grouped():
    assert not q.unknown_industries(ROWS)


def test_every_counterparty_type_sits_in_one_layer_or_is_not_a_supplier():
    from ci_tracker.config import COUNTERPARTY_TYPES
    layered = [t for _, types in q.LAYERS for t in types]
    assert len(layered) == len(set(layered))
    other = {"", "Client", "Academic", "Infrastructure", "Investor", "Buyer"}
    assert set(COUNTERPARTY_TYPES) <= set(layered) | other, "a new counterparty type needs a layer"


def test_a_newly_approved_event_never_breaks_the_page():
    new = dict(ROWS[0], event_id="INF-999", company="Infosys", event_date="2027-01-15", event_type="Deal / GCC", counterparty="New Client (UK)",
               counterparty_type="Client", strategic_theme="Intelligent operations", industry_focus="Space mining / Banking")
    lab = dict(ROWS[0], event_id="TEM-999", company="Tech Mahindra", event_date="2027-01-16", event_type="Partnership", counterparty="OpenAI",
               counterparty_type="Frontier model lab", strategic_theme="Frontier-lab alliance", industry_focus="Cross-industry")
    out = {x["key"]: x for x in q.build(ROWS + [new, lab])}
    assert {"id": "INF-999", "client": "New Client", "c": "Infosys", "d": "2027-01-15"} in out["sign"]["data"][1]["deals"]
    assert out["lead"]["data"]["OpenAI"][-1]["c"] == "Tech Mahindra"
    assert q.unknown_industries([new]) == {"space mining"}


def test_judgement_tables_point_to_real_events():
    for eid, client, *_ in q.SWAPS:
        assert eid in IDS, eid
    for eid, _, staff, stage, rate, _ in q.ADOPTION:
        text = IDS[eid]["headline"] + " " + IDS[eid]["summary"]
        assert stage in {"live", "planned"}
        if staff:
            assert f"{staff},000" in text, f"{eid}: {staff},000 is not in the event"
        if rate:
            assert f"{rate}%" in text, f"{eid}: {rate}% is not in the event"


def test_swap_terms_are_in_the_events():
    for eid, _, unit, paid, won in q.SWAPS:
        text = " ".join(IDS[eid][k] for k in ("headline", "summary", "value_note", "counterparty"))
        for number in re.findall(r"\d[\d,.]*", unit + " " + (paid if paid.startswith("$") else "")):
            assert number in text, f"{eid}: {number} is not in the event"


def test_every_cited_event_exists():
    for x in OUT.values():
        cited = re.findall(r"[A-Z]{3}-\d{3}", x["evidence"])
        assert cited and set(cited) <= set(IDS)


def test_headline_numbers_by_hand():
    tech = {"Frontier model lab", "Hyperscaler", "Chip / compute", "Enterprise platform"}
    ties = sum(r["counterparty_type"] in tech and r["event_type"] in q.PARTNER for r in ROWS)
    buys = sum(r["counterparty_type"] in tech and r["event_type"] in q.BUY for r in ROWS)
    assert OUT["rent"]["big"] == f"{ties} to {buys}"
    for lab, rows in OUT["lead"]["data"].items():
        assert rows[0]["n"] == 0 and [x["n"] for x in rows] == sorted(x["n"] for x in rows)
        for x in rows:          # nobody has an earlier event with the same lab
            assert x["d"] == min(r["event_date"] for r in ROWS if r["company"] == x["c"] and lab in r["counterparty"])


@release_only          # the workflow runs the tests before it rebuilds the page
def test_dashboard_carries_the_same_answers():
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    data = json.loads(re.search(r"window\.CI_DATA = (\{.*?\});\n", html, re.S).group(1).replace("<\\/", "</"))
    assert [x["big"] for x in data["questions"]] == [x["big"] for x in OUT.values()]
    assert all(x["q"] in (ROOT / "README.md").read_text(encoding="utf-8") for x in OUT.values())
