# Agent test on past events (2027-01-01, dev set)

- Events: 10 · model calls: 49 · average steps: 4.9
- Gave a clear answer: 7 of 10 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 7 of 7
- Approvals with the exact announcement date: 2 of 3 (the pipeline alone: 1)
- Approvals with an official source: 1 of 3

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| CTS-013 ask | approve | ask   | 2026-11-18 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| ACN-012 ask | approve | ask   | 2026-11-30 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| TCS-021 ✗ | approve | approve   | 2026-05-12 | 2026-05-13 | https://finance.yahoo.com/news/tcs-partners-rezolve-ai-scale-093841349.html | 8 | TCS has partnered with Rezolve Ai to scale agentic AI commerce globally for retailers. (checks passed; note: An earlier article exists: 2026-05-12 "TCS and Rezolve Ai forge first-of-its-kind partnership to scale Agentic Commerce globally - Tata Consultancy Services" (Tata Consultancy Services)) |
| INF-017 ✓ | approve | approve   | 2026-01-07 | 2026-01-07 | https://finance.yahoo.com/news/infosys-cognition-announce-strategic-collaboration-103700723.html | 3 | Infosys announced a strategic partnership with Cognition to integrate Devin into its client landscape and internal engineering ecosystem.  |
| WIP-020 ✓ | approve | approve   | 2026-01-28 | 2026-01-28 | https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html | 5 | Wipro announced a strategic partnership with Factory.ai for agent-native software development on January 28, 2026.  |
| WIP-016 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 1 | Quarterly results reporting total contract value with no AI-specific figure.  |
| HCL-015 ask | reject | ask   |  |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| CAP-012 ✓ | reject | reject DUPLICATE CAP-007 |  |  |  | 1 | The same announcement is already published as CAP-007.  |
| TEM-012 ✓ | reject | reject UNVERIFIABLE  |  |  |  | 6 | No verifiable source or official announcement could be found for this launch.  |
| INF-014 ✓ | reject | reject RECOGNITION  |  |  |  | 1 | CMMI AI Maturity Level 5 is a certification and maturity level, which is excluded from tracked events.  |
