"""The analyst's side of the verification agent: its memory, its answers and the brief the analyst reads."""
from __future__ import annotations

import csv
from pathlib import Path

AGENT_FIELDS = ["event_id", "company", "recommendation", "reason_code", "duplicate_of", "reason", "event_date",
                "original_date", "source_name", "source_url", "original_source_url", "source_tier",
                "evidence_quote", "checks", "steps", "checked_on"]


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def load_memory(root: Path) -> dict:
    d = root / "data"
    return {"published": read_csv(d / "ci_events.csv"), "waiting": read_csv(d / "review_queue.csv"),
            "decided": read_csv(d / "retired_ids.csv")}


def sync_agent_review(root: Path) -> list[dict]:
    """Keep only recommendations whose event is still waiting."""
    path = root / "data" / "agent_review.csv"
    rows = read_csv(path)
    waiting = {r["event_id"] for r in read_csv(root / "data" / "review_queue.csv")}
    keep = [r for r in rows if r["event_id"] in waiting]
    if len(keep) != len(rows):
        write_csv(path, keep, AGENT_FIELDS)
    return keep


def write_brief(root: Path) -> None:
    """outputs/agent_brief.md: one short line per waiting event, ready to decide."""
    queue = {r["event_id"]: r for r in read_csv(root / "data" / "review_queue.csv")}
    rows = [r for r in sync_agent_review(root) if r["event_id"] in queue]
    cell = lambda s: str(s or "").replace("|", "/").replace("\n", " ")
    groups = [("approve", "Ready to approve", "The agent found and opened the announcement."),
              ("ask", "Needs your judgment", "The agent could not settle these, or the checks did not accept its answer."),
              ("reject", "Suggested rejections", "")]
    left = [i for i in queue if i not in {r["event_id"] for r in rows}]
    out = ["# Analyst brief: events waiting for a decision", "",
           f"{len(queue)} events waiting · {len(rows)} checked by the verification agent · {len(left)} not checked yet.",
           "", "The agent only recommends. To decide, open `data/review_queue.csv` and type in the `decision` column: "
           "**Accept** (take the recommendation below, with its date and source), **Approve** (publish the row as it is) "
           "or **Reject**."]
    for rec, title, sub in groups:
        sel = [r for r in rows if r["recommendation"] == rec]
        out += ["", f"## {title} ({len(sel)})"] + ([sub] if sub and sel else [])
        if not sel:
            continue
        if rec == "approve":
            out += ["", "| Event | What happened | Date | Source | Why |", "|---|---|---|---|---|"]
        else:
            out += ["", "| Event | What happened | Reason |", "|---|---|---|"]
        for r in sel:
            q = queue[r["event_id"]]
            what = f"[{cell(q['headline'])}]({q['source_url']})"
            if rec == "approve":
                d = r["event_date"] + (f" (was {q['event_date']})" if r["event_date"] != q["event_date"] else "")
                src = f"[{cell(r['source_name']) or 'source'}]({r['source_url']}), " + (
                    "official" if r["source_tier"] == "Primary" else "media")
                out.append(f"| {r['event_id']} | {what} | {d} | {src} | {cell(r['reason'])} |")
            else:
                code = f"{r['reason_code']}{' of ' + r['duplicate_of'] if r['duplicate_of'] else ''}: " if r["reason_code"] else ""
                extra = f" Checks: {cell(r['checks'])}." if r["checks"] not in ("", "all checks passed") else ""
                out.append(f"| {r['event_id']} | {what} | {code}{cell(r['reason'])}{extra} |")
    if left:
        out += ["", f"## Not checked yet ({len(left)})", ", ".join(left)]
    (root / "outputs" / "agent_brief.md").write_text("\n".join(out) + "\n", encoding="utf-8")
