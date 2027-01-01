"""Keep the analyst review queue free of repeats.

News sites re-report one announcement for days (results, brokerage notes, trade press), so a
refresh can extract the same event several times under different wording, types or dates.
After every refresh and every analyst review, undecided queue rows that repeat a published
event, an earlier queue row or something the analyst has already rejected (or are filed under
the wrong competitor) are moved out of the queue and logged in data/retired_ids.csv with the
reason, so the pending count stays honest and no one decides the same item twice.
"""
from __future__ import annotations

import csv
from pathlib import Path

from .validate import decided_before, queue_repeats

# what the log keeps about every removed event, so the pipeline remembers the decision
MEMORY_FIELDS = ["event_id", "action", "reason", "company", "event_date", "event_type",
                 "counterparty", "headline", "summary", "source_url"]


def _read(path: Path) -> tuple[list[str], list[dict]]:
    if not path.exists():
        return [], []
    with path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def _touched(row: dict) -> bool:
    """The analyst has already written a decision or a note on this row."""
    return bool((row.get("decision") or "").strip() or (row.get("analyst_note") or "").strip())


def log_retired(path: Path, rows: list[tuple[dict, str, str]]) -> None:
    """Append (event, action, reason) entries to the decision log, creating it if needed."""
    is_new = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=MEMORY_FIELDS, extrasaction="ignore")
        if is_new:
            w.writeheader()
        for ev, action, reason in rows:
            w.writerow({**{k: ev.get(k) or "" for k in MEMORY_FIELDS}, "action": action, "reason": reason})


def prune_queue(review: Path, db: Path, retired: Path) -> list[str]:
    """Remove repeats from the queue file; return run-log lines (empty when nothing changed)."""
    fields, queue = _read(review)
    _, events = _read(db)
    _, decided = _read(retired)
    drop = queue_repeats(queue, events)
    for row in queue:
        past = None if row["event_id"] in drop or _touched(row) else decided_before(row, decided)
        if past:
            drop[row["event_id"]] = f"Already decided as {past['event_id']}: {past['reason']}"
    if not drop:
        return []
    with review.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(r for r in queue if r["event_id"] not in drop)
    log_retired(retired, [(r, "Removed from review queue", drop[r["event_id"]])
                          for r in queue if r["event_id"] in drop])
    lines = [f"- Review queue tidy: {len(drop)} repeat(s) removed, logged in data/retired_ids.csv"]
    lines += [f"  - [Removed] {eid}: {why}" for eid, why in drop.items()]
    return lines
