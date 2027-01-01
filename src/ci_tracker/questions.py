"""Six sharper questions the event database can answer (dashboard tab "Insights").

Every number is calculated here from data/ci_events.csv, so the dashboard, the Excel
workbook and the markdown always say the same thing. The analyst's judgement sits in the
small tables below (which client handed over what, which purchase came with a contract,
who reported staff usage) and in the "what it means" lines. A newly approved contract that
is not in the table yet is placed by its theme, so an approval never breaks the build.
"""
from __future__ import annotations

import re
from collections import defaultdict
from datetime import date

from .config import COMPANIES

PARTNER = {"Partnership", "Launch", "Talent / CoE"}
BUY = {"Acquisition", "Investment"}

# Layers of the AI stack, from the technology down to the people who deliver it
LAYERS = [
    ("AI models", ["Frontier model lab"]),
    ("Cloud", ["Hyperscaler"]),
    ("Chips and servers", ["Chip / compute"]),
    ("Enterprise platforms", ["Enterprise platform"]),
    ("Software products", ["Software product"]),
    ("AI start-ups", ["AI-native firm"]),
    ("Services firms", ["Domain consultancy", "Engineering services firm", "Managed services firm", "Cloud services firm",
                        "BPM / operations firm", "Data & analytics firm", "Contract / book of business", "Captive / GCC"]),
]
TECH_LAYERS = ["AI models", "Cloud", "Chips and servers", "Enterprise platforms"]
LABS = ["OpenAI", "Anthropic"]

# What each client contract is mainly about. Contracts not listed here are placed by SCOPE_BY_THEME.
SCOPES = ["IT estate and networks", "Business operations", "Captive centre (GCC)", "Data and AI programme"]
CONTRACTS = {
    "HCL-005": ("Fortune Global 50 firm", 0), "TCS-017": ("SKF", 0), "TCS-014": ("ABB", 0), "TCS-027": ("Agfa", 0),
    "INF-021": ("TITAN Group", 0),
    "TCS-020": ("Weatherford", 1), "ACN-010": ("Mondelēz", 1), "ACN-009": ("Qantas", 1), "WIP-019": ("bp", 1),
    "HCL-008": ("Guardian", 2), "TCS-008": ("Best Buy", 2), "INF-009": ("Truist", 2),
    "CTS-018": ("Tyro", 3), "CAP-008": ("Telia Sweden", 3),
}

SCOPE_BY_THEME = {"Intelligent operations": 1, "GCC / captive takeover": 2, "Agentic AI offering": 3, "Vertical / domain depth": 3,
                  "Data & analytics": 3}      # any other theme: IT estate and networks

# A client's own unit or team moved to the provider, and the provider kept the work
SWAPS = [
    ("WIP-004", "Olam", "IT arm Mindsprint, 3,200+ staff", "$375M", "8-year contract worth $1B+"),
    ("WIP-001", "Samsung / HARMAN", "HARMAN's DTS engineering unit, 5,600+ staff", "$375M", "Services agreement with Samsung and HARMAN"),
    ("HCL-008", "Guardian", "India centre, ~2,000 engineers", "$10.5M", "7-year AI-led contract"),
    ("TCS-008", "Best Buy", "India centre and its staff", "Not disclosed", "Multi-year contract"),
    ("ACN-012", "Volkswagen", "70% of engineering firm IAV", "Not disclosed", "VW stays as anchor client"),
    ("WIP-019", "bp", "~3,000 finance staff", "No price reported", "Runs bp's finance operations from 2027"),
]

# Own-staff roll-outs: (event, tool, staff in thousands or None, stage, usage rate or None, what the rate measures)
ADOPTION = [
    ("CTS-028", "Claude", 350, "planned", None, "up to 350,000"),
    ("WIP-026", "Microsoft 365 Copilot", 100, "live", 95, "monthly active"),
    ("INF-023", "Microsoft 365 Copilot", 100, "live", 91, "monthly active"),
    ("TCS-036", "Microsoft 365 Copilot", 100, "live", 86, "of licensed staff, daily work"),
    ("TEM-019", "Gemini Enterprise", 50, "planned", None, "50,000"),
    ("ACN-001", "ChatGPT Enterprise", None, "live", None, "tens of thousands"),
    ("HCL-001", "ChatGPT Enterprise", None, "live", None, "number not given"),
]

INDUSTRIES = {
    "Banking and insurance": ["bfsi", "banking", "insurance", "payments", "fs", "fintech"],
    "Manufacturing and engineering": ["manufacturing", "construction", "infrastructure", "building materials", "automotive",
                                      "aerospace", "defence", "industrial", "technology"],
    "Telecom and media": ["telecom", "media"],
    "Health and life sciences": ["healthcare", "life sciences"],
    "Retail and consumer": ["retail", "consumer goods", "wholesale", "food & agri-business"],
    "Public sector and education": ["public sector", "us federal", "education"],
    "Energy and utilities": ["energy", "utilities", "oilfield services"],
    "Travel and logistics": ["travel", "logistics"],
}
GENERIC = {"cross-industry", "enterprise", ""}
AUDIENCES = [("buyer", "Buying IT services"), ("seller", "Competing for deals"), ("gcc", "Running a GCC")]


def industries_of(row: dict) -> set[str]:
    """Industry groups an event names. A label in no group counts as 'no industry' (see unknown_industries)."""
    out = set()
    for token in re.split(r"\s*/\s*", row.get("industry_focus", "")):
        token = token.strip().lower()
        if token in GENERIC:
            continue
        group = next((g for g, words in INDUSTRIES.items() if token in words), None)
        if group:
            out.add(group)
    return out


def unknown_industries(rows: list[dict]) -> set[str]:
    """Labels that sit in no group, so the analyst can add them to INDUSTRIES."""
    words = {w for ws in INDUSTRIES.values() for w in ws} | GENERIC
    return {t for r in rows for t in (x.strip().lower() for x in r.get("industry_focus", "").split("/")) if t not in words}


def contract_of(row: dict) -> tuple[str, int]:
    """Client name and scope of a contract: the analyst's entry, else placed by theme."""
    return CONTRACTS.get(row["event_id"]) or (re.sub(r"\s*\(.*?\)", "", row["counterparty"]).strip() or "Client not named",
                                              SCOPE_BY_THEME.get(row["strategic_theme"], 0))


def _ids(rows) -> str:
    return ", ".join(r["event_id"] for r in rows)


def build(rows: list[dict]) -> list[dict]:
    by_id = {r["event_id"]: r for r in rows}

    # 1. rent or buy
    layers = []
    for name, types in LAYERS:
        hit = [r for r in rows if r["counterparty_type"] in types]
        layers.append({"l": name, "partner": [r["event_id"] for r in hit if r["event_type"] in PARTNER],
                       "buy": [r["event_id"] for r in hit if r["event_type"] in BUY]})
    tech = [x for x in layers if x["l"] in TECH_LAYERS]
    rent, bought = sum(len(x["partner"]) for x in tech), sum(len(x["buy"]) for x in tech)
    acq = [r for r in rows if r["event_type"] == "Acquisition"]
    services = [r for r in acq if r["counterparty_type"] in dict(LAYERS)["Services firms"]]

    # 2. how long a lead lasts
    lead = {}
    for lab in LABS:
        first: dict[str, dict] = {}
        for r in sorted(rows, key=lambda r: r["event_date"]):
            if lab in r["counterparty"]:
                first.setdefault(r["company"], r)
        start = date.fromisoformat(min(r["event_date"] for r in first.values()))
        lead[lab] = [{"c": c, "id": r["event_id"], "d": r["event_date"], "n": (date.fromisoformat(r["event_date"]) - start).days}
                     for c, r in sorted(first.items(), key=lambda x: x[1]["event_date"])]
    oa, an = lead["OpenAI"], lead["Anthropic"]

    # 3. own use
    use = [{"c": by_id[i]["company"], "id": i, "tool": t, "k": k, "stage": s, "rate": p, "note": n} for i, t, k, s, p, n in ADOPTION]
    rated = [u for u in use if u["rate"]]

    # 4. industries
    grid = {g: defaultdict(list) for g in INDUSTRIES}
    named = []
    for r in rows:
        groups = industries_of(r)
        if groups:
            named.append(r)
        for g in groups:
            grid[g][r["company"]].append(r["event_id"])
    order = sorted(grid, key=lambda g: (-sum(len(v) for v in grid[g].values()), g))
    table = [{"g": g, "cells": {c: grid[g].get(c, []) for c in COMPANIES}, "firms": len(grid[g])} for g in order]
    generic = round(100 * (len(rows) - len(named)) / len(rows))
    thin = [t["g"] for t in table[-2:]]

    # 5. client contracts
    deals = sorted((r for r in rows if r["event_type"] == "Deal / GCC"), key=lambda r: r["event_date"], reverse=True)
    columns = [{"s": s, "deals": [{"id": r["event_id"], "client": contract_of(r)[0], "c": r["company"], "d": r["event_date"]}
                                  for r in deals if contract_of(r)[1] == k]} for k, s in enumerate(SCOPES)]
    running = sum(len(c["deals"]) for c in columns[:3])

    # 6. swaps
    swaps = [{"id": i, "c": by_id[i]["company"], "client": cl, "unit": u, "paid": p, "won": w} for i, cl, u, p, w in SWAPS]
    swap_firms = len({s["c"] for s in swaps})

    return [
        {"key": "rent", "step": "Everyone rents the same AI", "q": "What do they rent, and what do they buy?",
         "a": "They rent the technology and buy the people", "big": f"{rent} to {bought}",
         "sub": f"tie-ups against purchases in models, cloud, chips and platforms. {len(services)} of {len(acq)} acquisitions bought services firms",
         "data": layers,
         "evidence": f"Models, cloud, chips and platforms: {rent} tie-ups and {bought} acquisitions or stakes. Acquisitions of services firms: {len(services)} of {len(acq)} [{_ids(services)}]. "
                     f"The other {len(acq) - len(services)} bought AI or software [{_ids([r for r in acq if r not in services])}].",
         "care": "This counts tracked announcements. It shows how firms get each layer, not how much they spend on it.",
         "buyer": "Your provider's AI tools are largely its rival's too. Choose on who will do the work and how well they know your industry.",
         "seller": "Don't lead with partner logos. Lead with the specialists you own, because rivals cannot rent them.",
         "gcc": "Your centre can work with the same clouds and labs directly. Its edge is how well it knows the business."},
        {"key": "lead", "step": "A lead is copied in months", "q": "How long does a first-mover lead last?",
         "a": "Weeks or months, not years", "big": f"{an[1]['n']} days",
         "sub": f"is all {an[0]['c']} had with Anthropic before {an[1]['c']} followed. With OpenAI, {oa[0]['c']} had {oa[1]['n']} days",
         "data": lead,
         "evidence": "OpenAI: " + ", ".join(f"{x['c']} [{x['id']}]" for x in oa) + ". Anthropic: " + ", ".join(f"{x['c']} [{x['id']}]" for x in an)
                     + f". {len(oa)} firms announced OpenAI within {oa[-1]['n']} days of each other, and {len(an)} announced Anthropic within {an[-1]['n']} days.",
         "care": "Day 0 is the first direct tie-up found since June 2025. Older or three-way arrangements are not counted.",
         "buyer": "Don't pick a provider because it was first with a lab. Rivals have matched each tie-up within months.",
         "seller": "Turn a new alliance into a client reference fast, before the next firm announces the same one.",
         "gcc": "There is no need to lock in early for model access. The list of partners with the same model keeps growing."},
        {"key": "use", "step": "Few show their own use", "q": "Do they use what they sell?",
         "a": "Most roll it out; few publish how many people use it", "big": f"{len(rated)} of {len(COMPANIES)}",
         "sub": f"firms give a usage rate. {len({u['c'] for u in use})} of {len(COMPANIES)} have announced a roll-out to their own staff",
         "data": use,
         "evidence": "Usage reported: " + ", ".join(f"{u['c']} {u['rate']}% [{u['id']}]" for u in rated) + ". Roll-out announced without a usage rate: "
                     + ", ".join(f"{u['c']} [{u['id']}]" for u in use if not u["rate"]) + ".",
         "care": "The rates are company-reported and not like for like: Wipro and Infosys give monthly active users, TCS gives licensed staff using AI in daily work.",
         "buyer": "Ask for the usage rate, not the licence count. It shows whether the provider has changed how its own people work.",
         "seller": "Publish your own usage and what it changed. Few firms do, so it still stands out.",
         "gcc": "Use 86–95% active use as a reference for your own roll-out, and check what 'active' means first."},
        {"key": "where", "step": "Banking is crowded", "q": "Where are they aiming, and where is it open?",
         "a": "Banking is crowded, and most moves name no industry", "big": f"{generic}%",
         "sub": f"of moves name no industry. Where one is named, {table[0]['g'].lower()} leads, with {'all ' if table[0]['firms'] == len(COMPANIES) else ''}{table[0]['firms']} firms",
         "data": table,
         "evidence": f"{len(named)} of {len(rows)} moves name an industry. " + "; ".join(
             f"{t['g']}: {sum(len(v) for v in t['cells'].values())} moves, {t['firms']} firms" for t in table) + ". A move can name more than one industry. "
                     f"{table[0]['g']} [{', '.join(i for v in table[0]['cells'].values() for i in v)}]. "
                     + " ".join(f"{t['g']} [{', '.join(i for v in t['cells'].values() for i in v)}]." for t in table[-2:]),
         "care": "Few moves in an industry means little was tracked there. It does not prove the market is empty.",
         "buyer": f"In banking and insurance you can make all eight compete. In {thin[0].split(' ')[0].lower()} or {thin[1].split(' ')[0].lower()}, test for real experience.",
         "seller": "An offer built for a thinly covered industry meets fewer rivals than one more banking agent.",
         "gcc": "Most offers on the market are generic. Use cases built for your industry are where your centre can win."},
        {"key": "sign", "step": "Clients sign for running work", "q": "What do clients actually sign?",
         "a": "AI inside work they already run, not AI on its own", "big": f"{running} of {len(deals)}",
         "sub": "client contracts cover operations, the IT estate or a captive centre. "
                f"Only {len(deals) - running} are data or AI programmes",
         "data": columns,
         "evidence": " ".join(f"{c['s']}: " + ", ".join(f"{d['client']} [{d['id']}]" for d in c["deals"]) + "." for c in columns),
         "care": f"These are the {len(deals)} contracts that reached the news, so large deals weigh more than small ones.",
         "outside": "HFS Research's CEO Phil Fersht said most large deals are still traditional outsourcing with AI built in.",
         "link": ["HFS Research, 27 Jul 2026", "https://www.hfsresearch.com/?p=210929"],
         "buyer": "Put AI targets into the contract you are about to renew. That is where other clients are using it.",
         "seller": "Pitch AI as a better way to run what the client already has. A stand-alone agent looks like the harder first sale.",
         "gcc": f"{len(columns[2]['deals'])} of {len(deals)} deals were about a captive centre. Show what yours runs better before someone offers to run it."},
        {"key": "swap", "step": "So they take on the unit", "q": "How do you win the work without a pitch?",
         "a": "Take on the client's own unit, and the contract comes with it", "big": f"{len(swaps)} deals",
         "sub": f"by {swap_firms} firms moved a client's unit or team to the provider, and the work stayed with it",
         "data": swaps,
         "evidence": " ".join(f"{s['c']} and {s['client']}: {s['unit']} [{s['id']}]." for s in swaps),
         "care": "Public terms only. Prices are disclosed for three of the six.",
         "buyer": "A unit or team can be part of the price. Agree staff terms, data and exit before you hand it over.",
         "seller": "Look for clients with a centre or IT arm they no longer want to run. The contract can come with it.",
         "gcc": "Know what your centre is worth, and your plan to stay independent, before a provider makes the first offer."},
    ]
