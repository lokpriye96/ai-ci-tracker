# Methodology

## 1. Scope
- **Question:** How are the leading IT services firms competing in generative and agentic AI?
- **Competitors:** Accenture, TCS, Infosys, Wipro, HCLTech, Cognizant, Capgemini, Tech Mahindra. These are the firms enterprise buyers and sourcing advisors most often benchmark against each other.
- **Window:** 1 Jun 2025 onward, extended with each weekly refresh (latest event: Dec 2026).
- **In scope:** AI-related acquisitions, investments, partnerships, platform launches, talent and CoE commitments, AI-led deals and GCC takeovers, AI services revenue disclosures, and portfolio moves that shape the AI strategy.

## 2. Taxonomy
| Field | Values |
|---|---|
| Event type | Acquisition, Partnership, Launch, Investment, Deal / GCC, Talent / CoE, Financial disclosure, Client proof point, Divestiture |
| Counterparty type | Frontier model lab, Hyperscaler, Enterprise platform, Chip / compute, AI-native firm, Domain consultancy, Client, Investor, … |
| Strategic theme | 20 themes, e.g. Frontier-lab alliance, Forward-deployed talent, GCC / captive takeover, Sovereign / India AI |
| Date precision | Day (announcement date), Reported (only the article's publish date was available) |
| Source tier | Primary, Secondary (see section 4) |

The full lists live in `src/ci_tracker/config.py`, so the taxonomy is version-controlled.

## 3. Pipeline
1. **Collect.** GDELT DOC API query per competitor (company + AI terms, last 14 days), with Bing News and then Google News RSS as fallbacks, or a list of press-release URLs from the analyst. Only headlines that name the company and look like an event (acquire, partner, launch, deal…) are sent to the LLM, capped at 6 per competitor per run. The sources are tried in that order and the first one that returns event-like headlines not seen before is used (Google News only if the other two return nothing). In the logged runs (Nov 2026), Bing News supplied the results for every competitor. GDELT returns an empty result instead of an error when rate-limited, so a GDELT failure is silent and passes to the next source.
2. **Extract.** The prompt (`prompts/extract_event.md`) tells the LLM to use only facts stated in the article, to write the summary in its own words, and to return an exact `evidence_quote`. Temperature is 0 and output is JSON.
3. **Validate.** Hard rules reject an event; soft rules send it to review (see README). Duplicates are matched within one company on: the same counterparty within 30 days whatever the event type (names match on full name, bracketed short name or initials, so HPE = Hewlett Packard Enterprise); two financial disclosures within 10 days, or within 90 days quoting the same USD figure; headline similarity above 60%; the same source URL and type; the same type within 14 days with closely matching summaries; and, within 7 days, shared distinctive phrases such as 'forward deployed' or 'Project Helix'. Three rules ignore dates: an acquisition, investment or divestiture with the same counterparty is one deal, a priced deal with the same counterparty and USD value is one deal, and one source article with the same counterparty is one announcement. An event whose headline is about another tracked competitor is rejected. After every refresh and every analyst review, undecided queue items that repeat a published event or an earlier queued item are removed and logged with the reason in `data/retired_ids.csv`. If the LLM leaves the company blank, the competitor whose news query found the article is used.
4. **Verify (AI agent).** `run_agent.py` takes each waiting event and looks for the original announcement. Unlike the other steps it has no fixed path: the model chooses its next action (search news, open a page, look up past records, finish), within 8 steps per event. It follows `prompts/analyst_judgment.md` and is shown the analyst's most similar past decisions. Code then checks its answer: the page was opened, the quote is on it, the date is shown by the page, by the release's own dateline, by the firm's or a wire service's headline, or by two news outlets, and a duplicate names a real event. It writes advice to `data/agent_review.csv` and `outputs/agent_brief.md`, and cannot publish. `data/agent_feedback.csv` records where the review agreed or overruled it, and who made the decision.
5. **Review.** Every new event lands in `data/review_queue.csv`: rule-passed events as *Awaiting approval*, the rest as *Needs review*. The analyst opens each source and approves, corrects or rejects it. Only approved events enter `data/ci_events.csv`. Removed or merged IDs go to `data/retired_ids.csv` with the reason and are never reused.
6. **Analyse.** Findings and battle cards in `src/ci_tracker/insights.py` cite event IDs, so every claim can be traced to a source.

## 4. Source rules
- **Primary:** company newsroom, PR Newswire, Business Wire, GlobeNewswire, NSE/BSE/SEC filings, partner press rooms, and verbatim republications of a company release on another site (the source name then says so, e.g. "PR Newswire via Finviz").
- **Secondary:** established business and trade media (Business Standard, Reuters syndication, TechCrunch, SiliconANGLE, IT Brief, etc.).
- **Not accepted alone:** forums, social media, personal blogs.
- Deal values are taken from the company's own release or stock-exchange filing wherever one exists; `value_note` records the basis (for example "up to", earn-outs, or excluding net debt). Values not stated in USD are kept in their original currency in `value_note` and are not converted.

## 5. Review protocol
The 60 seed events were collected with LLM-assisted web research. For each one, the analyst checked the date, the counterparty and any value against the linked source.

The first live runs (11 and 16 Nov 2026) published rule-passed events straight to the database. The analyst review on 22 Nov 2026 found that this let errors through, so the design changed:
- **Removed (5):** two repeat mentions of old deals (WNS, the $1.14B HCLTech deal), an award logged as a partnership, a 2024-25 case study outside the window, and a report about an AI-citation controversy logged as a partnership.
- **Merged (2):** two announcements the LLM had split into two events each (Tech Mahindra–Google Cloud, Wipro–Labelbox).
- **Corrected:** dates and sources moved to the original announcement (for example HCLTech FY26 results, Sarvam AI, Infosys–OpenAI, Wipro–Aggne), with primary sources where available.
- **Added:** real events the pipeline had rejected because the LLM left the company blank (Accenture–Qantas, Cognizant–Wizeline), cleared review-queue items (Cognizant Claude group, Tech Mahindra–Uniphore, HCLTech $876M AI run-rate), and gaps found in checking (HCLTech–Anthropic, Infosys Q2 FY27 AI services revenue).
- **Pipeline fixes:** rule-passed events now wait for approval; the duplicate check covers the review queue and repeat mentions of old deals; IDs are never reused. Each fix has a regression test.

Result of the 22 Nov review: 79 events, all verified against their source. The analyst approval of CTS-014 on 23 Nov brought the database to 80 events.

**3 Dec 2026 review.** 30 of the 40 queued events were reviewed against their sources; 10 were left for the next review. 12 were approved, several after correcting the date or moving to the original source (for example TCS–ABB, HCLTech–Cohere, Cognizant–Qualys, Tech Mahindra–Rezolve Ai). 18 were rejected: duplicates of existing events, items filed under the wrong company, awards and certifications, quarterly bookings with no AI angle, and single-source items that could not be verified. Result: 92 events.

**13 Dec 2026 review.** 13 of the 28 queued events were approved after checking each against its source; 15 stay in the queue for the next review. Several were corrected first: announcement dates instead of later news dates (for example Accenture–Reflection, Infosys–Cognition, TCS–Weatherford, TCS–Rezolve Ai), the company's own release as the source where one exists, and the SKF contract reclassified as a client deal. The Accenture–Jio venture is recorded as an investment of Accenture's $240M share. Result: 105 events.

**14 Dec 2026 check.** Accenture now matches TCS on frontier-lab partners (adding Reflection), so the findings say TCS and Cognizant jointly have the widest model bench (five model, cloud and chip partners each). CTS-014 is Cognizant's own learning centre, so its counterparty type was cleared; a test now requires a counterparty and its type to be set together.

Every removal, merge and rejection is listed in `data/retired_ids.csv`. Event IDs are assigned in the order events are found, not by date. One ID (WIP-012) was used twice before the ID-allocation fix of Nov 2026; both items were rejected and the log records both. New IDs are now allocated across the database, the review queue and the retired log, and a test checks that no ID appears twice.

## 6. Refresh cadence
Automated weekly in GitHub Actions (Mondays) using the Gemini API. The analyst clears `data/review_queue.csv` after each run by typing Accept (take the agent's recommendation), Approve or Reject in each row's `decision` column and committing; the *Apply analyst review* workflow (`apply_review.py`) publishes the decisions and rebuilds all outputs. Findings are re-written monthly.

**14 Dec 2026 queue tidy.** News sites re-report one announcement for days (results, brokerage notes, trade press), and four refreshes on 14 Dec took the queue from 15 to 46 items. 19 were repeats: 14 of published events (for example TCS's $3.1B AI services revenue, HCLTech's $876M run-rate and $1.14B deal, Tech Mahindra's forward-deployed engineering unit), 4 of other queued items, and 1 HCLTech–Anthropic item filed under TCS. They were removed and logged, the duplicate check was widened to catch them, and the queue is now tidied automatically. 27 items wait for analyst review; the 105 published events are unchanged.

**1 Jan 2027 decision memory.** Four items rejected in earlier reviews had come back into the queue from the same articles (INF-016, TCS-030, WIP-024, TEM-025), because the log kept the reason but not the story. `data/retired_ids.csv` now keeps the full record of all rejected, merged and removed items, the collector skips articles already decided on, and a story the analyst has rejected is not queued again. Items rejected as not verifiable are the exception: they can return if a new source appears. The 105 published events are unchanged.

**1 Jan 2027 date fix.** Bing News labels US Pacific clock time as GMT, so articles published before about 08:00 UTC were given the previous day's date. The collector now converts the time. Published events were not affected, because each date was checked against its source at review; waiting items found before this fix may still be a day early and are checked at review.

**1 Jan 2027 review.** 44 events were waiting. The analyst delegated 34 of the decisions to an AI assistant and kept 10 to decide himself. Each approval was checked against its source, and the company's own release or a wire copy was used wherever one could be opened. 21 were approved, several after a correction: Wipro's AI Proof research and Tech Mahindra–CynLr had the wrong date, TPG's investment in HyperVault is not counted as TCS spending, and survey figures the source did not support were removed. 13 were rejected: 3 repeats of published events, 3 items that could not be verified, 2 articles with no new announcement, 3 results or roundup articles, 1 cloud project with no AI angle and 1 internal training programme. TCS now has the widest bench of model, cloud and chip partners (six, adding AWS). "Investor" was added to the counterparty types. Result: 126 events, 10 waiting.

**1 Jan 2027, second batch.** The refresh that followed brought 5 new items, which the analyst also delegated. 2 were approved after moving to the original announcement: Cognizant's agentic finance service for Oracle (21 Dec) and Wipro's Microsoft 365 Copilot roll-out, first found in a December commentary piece but announced by Microsoft on 3 June. 3 were rejected: a trade-show preview, a general hiring plan and a repeat of an item already waiting. Result: 128 events, 10 waiting.
