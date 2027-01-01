# Agent test on past events (2027-01-01, dev set)

- Events: 10 · model calls: 51 · average steps: 5.1
- Gave a clear answer: 9 of 10 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 9 of 9
- Approvals with the exact announcement date: 3 of 5 (the pipeline alone: 2)
- Approvals with an official source: 2 of 5

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| CTS-013 ✗ | approve | approve   | 2026-11-18 | 2026-11-17 | https://finance.yahoo.com/technology/ai/articles/cognizant-joins-qualys-global-mroc-140000641.html | 5 | Cognizant expanded its AI cybersecurity alliance with Qualys to deliver AI-driven managed services.  |
| ACN-012 ✓ | approve | approve   | 2026-11-30 | 2026-11-30 | https://finance.yahoo.com/technology/ai/articles/volkswagen-group-accenture-form-ai-112900690.html | 6 | Accenture agreed to acquire a 70% majority stake in IAV GmbH from Volkswagen Group to create an AI-driven engineering services joint venture.  |
| TCS-021 ✗ | approve | approve   | 2026-05-12 | 2026-05-13 | https://finance.yahoo.com/news/tcs-partners-rezolve-ai-scale-093841349.html | 7 | TCS and Rezolve Ai formed a global partnership for agentic AI commerce.  |
| INF-017 ✓ | approve | approve   | 2026-01-07 | 2026-01-07 | https://finance.yahoo.com/news/infosys-cognition-announce-strategic-collaboration-103700723.html | 4 | Infosys announced a strategic partnership with Cognition to scale Devin across global enterprises.  |
| WIP-020 ✓ | approve | approve   | 2026-01-28 | 2026-01-28 | https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html | 6 | Wipro partnered with Factory.ai on January 28, 2026, to advance agent-native software development.  |
| WIP-016 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 8 | Quarterly results, total bookings or total deal value with no AI-specific figure.  |
| HCL-015 ask | reject | ask   |  |  | https://telecom.economictimes.indiatimes.com/news/enterprise-services/hcltech-netapp-partner-on-staas-to-drive-enterprise-ai-adoption/133209645 | 5 | Storage partnership with AI as a benefit; analyst should weigh whether AI is central or just positioning.  |
| CAP-012 ✓ | reject | reject DUPLICATE CAP-007 |  |  |  | 1 | This announcement is a duplicate of CAP-007, which is already published.  |
| TEM-012 ✓ | reject | reject UNVERIFIABLE  |  |  |  | 8 | The single source article is inaccessible and no matching announcement could be found.  |
| INF-014 ✓ | reject | reject RECOGNITION  |  |  |  | 1 | CMMI AI Maturity Level 5 is a certification and maturity level, which is out of scope.  |
