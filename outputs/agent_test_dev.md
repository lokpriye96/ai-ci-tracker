# Agent test on past events (2027-01-01, dev set)

- Events: 10 · model calls: 51 · average steps: 5.1
- Gave a clear answer: 8 of 10 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 8 of 8
- Approvals with the exact announcement date: 5 of 5 (the pipeline alone: 2)
- Approvals with an official source: 1 of 5

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| CTS-013 ✓ | approve | approve   | 2026-11-18 | 2026-11-18 | https://markets.businessinsider.com/news/stocks/why-did-qualys-stock-qlys-rally-12-today-1036781209 | 6 | Cognizant expanded its AI cybersecurity alliance with Qualys on November 18, 2026.  |
| ACN-012 ✓ | approve | approve   | 2026-11-30 | 2026-11-30 | https://finance.yahoo.com/technology/ai/articles/volkswagen-group-accenture-form-ai-112900690.html | 8 | Accenture is acquiring a majority stake in IAV GmbH to transform it into an AI-driven engineering services provider.  |
| TCS-021 ✓ | approve | approve   | 2026-05-12 | 2026-05-12 | https://finance.yahoo.com/news/tcs-partners-rezolve-ai-scale-093841349.html | 8 | TCS partnered with Rezolve Ai to help retailers deploy agentic AI commerce.  |
| INF-017 ✓ | approve | approve   | 2026-01-07 | 2026-01-07 | https://finance.yahoo.com/news/infosys-cognition-announce-strategic-collaboration-103700723.html | 4 | Verified partnership between Infosys and Cognition to scale Devin AI software engineer.  |
| WIP-020 ✓ | approve | approve   | 2026-01-28 | 2026-01-28 | https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html | 5 | Wipro partnered with Factory.ai on January 28, 2026 to operationalize agent-native development.  |
| WIP-016 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 2 | Quarterly financial disclosure of total contract value with no AI-specific figure.  |
| HCL-015 ask | reject | ask   |  |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| CAP-012 ✓ | reject | reject DUPLICATE CAP-007 |  |  |  | 1 | Duplicate of CAP-007, which already covers the same European Commission AI consortium announcement.  |
| TEM-012 ask | reject | ask   |  |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| INF-014 ✓ | reject | reject RECOGNITION  |  |  |  | 1 | CMMI AI Maturity Level 5 is a maturity level certification, which falls under recognition/certifications rather than a tracked event type.  |
