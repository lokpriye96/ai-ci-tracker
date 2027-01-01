# Agent test on past events (1 Jan 2027, 43 events, answers hidden)

The events below are past ones, given to the agent exactly as the pipeline first extracted them. This is its first run on them and the result was not edited. "Analyst" is the decision on record. After this run the causes of the errors were fixed and the hard cases were run again: most were then solved, and one (CTS-016) was wrongly rejected in one of those runs.

- Events: 43 · model calls: 195 · average steps: 4.5
- Gave a clear answer: 32 of 43 (the rest go to the analyst as "ask")
- Clear answers that match the analyst: 32 of 32
- Approvals with the exact announcement date: 14 of 15 (the pipeline alone: 9)
- Approvals with an official source: 5 of 15

| Event | Analyst | Agent | True date | Agent date | Source | Steps | Agent's reason |
|---|---|---|---|---|---|---|---|
| CTS-010 ✓ | approve | approve   | 2026-11-10 | 2026-11-10 | https://finance.yahoo.com/technology/ai/articles/cognizant-dedicates-more-25-000-113000969.html | 2 | Cognizant formed a 25,000-person Claude Frontier Capability Group with Anthropic.  |
| TEM-005 ✓ | approve | approve   | 2026-08-27 | 2026-08-27 | https://markets.financialcontent.com/prnews/article/bizwire-2026-8-27-uniphore-and-tech-mahindra-partner-to-deliver-an-agentic-ai-factory-for-the-enterprise | 6 | Tech Mahindra and Uniphore partnered to establish an Agentic AI Factory for enterprise solutions.  |
| HCL-011 ✓ | approve | approve   | 2026-10-12 | 2026-10-12 | https://www.moneycontrol.com/news/business/information-technology/hcltech-reports-876-million-in-annualised-advanced-ai-revenue-up-72-yoy-14050421.html | 5 | HCLTech reported $219 million in advanced AI revenue for Q2FY27 on October 12, 2026.  |
| ACN-010 ✓ | approve | approve   | 2026-11-05 | 2026-11-05 | https://finance.yahoo.com/technology/ai/articles/mondelez-accenture-partner-incorporate-ai-214409414.html | 7 | Accenture and Mondelēz partnered to redesign the Order-to-Cash process using agentic AI.  |
| TCS-014 ✓ | approve | approve   | 2026-07-13 | 2026-07-13 | https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions | 7 | TCS expanded its AI partnership with ABB to manage global network operations using AI.  |
| TCS-015 ask | approve | ask   | 2026-07-12 |  | https://www.businesstoday.in/technology/news/story/tcs-plans-up-to-8900-ai-jobs-as-it-explores-ai-acquisitions-all-details-542504-2026-07-13 | 5 | Sources disagree on the exact announcement date between July 12 and July 13, 2026.  |
| HCL-016 ask | approve | ask   | 2026-11-17 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| CTS-012 ✓ | approve | approve   | 2026-11-18 | 2026-11-18 | https://finance.yahoo.com/healthcare/articles/introducing-cognizant-patient-hub-operations-140000429.html | 4 | Cognizant launched Patient Hub Operations using NVIDIA accelerated computing and AI agents to streamline patient support workflows.  |
| CTS-014 ✓ | approve | approve   | 2026-11-19 | 2026-11-19 | https://www.moneycontrol.com/artificial-intelligence/cognizant-opens-chennai-training-centre-targets-15-000-ai-certified-employees-article-14085042.html | 4 | Cognizant opened a dedicated AI training facility in Chennai to certify 15,000 employees.  |
| TEM-010 ✓ | approve | approve   | 2026-08-28 | 2026-08-28 | https://finance.yahoo.com/technology/ai/articles/rezolve-ai-tech-mahindra-forge-120000727.html | 7 | Tech Mahindra and Rezolve Ai formed a global strategic alliance to deploy agentic commerce solutions for enterprises.  |
| TEM-011 ✓ | approve | approve   | 2026-10-22 | 2026-10-22 | https://www.rediff.com/business/report/tech-mahindra-and-spacexsi-partner-for-ai-software-engineering/20261022.htm | 4 | Tech Mahindra announced a partnership with AI coding platform SpaceXSI for AI-assisted software engineering.  |
| TCS-016 ask | approve | ask   | 2026-11-04 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| CTS-015 ask | approve | ask   | 2026-06-18 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| TCS-018 ✓ | approve | approve   | 2026-06-09 | 2026-06-09 | https://www.livemint.com/companies/news/n-chandrasekaran-says-tcs-will-have-as-many-ai-agents-as-employees-in-3-years-11780993716936.html | 4 | TCS disclosed during its AGM that its AI annualised run rate reached nearly $2.5 billion.  |
| CTS-016 ask | approve | ask   | 2026-10-29 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| TEM-013 ✓ | approve | approve   | 2026-09-29 | 2026-09-29 | https://pulse2.com/infinite-uptime-and-tech-mahindra-partner-to-scale-physical-ai-in-manufacturing/ | 3 | Tech Mahindra partnered with Infinite Uptime to scale Physical AI in manufacturing operations.  |
| TCS-017 ask | approve | ask   | 2026-05-27 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| TCS-020 ask | approve | ask   | 2025-08-05 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| WIP-019 ask | approve | ask   | 2026-11-25 |  | https://www.moneycontrol.com/news/business/information-technology/wipro-wins-finance-transformation-deal-from-bp-to-absorb-around-3-000-employees-14088899.html | 8 | Analyst should weigh whether AI is central enough to this outsourcing and finance transformation deal.  |
| ACN-013 ✓ | approve | approve   | 2026-12-02 | 2026-12-02 | https://markets.ft.com/data/announce/detail?dockey=600-202612020603BIZWIRE_USPRX____20261201_BW040008-1 | 3 | Accenture and Jio Platforms formed a $480 million joint venture to deliver autonomous enterprise AI solutions.  |
| ACN-014 ask | approve | ask   | 2026-12-02 |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| CTS-018 ✗ | approve | approve   | 2026-12-07 | 2026-12-06 | https://finance.yahoo.com/technology/ai/articles/tyro-selects-cognizant-unify-data-210000921.html | 2 | Cognizant secured a three-year deal with Tyro to unify its data platform and deploy agentic AI solutions.  |
| CAP-015 ✓ | approve | approve   | 2025-07-03 | 2025-07-03 | https://finance.yahoo.com/news/capgemini-unveils-strategic-ai-framework-063000916.html | 3 | Capgemini officially launched its Resonance AI Framework to scale enterprise AI adoption.  |
| TEM-014 ✓ | approve | approve   | 2026-12-07 | 2026-12-07 | https://www.rediff.com/business/report/tech-mahindra-launches-forward-deployed-ai-engineering-unit/20261207.htm | 8 | Tech Mahindra launched a Forward Deployed Engineering unit with 2,000+ AI engineers.  |
| INF-010 ✓ | reject | reject INTERNAL  |  |  |  | 1 | General fresher hiring plans are internal workforce management rather than a specific market-facing AI initiative.  |
| TEM-009 ✓ | reject | reject DUPLICATE TEM-005 |  |  |  | 2 | This partnership was already published as TEM-005.  |
| TCS-012 ✓ | reject | reject WRONG_COMPANY  |  |  |  | 1 | The event is attributed to TCS, but the content and headline explicitly report on HCLTech's financial results.  |
| TCS-013 ✓ | reject | reject WRONG_COMPANY  |  |  |  | 1 | The announcement describes a partnership involving HCLTech, not TCS.  |
| WIP-014 ✓ | reject | reject DUPLICATE WIP-003 |  |  |  | 1 | This announcement is a duplicate of WIP-003, which was already published.  |
| WIP-015 ✓ | reject | reject UNVERIFIABLE  |  |  |  | 4 | The deal involves an unnamed client and relies on a single trade article without an official announcement.  |
| HCL-014 ask | reject | ask   |  |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| ACN-011 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 1 | Quarterly or annual financial results with no AI-specific revenue disclosure.  |
| INF-012 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 1 | Quarterly results reporting total large deal wins without a specific individual deal announcement.  |
| INF-013 ask | reject | ask   |  |  |  | 8 | The agent used all its steps without a provable answer. (no accepted answer) |
| WIP-017 ✓ | reject | reject RECOGNITION  |  |  |  | 1 | This is an award or recognition, not a tracked event type like a partnership or acquisition.  |
| HCL-017 ✓ | reject | reject DUPLICATE HCL-011 |  |  |  | 1 | Duplicate: Q2 FY27 Advanced AI revenue ($219M, $876M annualised) already recorded as HCL-011.  |
| HCL-018 ✓ | reject | reject DUPLICATE HCL-005 |  |  |  | 4 | Duplicate of HCL-005; this results article refers back to the July 2026 Mercedes-Benz deal.  |
| HCL-019 ✓ | reject | reject UNVERIFIABLE  |  |  |  | 3 | Unnamed client in a quarterly results article with no standalone announcement found.  |
| TCS-019 ✓ | reject | reject BUNDLE  |  |  |  | 3 | The article is an AGM speech summarizing broad AI strategy and existing partnerships rather than announcing a new standalone partnership.  |
| INF-015 ✓ | reject | reject INTERNAL  |  |  |  | 4 | Internal IT project described in an annual report, with no offer to the market.  |
| INF-020 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 3 | Quarterly results with no AI-specific disclosure.  |
| WIP-021 ✓ | reject | reject RESULTS_NO_AI  |  |  |  | 2 | Quarterly financial results with no AI-specific revenue disclosure.  |
| TEM-018 ✓ | reject | reject UNVERIFIABLE  |  |  |  | 8 | Single broker report mentioning a new AI engineering unit without a matching official press release.  |
