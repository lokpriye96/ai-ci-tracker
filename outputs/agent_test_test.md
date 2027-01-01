# Agent test on past events (2027-01-01, test set)

- Events: 12 · model calls: 63 · average steps: 5.2
- Gave a clear answer: 8 of 12 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 7 of 8
- Approvals with the exact announcement date: 5 of 7 (the pipeline alone: 2)
- Approvals with an official source: 3 of 7

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| TCS-015 ✗ | approve | approve   | 2026-07-12 | 2026-07-13 | https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions | 3 | TCS announced plans to build a team of 8,900 forward-deployed engineers for AI integration.  |
| HCL-016 ✓ | approve | approve   | 2026-11-17 | 2026-11-17 | https://finance.yahoo.com/news/hcltech-cohere-partner-build-deliver-172500180.html | 4 | Verified official press release announcing the HCLTech and Cohere partnership for sovereign AI.  |
| TCS-016 ✓ | approve | approve   | 2026-11-04 | 2026-11-04 | https://www.manilatimes.net/2026/11/22/business/sunday-business-it/tcs-ai-use-grows-human-control-stays/2475426 | 5 | TCS published an official global enterprise AI study examining workplace productivity and adoption.  |
| CTS-015 ✓ | approve | approve   | 2026-06-18 | 2026-06-18 | https://finance.yahoo.com/technology/ai/articles/entry-level-remains-essential-94-103000706.html | 7 | Cognizant and Pearson published their joint AI workforce study on June 18, 2026, establishing a verified thought leadership launch.  |
| CTS-016 ✗ | approve | reject RESULTS_NO_AI  | 2026-10-29 |  |  | 6 | Quarterly financial results with no AI-specific revenue disclosure; AI is mentioned only as a general tailwind across broad service lines.  |
| TCS-017 ask | approve | ask   | 2026-05-27 |  |  | 7 | Article text is unavailable and no readable source verifies the SKF contract.  |
| TCS-020 ✓ | approve | approve   | 2025-08-05 | 2025-08-05 | https://diginomica.com/tcs-wins-ai-driven-outcome-based-deal-transform-weatherford-oil-operations-heres-why-it-matters | 5 | TCS expanded its outsourcing partnership with Weatherford International through an AI-driven outcome-based contract.  |
| WIP-019 ask | approve | ask   | 2026-11-25 |  | https://www.freepressjournal.in/tech/wipro-wins-bp-finance-transformation-deal-to-take-over-around-3000-employees | 8 | Wipro partnered with BP to transform finance operations using AI and automation, absorbing 3,000 employees. (the page does not mention BP: it may be another announcement) |
| ACN-014 ✗ | approve | approve   | 2026-12-02 | 2026-12-03 | https://finance.yahoo.com/technology/ai/articles/accenture-federal-services-partners-reflection-110629436.html | 4 | Accenture Federal Services partnered with Reflection to deploy open-weight AI models for federal agencies. (checks passed; note: An earlier article exists: 2026-11-30 "Accenture Federal Services Partners with Databricks to Launch Lakehouse Lab to Deliver Mission-ready SI Across Government - Business Wire", published by Business Wire itself) |
| CTS-018 ✓ | approve | approve   | 2026-12-07 | 2026-12-07 | https://www.bastillepost.com/global/article/6430243-tyro-selects-cognizant-to-unify-data-platform-and-deploy-agentic-ai-to-transform-the-merchant-experience | 2 | Cognizant announced a three-year engagement with Tyro to unify data and deploy agentic AI.  |
| HCL-014 ask | reject | ask   |  |  |  | 4 | Duplicate of published event HCL-011 covering HCLTech's Q2 FY27 AI revenue. (HCL-011 ("HCLTech's annualised 'Advanced AI' revenue reaches $876M") does not look like the same announcement) |
| INF-013 ask | reject | ask   |  |  |  | 8 | Source article inaccessible; analyst must verify the AI scope and announcement date for the Crocs partnership.  |
