# Agent test on past events (2027-01-01, dev set)

- Events: 10 · model calls: 40 · average steps: 4.0
- Gave a clear answer: 9 of 10 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 8 of 9
- Approvals with the exact announcement date: 3 of 4 (the pipeline alone: 1)
- Approvals with an official source: 2 of 4

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| CTS-013 ✓ | approve | approve   | 2026-11-18 | 2026-11-18 | https://finance.yahoo.com/technology/ai/articles/cognizant-joins-qualys-global-mroc-140000641.html | 3 | Cognizant announced an expanded AI cybersecurity partnership with Qualys via PR Newswire on November 18, 2026.  |
| ACN-012 ✓ | approve | approve   | 2026-11-30 | 2026-11-30 | https://finance.yahoo.com/technology/ai/articles/volkswagen-group-accenture-form-ai-112900690.html | 3 | Accenture agreed to acquire a majority stake in IAV GmbH from Volkswagen Group to form an AI-driven engineering joint venture.  |
| TCS-021 ✗ | approve | approve   | 2026-05-12 | 2026-05-13 | https://finance.yahoo.com/news/tcs-partners-rezolve-ai-scale-093841349.html | 4 | TCS partnered with Rezolve Ai to scale agentic AI commerce globally.  |
| INF-017 ✓ | approve | approve   | 2026-01-07 | 2026-01-07 | https://finance.yahoo.com/news/infosys-cognition-announce-strategic-collaboration-103700723.html | 4 | Infosys announced a strategic partnership with Cognition to integrate Devin into its internal ecosystem and client engagements.  |
| WIP-020 ask | approve | ask   | 2026-01-28 |  | https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html | 8 | Wipro partnered with Factory.ai to operationalize agent-native development, announced on January 28, 2026. (the page does not show 2026-01-28 as its date (published: 2026-02-13)) |
| WIP-016 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 2 | Quarterly financial disclosure of total contract value with no AI-specific figure.  |
| HCL-015 ✗ | reject | approve   |  | 2026-08-13 | https://telecom.economictimes.indiatimes.com/news/enterprise-services/hcltech-netapp-partner-on-staas-to-drive-enterprise-ai-adoption/133209645 | 7 | HCLTech and NetApp extended their partnership to offer hybrid cloud storage-as-a-service for enterprise AI.  |
| CAP-012 ✓ | reject | reject DUPLICATE CAP-007 |  |  |  | 1 | Duplicate of CAP-007, which already covers the Capgemini European Commission AI consortium announcement.  |
| TEM-012 ✓ | reject | reject UNVERIFIABLE  |  |  |  | 7 | Only a single inaccessible source reports this team launch, leaving it unverifiable.  |
| INF-014 ✓ | reject | reject RECOGNITION  |  |  |  | 1 | CMMI AI Maturity Level 5 is a maturity level, which falls under out-of-scope recognition and certification events.  |
