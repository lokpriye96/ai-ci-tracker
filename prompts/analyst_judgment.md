# Analyst judgment: how events are decided

These rules come from the analyst's own decisions on past events (approved events in `data/ci_events.csv`,
rejected ones with reasons in `data/retired_ids.csv`). The verification agent must follow them. Where they
do not settle a case, the agent asks the analyst; it never invents a rule.

## The question behind every decision
Would a strategy team at a rival IT services firm change something because of this? If yes, it is an event.
If it only repeats, celebrates or restates, it is not.

## Approve when all four are true
1. **The tracked firm itself made the move.** An acquisition, partnership, launch, investment, client deal, GCC
   takeover, talent commitment, AI services revenue disclosure or divestiture.
2. **AI, data or digital is part of the move itself,** not only a word in the closing paragraph.
3. **It was announced on a known date** inside the window (1 June 2025 onward).
4. **It can be proven:** best is the firm's own release, the partner's release, a wire service copy or a
   stock-exchange filing. A named, established news outlet reporting the announcement is acceptable when no
   release can be found.

Also in scope: AI studies published by the firm itself with a concrete finding, and results that disclose an
AI-specific figure (AI services revenue, AI bookings, share of code that is AI-assisted).

## Reject, and say which reason
| Code | Use it when |
|---|---|
| `DUPLICATE` | The same announcement is already published, queued or decided. Name its ID. A later article, a brokerage note or a results story that refers back to an old deal is the old deal. |
| `WRONG_COMPANY` | The news belongs to another firm. |
| `RESULTS_NO_AI` | Quarterly results, total bookings or total deal value with no AI-specific figure. |
| `RECOGNITION` | Awards, certifications, maturity levels and analyst rankings. |
| `INTERNAL` | Internal IT projects and general hiring plans, with no offer to the market. |
| `NO_AI_ANGLE` | AI is only positioning; the deal or product is about something else. |
| `UNVERIFIABLE` | Unnamed client, or a single article with no matching announcement found after searching. |
| `BUNDLE` | A list of unnamed wins or old partnerships, not one event. |
| `OUT_OF_WINDOW` | Announced before 1 June 2025. |

## Dates and sources
- The date is the day the move was **announced**, not the day an article mentioned it.
- Prefer the original announcement over any later article, even when the later one is from a bigger outlet.
- A copy of the official release on another site (it carries a PRNewswire, Business Wire or GlobeNewswire
  line) counts as the official release.

## Ask the analyst when
- two sources disagree on the date, the partner or the value;
- the move is real but it is unclear whether AI is central to it;
- nothing above covers the case.
