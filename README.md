# AI-Powered Competitive Intelligence Tracker
### Who's winning the GenAI race in IT services?

An end-to-end competitive intelligence (CI) workflow. It uses an LLM to pull **launches, partnerships, acquisitions and AI disclosures** from public news, checks every event against its source, and turns the result into a **competitor database, battle cards and an interactive dashboard**.

**Competitors tracked (8):** Accenture · TCS · Infosys · Wipro · HCLTech · Cognizant · Capgemini · Tech Mahindra
**Window:** Jun 2025 – Dec 2026 · **Events:** 146 verified against their source, 10 awaiting analyst approval (updated 1 Jan 2027) · **Every event links to its source**

🔗 **Live dashboard:** https://lokpriye96.github.io/ai-ci-tracker/  
➡️ **Next: Project 2, Market analytics:** https://lokpriye96.github.io/genai-services-market-analytics/

![Dashboard preview](docs/dashboard_preview.png)

---

## The business question

In 2026 every IT services firm says it is "AI-first". A CI or strategy team needs to know:

1. **Who is moving fastest**, and with what kind of moves (buy, partner, build)?
2. **Who is allied with which model labs and platforms** (OpenAI, Anthropic, Google, Microsoft…)?
3. **What does it mean** for positioning, deal pursuit and the next 90 days?

Version 2 (January 2027) adds six sharper questions, now that the database is large enough to answer them.

## Key findings (as of 1 Jan 2027)

| # | Finding | So what |
|---|---|---|
| 1 | **Access to frontier models is table stakes.** 7 of 8 firms announced a tie-up with OpenAI or Anthropic, and 5 with both; all 8 work with Google Cloud; TCS is tied to all 8 partners on the map, Accenture and HCLTech to 7 each. | The edge has moved from *access* to *certified delivery capacity*. |
| 2 | **Talent is the product.** Cognizant has committed 25k people each to Claude and OpenAI and 18k to Gemini; TCS plans up to 8,900 forward-deployed engineers; Wipro has 1,500; Accenture is building a team of 1,000 for Gemini Enterprise; Capgemini runs "Outcome Deployed Engineer" pods. | Expect AI sold as named pods priced on outcomes. |
| 3 | **Two M&A playbooks.** Global majors buy scale (Capgemini–WNS $3.3B); Indian majors buy vertical tuck-ins. | WNS alone is worth more than every disclosed Indian acquisition in the tracker combined. |
| 4 | **Captive takeovers win deals.** HCLTech and TCS took over client GCCs in 2026; Infosys is building one for Truist. | GCC leaders now face offers to absorb their centres. |
| 5 | **AI services revenue disclosures can't be compared directly.** TCS reports $3.1B annualised (>10%); HCLTech $876M annualised; Infosys 10.5% of quarterly revenue (Q2 FY27). | Normalise the definitions before benchmarking. |
| 6 | **Sovereign / India AI** is a new axis (HCLTech–Sarvam and HCLTech–Cohere, TCS HyperVault, Capgemini with AWS and Microsoft, Accenture–Mistral, TechM–BharatGPT). | Regulated and public-sector buyers will weigh data location. |

## Six sharper questions

Every number is calculated from the event database ([`src/ci_tracker/questions.py`](src/ci_tracker/questions.py)). On the dashboard, the **Insights** tab shows each answer as a chart and what it means for someone buying IT services, competing for deals or running a GCC.

<!--questions-->
| # | Question | Answer | Key number |
|---|---|---|---|
| 1 | **What do they rent, and what do they buy?** | They rent the technology and buy the people. | **53 to 0** tie-ups against purchases in models, cloud, chips and platforms. 17 of 21 acquisitions bought services firms. |
| 2 | **How long does a first-mover lead last?** | Weeks or months, not years. | **35 days** is all Cognizant had with Anthropic before Accenture followed. With OpenAI, HCLTech had 154 days. |
| 3 | **Do they use what they sell?** | Most roll it out; few publish how many people use it. | **3 of 8** firms give a usage rate. 7 of 8 have announced a roll-out to their own staff. |
| 4 | **Where are they aiming, and where is it open?** | Banking is crowded, and most moves name no industry. | **59%** of moves name no industry. Where one is named, banking and insurance leads, with all 8 firms. |
| 5 | **What do clients actually sign?** | AI inside work they already run, not AI on its own. | **12 of 14** client contracts cover operations, the IT estate or a captive centre. Only 2 are data or AI programmes. |
| 6 | **How do you win the work without a pitch?** | Take on the client's own unit, and the contract comes with it. | **6 deals** by 4 firms moved a client's unit or team to the provider, and the work stayed with it. |
<!--/questions-->

Full write-up: [`outputs/key_findings.md`](outputs/key_findings.md) · Battle cards: [`outputs/battle_cards.md`](outputs/battle_cards.md)

---

## How it works

```mermaid
flowchart LR
    A[Collect<br/>GDELT news API, then Bing News,<br/>then Google News, or press-release URLs] --> B[Extract<br/>LLM to fixed JSON schema<br/>+ evidence quote]
    B --> C{Validate<br/>rule checks}
    C -->|pass or soft fail| E[Review queue]
    C -->|hard fail| F[Rejected log]
    E --> V[Verification agent<br/>searches, opens sources,<br/>recommends with proof]
    V --> K{Code checks<br/>the agent's proof}
    K -->|not proven| V
    K -->|advice| N[Analyst decides]
    N -->|approves| D[(Competitor database<br/>ci_events.csv)]
    N -->|rejects| J[Decision memory<br/>retired_ids.csv]
    J -.->|past decisions guide| V
    D --> G[Excel workbook<br/>live formulas]
    D --> H[Interactive dashboard]
    D --> I[Analyst findings<br/>+ battle cards]
```

**Why the validation layer matters:** LLMs can make up facts. Every extracted event must include an `evidence_quote` copied from the article, and the pipeline **checks that quote against the article text**. If it isn't found, the event goes to human review instead of the database. Other checks include:

| Check | Action |
|---|---|
| Company not in tracked list · invalid or future date · no source / blocked domain | **Reject** |
| Evidence quote not found in article (possible hallucination) | **Review** |
| USD value extracted but no USD figure in article | **Review** |
| Model confidence low · article text unavailable · event type missing | **Review** |
| Headline is about another tracked competitor (e.g. an HCLTech deal in a TCS-vs-HCLTech article) | **Reject** |
| Same counterparty within 30 days (name, short name or initials, any event type) · same results release · same priced deal or source article at any date · matching distinctive phrases | **De-duplicate** |
| A queued item that repeats a published event, an earlier queued item or a story the analyst already rejected | **Removed from queue** after every refresh and review, with the reason logged |
| Company newsroom / wire service / exchange filing vs media | **Source tier** (Primary / Secondary) |

### The verification agent

Collection, extraction and publishing are a fixed workflow, because they must give the same result every time. Checking an event is different: each one needs its own path to the original announcement. That step is an **AI agent**. It gets a goal, chooses its own next action (search, open a page, look up past records, finish) and stops when it can prove an answer.

| Layer | What it does |
|---|---|
| **Judgment** | The agent follows the analyst's written rules ([`prompts/analyst_judgment.md`](prompts/analyst_judgment.md)) and sees the decisions on the most similar past cases. |
| **Proof** | Plain code checks its answer: the page was really opened, the quote is really on it, the date is really supported, the duplicate ID is real. A failed check goes back to the agent, then to the analyst. |
| **Control** | The agent only recommends, in [`outputs/agent_brief.md`](outputs/agent_brief.md). It cannot publish: that needs a review decision. Every step it took is in [`outputs/agent_log.md`](outputs/agent_log.md). |

**Tested on past decisions (1 Jan 2027).** The agent was given 43 past events exactly as the pipeline first extracted them, with the recorded decisions hidden ([full result](outputs/agent_test_2027-01-01.md)). It gave a clear answer on 32 and left 11 to the analyst. All 32 matched the decision on record, and 14 of the 15 approved dates were exact (9 of 15 before the agent).

**Real use is harder than the test.** In its first run on waiting events, a source check of 13 answers found 3 wrong, and the causes were fixed. A later check of 30 answers against the sources found one more error, a repeat of a published deal marked as new, and 2 of 18 approved dates off by one or two days. The repeat is now a test case. This is why the agent recommends and never publishes.

It runs on a free API tier: at most 8 steps per event and a cap on calls per run. If the quota ends, the remaining events wait for the next run.

The test suite feeds in a deliberately **hallucinated acquisition**. The validator catches it and sends it to review (`tests/test_pipeline.py`).

## Outputs

| File | What it is |
|---|---|
| [`data/ci_events.csv`](data/ci_events.csv) | Structured competitor database (18 fields, source URL on every row) |
| [`outputs/CI_Tracker.xlsx`](outputs/CI_Tracker.xlsx) | Excel workbook: Events table, Company × Type matrix, Partner Map, Theme heat map, Key Findings, Insights, Battle Cards, Data Dictionary. The summary tables (Overview, Company × Type, Partner Map, Themes) are **live formulas**, so new rows update them. |
| [`docs/index.html`](docs/index.html) | Interactive dashboard in four views: **Overview** (headline numbers, how each firm plays, partner map, six findings as charts, timeline), **Insights** (six sharper questions as charts, with what each means for three kinds of reader), **Competitor brief** (peer comparison, compare-with-a-rival, talk track, one-page printable battle card) and **Evidence explorer** (filters, charts that filter the list, CSV download) |
| [`outputs/battle_cards.md`](outputs/battle_cards.md) | One card per competitor: positioning, AI assets, strengths, gaps, how to compete |

## Runs automatically on GitHub

The pipeline runs in **GitHub Actions** every Monday, and on demand from the Actions tab ("CI tracker refresh" → *Run workflow*).
The LLM step uses the **Gemini API**; its key is stored as an encrypted GitHub secret and never appears in the code.
Every run is recorded in [`outputs/run_log.md`](outputs/run_log.md): articles read, events extracted, verified, held for review and rejected, each with its source. New events from automated runs, including those that pass every rule check, wait in `data/review_queue.csv`. Only analyst-approved events enter the database, Excel and dashboard. Removed or merged event IDs are logged with the reason in [`data/retired_ids.csv`](data/retired_ids.csv) and are never reused.

**How an analyst approves events (no code):** open [`data/review_queue.csv`](data/review_queue.csv), click the pencil (Edit) icon, check each row's `source_url`, type `Accept` (take the agent's recommendation, with the date and source it found), `Approve` (publish the row as it stands) or `Reject` at the start of the row (the `decision` column), add a reason in `analyst_note` if useful, and click **Commit changes**. The **Apply analyst review** workflow then publishes approved events to the database, logs rejected ones in `retired_ids.csv`, re-runs the tests and rebuilds the Excel workbook and dashboard. A row that reuses an existing event ID or source article, or breaks the taxonomy, is not published; it stays in the queue with the reason.

**Live check:** after every publish, and daily at 9:00 AM IST, the **Live check** workflow fetches every file under `docs/` from the live site and compares it with the repo copy ([`tools/check_live.py`](tools/check_live.py)). If anything is stale or missing, the run fails and GitHub emails the owner.

**Layout and screenshot:** before anything is committed, both workflows run a visual check of every tab at five screen widths in light and dark mode ([`tests/check_layout.py`](tests/check_layout.py)) and re-take the screenshot above from the rebuilt dashboard ([`tools/render_preview.py`](tools/render_preview.py)), so the picture always shows the live numbers.

## Run it yourself

```bash
git clone https://github.com/lokpriye96/ai-ci-tracker.git
cd ai-ci-tracker
pip install -r requirements.txt

# 1. Offline demo: no API key needed (sample article + mock LLM)
python run_pipeline.py --demo

# 2. Real run: get a free Gemini API key at https://aistudio.google.com/apikey
cp .env.example .env           # paste your key into .env
python run_pipeline.py --days 7 --dry-run   # preview (GDELT news + LLM)
python run_pipeline.py --days 7             # add new events to the review queue

# 3. Rebuild Excel, battle cards and dashboard from the database
python build_outputs.py

# Tests
pytest -q
```

Switch LLM provider with `CI_LLM_PROVIDER=gemini | anthropic | openai` in `.env`. Model names change often, so set `CI_LLM_MODEL` if the default has been retired.

## Project structure

```
ai-ci-tracker/
├── run_pipeline.py            # collect → extract → validate → store
├── run_agent.py               # verification agent on the waiting events; --eval tests it
├── apply_review.py            # publishes the analyst's decisions
├── build_outputs.py           # Excel, markdown, dashboard
├── prompts/                   # extraction prompt, agent prompts, the analyst's judgment rules
├── src/ci_tracker/
│   ├── config.py              # competitors, taxonomy, source rules
│   ├── collect.py             # GDELT / Bing News / Google News + article text
│   ├── llm.py                 # Gemini / Claude / OpenAI adapters (plain REST)
│   ├── extract.py             # article → structured events
│   ├── validate.py            # guard-rails, de-duplication, decision memory
│   ├── agent.py               # the verification agent and the checks on its answers
│   ├── review.py              # agent brief, Accept, and the agent's scorecard
│   ├── questions.py           # the six sharper questions, calculated from the events
│   └── insights.py            # analyst findings and battle cards
├── src/dashboard_template.html
├── data/ci_events.csv         # the competitor database
├── outputs/                   # Excel + markdown deliverables
├── docs/                      # dashboard (GitHub Pages) + methodology
├── tools/                     # live check, README screenshot, headless browser helper
└── tests/                     # offline tests with fixtures
```

## Method and limitations

- **Sources:** public news and company press releases only. 68% of events come from primary sources (newsroom, wire service, filing); the rest from business and trade media.
- **Coverage:** weekly tracking began on 11 Nov 2026 and earlier months were filled in by looking back, so the number of moves per month or per firm reflects coverage as well as activity. Compare the mix, not the totals. A gap means "none tracked", not "none exists".
- **Human in the loop:** the LLM collects and structures the data; an analyst sets the rules and owns the findings. Nothing the pipeline or the agent finds is published without a review against its source. On 1 Jan 2027 the analyst delegated 39 of 49 waiting decisions to an AI assistant, which checked the sources (23 approved, 16 rejected), and kept 10 to decide himself. Two partner-map checks the same day added 18 announcements the tracker had missed. The 22 Nov 2026 review removed 5 duplicate or mislabelled events, merged 2 split announcements, corrected dates and sources, and added 7 events: 2 the pipeline had wrongly rejected, 3 cleared from the review queue and 2 it had missed. The 3 Dec 2026 review approved 12 and rejected 18 of 30 queued events (duplicates, awards, generic bookings and unverifiable items); see `data/retired_ids.csv` and `outputs/run_log.md`.
- **"Verified" has two meanings.** In the run log, `[Verified]` means the automated checks passed (the evidence quote was found in the article). In the database, `Verified` means the event was approved at review after its source was checked; only approved events enter `data/ci_events.csv`.
- **Coverage, not completeness:** the tracker shows what was announced and captured in the window. It is not a complete list of every partnership a firm has.
- **Not like-for-like financials:** AI-revenue figures use each company's own definition.
- See [`docs/methodology.md`](docs/methodology.md) for the taxonomy and the review protocol.

## How this was built

This project practises what it studies: AI-assisted research with human control.

- **AI tools used:** LLM assistants (Gemini, Claude, ChatGPT) for news collection, first-pass extraction and code scaffolding.
- **My role:** I set the business question, the competitor set and the taxonomy. I set the review rules, decide what is published, and own the findings and battle cards. When I delegate a batch of reviews to an AI assistant, the methodology says so.
- **Rule followed throughout:** no event enters the database without a source link, and no finding is published without an event ID behind it.

## Skills demonstrated

Competitive intelligence & battle cards · secondary research & source validation · LLM-assisted extraction (prompting, structured JSON output, hallucination controls) · Python data pipelines · Excel modelling with live formulas · dashboard design · insight synthesis for decision-makers

## Licence

- **Analysis, data outputs, dashboard and write-up:** © 2026 Utkarsh Saxena, licensed [CC BY-NC-ND 4.0](LICENSE-CONTENT.md). You may share them unchanged with credit, but not change them or use them commercially without permission.
- **Code** (`src/`, `prompts/`, `tests/`, pipeline scripts and workflow): [MIT](LICENSE-CODE).

---

**Author:** Utkarsh Saxena, Market & Competitive Intelligence professional (TMT) · [LinkedIn](https://www.linkedin.com/in/utkarsh-lokpriye-)

*Independent portfolio project built on public information. Not affiliated with, or endorsed by, any company named. Not investment advice.*
