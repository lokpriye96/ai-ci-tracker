# Agent test on past events (2027-01-01, test set)

- Events: 4 · model calls: 17 · average steps: 4.2
- Gave a clear answer: 3 of 4 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 3 of 3
- Approvals with the exact announcement date: 2 of 3 (the pipeline alone: 1)
- Approvals with an official source: 1 of 3

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| TCS-015 ✗ | approve | approve   | 2026-07-12 | 2026-07-13 | https://www.businesstoday.in/technology/news/story/tcs-plans-up-to-8900-ai-jobs-as-it-explores-ai-acquisitions-all-details-542504-2026-07-13 | 6 | TCS announced a targeted AI talent commitment to build a team of forward-deployed engineers for client AI solutions. (checks passed; note: An earlier article exists: 2026-07-12 "India's Tata Consultancy Services plans up to 8,900 AI deployment engineers, seeks AI acquisitions - Reuters" (Reuters)) |
| TCS-017 ask | approve | ask   | 2026-05-27 |  |  | 4 | Multiple sources confirm TCS and SKF partnered for AI-led transformation on 2026-05-27, but source URLs are inaccessible to extract a direct quote.  |
| ACN-014 ✓ | approve | approve   | 2026-12-02 | 2026-12-02 | https://finance.yahoo.com/technology/ai/articles/accenture-federal-services-partners-reflection-110629436.html | 6 | Accenture Federal Services partnered with Reflection to deploy open-weight AI models for federal agencies.  |
| CTS-018 ✓ | approve | approve   | 2026-12-07 | 2026-12-07 | https://www.bastillepost.com/global/article/6430243-tyro-selects-cognizant-to-unify-data-platform-and-deploy-agentic-ai-to-transform-the-merchant-experience | 1 | Cognizant announced a three-year engagement with Tyro to unify its data platform and deploy agentic AI.  |
