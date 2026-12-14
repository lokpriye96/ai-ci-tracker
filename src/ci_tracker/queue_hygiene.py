"""Keep the analyst review queue free of repeats.

News sites re-report one announcement for days (results, brokerage notes, trade press), so a
refresh can extract the same event several times under different wording, types or dates.
After every refresh and every analyst review, undecided queue rows that repeat a published
event or an earlier queue row (or are filed under the wrong competitor) are moved out of the
queue and logged in data/retired_ids.csv with the reason, so the pending count stays honest.
"""
from __future__ import annotations

import csv
from pathlib import Path

from .validate import queue_repeats


def _read(path: Path) -> tuple[list[str], list[dict]]:
    if not path.exists():
        return [], []
    with path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def prune_queue(review: Path, db: Path, retired: Path) -> list[str]:
    """Remove repeats from the queue file; return run-log lines (empty when nothing changed)."""
    fields, queue = _read(review)
    _, events = _read(db)
    drop = queue_repeats(queue, events)
    if not drop:
        return []
    with review.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(r for r in queue if r["event_id"] not in drop)
    with retired.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        for eid, why in drop.items():
            w.writerow([eid, "Removed from review queue", why])
    lines = [f"- Review queue tidy: {len(drop)} repeat(s) removed, logged in data/retired_ids.csv"]
    lines += [f"  - [Removed] {eid}: {why}" for eid, why in drop.items()]
    return lines
