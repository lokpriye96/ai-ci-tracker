"""Run the verification agent on the events waiting in data/review_queue.csv.

  python run_agent.py                     check the waiting events the agent has not seen yet
  python run_agent.py --limit 5           at most 5 events in this run
  python run_agent.py --ids TCS-027       re-check chosen events
  python run_agent.py --eval              test the agent on past events whose right answer is known

Writes data/agent_review.csv (one row per waiting event), outputs/agent_brief.md (what the analyst
reads) and outputs/agent_log.md (every step the agent took). It never publishes: to take a recommendation,
the analyst types Accept in the event's `decision` column in data/review_queue.csv.
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass
from ci_tracker.agent import investigate  # noqa: E402
from ci_tracker.llm import QuotaExhausted, call_llm  # noqa: E402
from ci_tracker.review import (AGENT_FIELDS, load_memory, read_csv, sync_agent_review,  # noqa: E402
                               write_brief, write_csv)
from ci_tracker.validate import _overlap  # noqa: E402

AGENT = ROOT / "data" / "agent_review.csv"
GOLD = ROOT / "tests" / "fixtures" / "agent_gold.csv"
LOG = ROOT / "outputs" / "agent_log.md"
BACKUP_MODEL = "gemini-3.1-flash-lite"


class Budget:
    """Paces calls for the free tier (requests per minute) and caps them per run."""

    def __init__(self, calls: int, gap: float):
        self.left, self.gap, self.last, self.used = calls, gap, 0.0, 0

    def __call__(self, prompt, **kw):
        if self.left <= 0:
            raise QuotaExhausted("call budget for this run used up")
        wait = self.gap - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        self.last = time.time()
        self.left, self.used = self.left - 1, self.used + 1
        try:
            return call_llm(prompt, **kw)
        except QuotaExhausted:      # each free model has its own daily quota: switch once to the backup
            if os.getenv("CI_LLM_PROVIDER", "gemini") != "gemini" or os.getenv("CI_LLM_MODEL") == BACKUP_MODEL:
                raise
            print(f"  daily quota used up, continuing with {BACKUP_MODEL}", flush=True)
            os.environ["CI_LLM_MODEL"] = BACKUP_MODEL
            return call_llm(prompt, **kw)


def log_run(title: str, results: list, note: str = "") -> None:
    lines = [] if LOG.exists() else ["# Agent log\n", "Every step the verification agent took, newest run last.\n"]
    lines.append(f"\n## {title}")
    if note:
        lines.append(f"- {note}")
    for r in results:
        code = f" ({r.reason_code}{' of ' + r.duplicate_of if r.duplicate_of else ''})" if r.reason_code else ""
        lines.append(f"- **{r.event_id}** → {r.recommendation}{code}, {r.steps} steps: {r.reason}")
        lines += [f"  - {t}" for t in r.trace]
        if r.checks != "all checks passed":
            lines.append(f"  - checks: {r.checks}")
    with LOG.open("a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def run_queue(args, llm: Budget) -> int:
    memory = load_memory(ROOT)
    reviewed = sync_agent_review(ROOT)
    seen = {r["event_id"] for r in reviewed}
    wanted = set(args.ids or [])
    todo = [r for r in memory["waiting"] if (r["event_id"] in wanted if wanted else r["event_id"] not in seen)
            and not (r.get("decision") or "").strip() and not (r.get("analyst_note") or "").strip()]
    todo = todo[:args.limit] if args.limit else todo
    results, note = [], ""
    for ev in todo:
        try:
            r = investigate(ev, memory, max_steps=args.max_steps, llm=llm)
        except QuotaExhausted as exc:
            note = f"stopped early: {exc}; the remaining events wait for the next run"
            break
        except Exception as exc:  # one bad event or a service outage must not lose the others
            note = f"{ev['event_id']} not checked ({type(exc).__name__}: {str(exc)[:120]})"
            print("  !", note, flush=True)
            continue
        results.append(r)
        row = {k: getattr(r, k, "") for k in AGENT_FIELDS}
        row.update(company=ev["company"], original_date=ev["event_date"], original_source_url=ev["source_url"],
                   checked_on=date.today().isoformat())
        reviewed = [x for x in reviewed if x["event_id"] != r.event_id] + [row]
        write_csv(AGENT, reviewed, AGENT_FIELDS)     # saved after each event, so nothing is lost
        print(f"  {r.event_id}: {r.recommendation} {r.reason_code} {r.event_date} ({r.steps} steps) {r.reason}",
              flush=True)
    write_brief(ROOT)
    if results or note:
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        log_run(f"Run {stamp}", results,
                f"{len(results)} of {len(todo)} events checked · {llm.used} model calls" + (f" · {note}" if note else ""))
    print(f"Agent: {len(results)} of {len(todo)} events checked, {llm.used} calls. {note}")
    return 0


def run_eval(args, llm: Budget) -> int:
    """Known-answer test: past events exactly as the pipeline first extracted them. The published or decided
    version of each event is hidden from the agent, so it has to find the answer itself."""
    memory = load_memory(ROOT)
    gold = [g for g in read_csv(GOLD) if args.split in ("all", g["split"])]
    if args.ids:
        gold = [g for g in gold if g["event_id"] in args.ids]
    rows, results, stopped = [], [], ""
    for g in gold[:args.limit or None]:
        hidden = {"published": [r for r in memory["published"] if r["event_id"] != g["event_id"]],
                  "waiting": [], "decided": [r for r in memory["decided"] if r["event_id"] != g["event_id"]
                                             and not (r["company"] == g["company"] and _overlap(r, g) >= 0.5)]}
        try:
            r = investigate(g, hidden, max_steps=args.max_steps, llm=llm)
        except QuotaExhausted as exc:
            stopped = str(exc)
            break
        except Exception as exc:
            print("  !", g["event_id"], type(exc).__name__, str(exc)[:200], flush=True)
            continue
        results.append(r)
        ok_rec = r.recommendation == g["true_decision"]
        ok_date = r.event_date == g["true_date"] if ok_rec and g["true_decision"] == "approve" else None
        rows.append((g, r, ok_rec, ok_date))
        print(f"  {g['event_id']}: want {g['true_decision']} {g['true_date']} | got {r.recommendation} {r.reason_code} "
              f"{r.duplicate_of} {r.event_date} {r.source_tier} ({r.steps}) {r.reason} | {r.checks}", flush=True)
    n = len(rows)
    if not n:
        print("nothing evaluated", stopped)
        return 1
    clear = [x for x in rows if x[1].recommendation != "ask"]
    appr = [x for x in rows if x[3] is not None]
    wrong = [x for x in clear if not x[2]]
    out = [f"# Agent test on past events ({date.today().isoformat()}, {args.split} set)", "",
           f"- Events: {n} · model calls: {llm.used} · average steps: {sum(r.steps for r in results) / n:.1f}",
           f"- Gave a clear answer: {len(clear)} of {n} (the rest go to the analyst as \"ask\")",
           f"- Clear answers that match the analyst: {len(clear) - len(wrong)} of {len(clear)}",
           f"- Approvals with the exact announcement date: {sum(x[3] for x in appr)} of {len(appr)} "
           f"(the pipeline alone: {sum(x[0]['event_date'] == x[0]['true_date'] for x in appr)})",
           f"- Approvals with an official source: {sum(x[1].source_tier == 'Primary' for x in appr)} of {len(appr)}",
           "", "| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |",
           "|---|---|---|---|---|---|---|---|"]
    for g, r, ok, okd in rows:
        mark = "✓" if ok and okd is not False else ("ask" if r.recommendation == "ask" else "✗")
        out.append(f"| {g['event_id']} {mark} | {g['true_decision']} | {r.recommendation} {r.reason_code} {r.duplicate_of} | "
                   f"{g['true_date']} | {r.event_date} | {r.source_url or ''} | {r.steps} | "
                   f"{r.reason.replace('|', '/')} {'' if r.checks == 'all checks passed' else '(' + r.checks.replace('|', '/') + ')'} |")
    if stopped:
        out.append(f"\nStopped early: {stopped}")
    (ROOT / "outputs" / f"agent_test_{args.split}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    log_run(f"Test on past events {date.today().isoformat()} ({args.split})", results)
    print("\n".join(out[:8]))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--max-steps", type=int, default=8)
    ap.add_argument("--max-calls", type=int, default=int(os.getenv("CI_AGENT_MAX_CALLS", "200")))
    ap.add_argument("--gap", type=float, default=float(os.getenv("CI_AGENT_GAP", "5")))
    ap.add_argument("--eval", action="store_true")
    ap.add_argument("--split", default="all", choices=["all", "dev", "test"])
    args = ap.parse_args()
    llm = Budget(args.max_calls, args.gap)
    return run_eval(args, llm) if args.eval else run_queue(args, llm)


if __name__ == "__main__":
    sys.exit(main())
