# Agent test on past events (2027-01-01, test set)

- Events: 3 · model calls: 11 · average steps: 3.7
- Gave a clear answer: 3 of 3 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 3 of 3
- Approvals with the exact announcement date: 1 of 2 (the pipeline alone: 1)
- Approvals with an official source: 0 of 2

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| WIP-019 ✓ | approve | approve   | 2026-11-25 | 2026-11-25 | https://www.moneycontrol.com/news/business/information-technology/wipro-wins-finance-transformation-deal-from-bp-to-absorb-around-3-000-employees-14088899.html | 7 | Wipro secured a major strategic deal with BP to transform finance operations using AI and automation.  |
| ACN-014 ✗ | approve | approve   | 2026-12-02 | 2026-12-03 | https://finance.yahoo.com/technology/ai/articles/accenture-federal-services-partners-reflection-110629436.html | 2 | Accenture Federal Services partnered with Reflection to deploy open-weight AI models for US federal agencies.  |
| HCL-014 ✓ | reject | reject DUPLICATE HCL-011 |  |  |  | 2 | Duplicate: Q2 FY27 financial disclosure already recorded as HCL-011.  |
