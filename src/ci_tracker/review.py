"""The analyst's side of the verification agent: its memory, its answers and the brief the analyst reads."""
from __future__ import annotations

import csv
import os
from datetime import date
from pathlib import Path

AGENT_FIELDS = ["event_id", "company", "recommendation", "reason_code", "duplicate_of", "reason", "event_date",
                "original_date", "source_name", "source_url", "original_source_url", "source_tier",
                "evidence_quote", "checks", "steps", "checked_on"]


FEEDBACK_FIELDS = ["event_id", "company", "agent_recommendation", "agent_reason", "decision", "agreed",
                   "note", "decided_on", "decided_by"]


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
           "or **Reject**. " + score_line(root)]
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
                note = f" **Check:** {cell(r['checks'].split('note: ')[1])}." if "note: " in r["checks"] else ""
                out.append(f"| {r['event_id']} | {what} | {d} | {src} | {cell(r['reason'])}{note} |")
            else:
                code = f"{r['reason_code']}{' of ' + r['duplicate_of'] if r['duplicate_of'] else ''}: " if r["reason_code"] else ""
                extra = ("" if r["checks"] in ("", "all checks passed") else
                         f" **Check:** {cell(r['checks'].split('note: ')[-1])}.")
                out.append(f"| {r['event_id']} | {what} | {code}{cell(r['reason'])}{extra} |")
    if left:
        out += ["", f"## Not checked yet ({len(left)})", ", ".join(left)]
    (root / "outputs" / "agent_brief.md").write_text("\n".join(out) + "\n", encoding="utf-8")


def take_recommendation(row: dict, rec: dict | None) -> str:
    """Put the agent's recommendation on the queue row. Returns 'approve', 'reject' or '' (nothing to take)."""
    if not rec or rec.get("recommendation") not in ("approve", "reject"):
        return ""
    if rec["recommendation"] == "reject":
        why = f"{rec['reason_code']}{' of ' + rec['duplicate_of'] if rec.get('duplicate_of') else ''}: {rec['reason']}"
        row["analyst_note"] = row.get("analyst_note") or why
        return "reject"
    row.update(event_date=rec["event_date"], date_precision="Day", source_name=rec["source_name"],
               source_url=rec["source_url"], source_tier=rec["source_tier"], evidence_quote=rec["evidence_quote"])
    return "approve"


def log_feedback(path: Path, decided: list[tuple[dict, str]], advice: dict[str, dict]) -> None:
    """The agent's scorecard: what it recommended and what was decided. `decided_by` keeps the analyst's own
    decisions apart from a batch he delegated, so the score never counts one AI agreeing with another."""
    rows = []
    for ev, decision in decided:
        rec = advice.get(ev["event_id"])
        if rec:
            rows.append({"event_id": ev["event_id"], "company": ev["company"], "agent_recommendation": rec["recommendation"],
                         "agent_reason": rec["reason"], "decision": decision,
                         "agreed": "-" if rec["recommendation"] == "ask" else
                         ("yes" if rec["recommendation"] == decision else "no"),
                         "note": ev.get("analyst_note") or "", "decided_on": date.today().isoformat(),
                         "decided_by": os.getenv("CI_DECIDED_BY") or "Analyst"})   # set it when the analyst delegates a batch
    if rows:
        write_csv(path, read_csv(path) + rows, FEEDBACK_FIELDS)


def score_line(root: Path) -> str:
    fb = [r for r in read_csv(root / "data" / "agent_feedback.csv") if r["agreed"] in ("yes", "no")
          and r.get("decided_by", "Analyst") == "Analyst"]
    return (f"So far the analyst agreed with {sum(r['agreed'] == 'yes' for r in fb)} of its {len(fb)} recommendations."
            if fb else "")


def refresh_agent_files(root: Path) -> None:
    """Keep the agent's files in step with the queue after a refresh or a review."""
    if (root / "data" / "agent_review.csv").exists():
        sync_agent_review(root)
        write_brief(root)
