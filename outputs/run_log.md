# Pipeline run log

Every automated or manual run is recorded here.

> **11 Nov 2026 – setup note:** four test runs in GitHub Actions failed at the LLM step because they targeted GitHub Models, which GitHub retired on 30 Jul 2026. News collection worked (42–48 event-like articles per run). The pipeline was switched to the Gemini API, with the key held as an encrypted GitHub secret.

## Run 2026-11-11 14:46 UTC
- Trigger: GitHub Actions · run 43038980496
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 27 → verified 15, needs review 2, rejected 9, duplicates skipped 1
  - Collected: Accenture: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: TCS: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Infosys: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Cognizant: 7 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Capgemini: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 9 event-like via Bing News, 4 kept, 4 with article text
  - [Verified] ACN-008 Accenture:  (https://finance.yahoo.com/technology/ai/articles/accenture-accused-publishing-research-full-122237861.html)
  - [Verified] TCS-009 TCS:  (https://www.moneycontrol.com/news/business/information-technology/tcs-salesforce-consulting-bets-gives-it-an-edge-over-rivals-in-agentic-ai-say-analysts-13721696.html)
  - [Verified] TCS-010 TCS:  (https://www.moneycontrol.com/news/business/information-technology/tcs-salesforce-consulting-bets-gives-it-an-edge-over-rivals-in-agentic-ai-say-analysts-13721696.html)
  - [Verified] INF-010 Infosys:  (https://www.prnewswire.com/in/news-releases/infosys-unveils-ai-first-value-framework-uniquely-positioned-to-capture-new-ai-services-opportunity-of-over-300-billion-302689496.html)
  - [Verified] WIP-009 Wipro:  (https://finance.yahoo.com/technology/ai/articles/labelbox-partners-wipro-scale-adoption-170000136.html)
  - [Verified] WIP-010 Wipro:  (https://finance.yahoo.com/technology/ai/articles/labelbox-partners-wipro-scale-adoption-170000136.html)
  - [Verified] WIP-011 Wipro:  (https://www.adgully.com/post/22390/wipro-acquires-20-stake-in-agentic-ai-start-up-flarreai)
  - [Verified] WIP-012 Wipro:  (https://www.adgully.com/post/22390/wipro-acquires-20-stake-in-agentic-ai-start-up-flarreai)
  - [Verified] HCL-010 HCLTech:  (https://cio.economictimes.indiatimes.com/news/artificial-intelligence/hcltech-launches-ai-agents-to-automate-enterprise-mainframe-operations/135452621)
  - [Verified] CAP-007 Capgemini:  (https://www.engineering.com/capgemini-to-lead-eu-consortium-assessing-advanced-ai-risks/)
  - [Verified] CAP-008 Capgemini:  (https://www.ad-hoc-news.de/boerse/news/corporate-news/capgemini-stock-gains-telia-sweden-ai-transformation-mandate/70485106)
  - [Verified] CAP-009 Capgemini:  (https://finance.yahoo.com/technology/ai/articles/capgemini-selected-lead-european-commission-073000347.html)
  - [Verified] TEM-006 Tech Mahindra:  (https://www.zawya.com/en/press-release/companies-news/tech-mahindra-expands-agentic-ai-readiness-with-google-cloud-gemini-enterprise-1517787)
  - [Verified] TEM-007 Tech Mahindra:  (https://www.zawya.com/en/press-release/companies-news/tech-mahindra-expands-agentic-ai-readiness-with-google-cloud-gemini-enterprise-1517787)
  - [Verified] TEM-008 Tech Mahindra:  (https://finance.yahoo.com/technology/ai/articles/tech-mahindra-launches-aws-agentic-130000684.html)
  - [Needs review] CTS-010 Cognizant:  (https://www.msn.com/en-us/technology/artificial-intelligence/cognizant-establishes-25-000-person-claude-ai-group-and-introduces-enterprise-managed-services/ar-AA2h9wtf)
  - [Needs review] TEM-005 Tech Mahindra:  (https://www.msn.com/en-us/money/general/uniphore-and-tech-mahindra-launch-agentic-ai-factory-partnership/ar-AA2b7Mgk)
  - [Rejected] :  - company not in tracked list
  - [Rejected] :  - company not in tracked list
  - [Rejected] :  - company not in tracked list
  - [Rejected] :  - company not in tracked list
  - [Rejected] :  - company not in tracked list; event before tracking window
  - [Rejected] :  - company not in tracked list
  - [Rejected] HCLTech:  - event before tracking window; article text unavailable (headline only)
  - [Rejected] :  - company not in tracked list
  - [Rejected] Capgemini:  - event before tracking window

> **12 Nov 2026 – analyst review of run 43038980496:** removed 2 duplicates (INF-010, CAP-009), moved WIP-012 (general results, no AI angle) to review, re-typed WIP-011 as an Investment, and wrote missing headlines. Pipeline fixed so blank headlines and these duplicates are caught automatically.

## Run 2026-11-16 11:31 UTC
- Trigger: GitHub Actions · run 43857574263
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 19 → verified 7, needs review 3, rejected 5, duplicates skipped 4
  - Collected: Accenture: 10 event-like via Bing News, 4 kept, 1 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Infosys: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Cognizant: 12 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 7 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 8 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] TCS-011 TCS: TCS hosts large-scale AI hackathon for non-engineering students (https://www.businesstoday.in/technology/story/building-ai-ready-workforce-tcs-hosts-ai-hackathon-for-10000-non-engineering-students-515941-2026-02-12)
  - [Verified] WIP-012 Wipro: Capco recognized by OpenAI for AI innovation (https://finance.yahoo.com/technology/ai/articles/wipro-builds-ai-momentum-capco-002816032.html)
  - [Verified] WIP-013 Wipro: Wipro completes data center migration for METRO (https://finance.yahoo.com/technology/ai/articles/wipro-builds-ai-momentum-capco-002816032.html)
  - [Verified] HCL-012 HCLTech: HCLTech Secures $1.14 Billion Mega AI Deal From Mercedes-Benz (https://www.moneycontrol.com/news/business/information-technology/hcltech-reports-876-million-in-annualised-advanced-ai-revenue-up-72-yoy-14050421.html)
  - [Verified] CAP-009 Capgemini: Capgemini and AWS build TELme conversational AI platform (https://www.crn.com/news/ai/2026/capgemini-vp-on-3-huge-aws-opportunities-and-ai-customer-wins)
  - [Verified] CAP-010 Capgemini: Capgemini acquires WNS for agentic AI operations (https://www.crn.com/news/ai/2026/capgemini-vp-on-3-huge-aws-opportunities-and-ai-customer-wins)
  - [Verified] CAP-011 Capgemini: Capgemini promotes AI Yield metric for value measurement (https://www.ad-hoc-news.de/boerse/news/corporate-news/capgemini-stock-gains-as-ai-costs-drive-multi-model-shift/70500055)
  - [Needs review] INF-010 Infosys: Infosys to hire 20,000 freshers (https://www.msn.com/en-in/money/topstories/infosys-is-hiring-20000-freshers-in-the-ai-era-but-will-their-jobs-look-the-same/ar-AA2ei5wR)
  - [Needs review] HCL-011 HCLTech: HCLTech reports $219 million in advanced AI revenue (https://www.businessworld.in/article/hcltech-flags-early-ai-led-deflation-as-advanced-ai-revenue-hits-219-mn-628175)
  - [Needs review] TEM-009 Tech Mahindra: Tech Mahindra and Uniphore launch Agentic AI Factory partnership (https://www.msn.com/en-us/money/general/uniphore-and-tech-mahindra-launch-agentic-ai-factory-partnership/ar-AA2b7Mgk)
  - [Rejected] : Accenture secures 850-role IT and AI outsourcing mandate from Qantas - company not in tracked list
  - [Rejected] Infosys: Infosys Launches Topaz for SAP S/4HANA Cloud - event before tracking window
  - [Rejected] : Wipro launches Google Gemini Experience Zone for AI adoption - company not in tracked list; event before tracking window
  - [Rejected] : HCLTech partners with OpenAI for enterprise AI transformation - company not in tracked list
  - [Rejected] : Cognizant acquires Wizeline for digital engineering expansion - company not in tracked list

> **22 Nov 2026 – analyst review:** all 79 events reviewed; those with deal values, dates in question or weak sources re-checked against their sources (the rest were validated at the seed review). Added 7 in total. Removed 5 (CAP-010 and HCL-012 repeated old deals; WIP-012 was an award, not a partnership; CAP-009 was a 2024-25 case study; ACN-008 was a report about AI-fabricated citations, not a partnership). Merged 2 split announcements (TEM-007 into TEM-006, WIP-010 into WIP-009). Corrected dates and sources, mostly to the original announcement. Added ACN-009 (Qantas) and CTS-011 (Wizeline), which the 16 Nov run had wrongly rejected because the LLM left the company blank, and cleared the review queue. Pipeline changed: from now on every new event waits in `data/review_queue.csv` until an analyst approves it. Details in `data/retired_ids.csv`.

## Run 2026-11-23 12:30 UTC
- Trigger: GitHub Actions · run 45173968286
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 21 → verified 16, needs review 1, rejected 1, duplicates skipped 3
  - Collected: Accenture: 12 event-like via Bing News, 4 kept, 3 with article text
  - Collected: TCS: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Infosys: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Cognizant: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Capgemini: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 7 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] ACN-010 Accenture: Accenture and Mondelēz partner for agentic AI Order-to-Cash (https://finance.yahoo.com/technology/ai/articles/accenture-acn-expands-ai-major-181048770.html)
  - [Verified] TCS-012 TCS: HCLTech Reports $219 Million in Q2 Advanced AI Revenue (https://www.businesstoday.in/markets/stocks/story/tcs-vs-hcl-tech-how-2-it-giants-stack-up-in-the-ai-race-after-q2-results-561285-2026-10-13)
  - [Verified] TCS-013 TCS: HCLTech and Anthropic Form Global Premier Partnership (https://www.businesstoday.in/markets/stocks/story/tcs-vs-hcl-tech-how-2-it-giants-stack-up-in-the-ai-race-after-q2-results-561285-2026-10-13)
  - [Verified] TCS-014 TCS: TCS expands AI partnership with ABB (https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions)
  - [Verified] TCS-015 TCS: TCS plans to deploy 8,900 forward-deployed engineers (https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions)
  - [Verified] WIP-014 Wipro: Wipro launches AI-Native Business and Platforms Unit (https://tech.yahoo.com/ai/articles/internet-agents-next-shift-wipro-130000362.html)
  - [Verified] WIP-015 Wipro: Wipro selected for life sciences supply chain AI platform (https://supplychaindigital.com/news/how-wipro-deploys-wega-ai-agents-for-supply-chain-intelligen)
  - [Verified] WIP-016 Wipro: Wipro closes US$2.6bn in total contract value (https://supplychaindigital.com/news/how-wipro-deploys-wega-ai-agents-for-supply-chain-intelligen)
  - [Verified] HCL-015 HCLTech: HCLTech and NetApp partner for STaaS (https://telecom.economictimes.indiatimes.com/news/enterprise-services/hcltech-netapp-partner-on-staas-to-drive-enterprise-ai-adoption/133209645)
  - [Verified] HCL-016 HCLTech: HCLTech partners with Cohere for sovereign AI solutions (https://cio.economictimes.indiatimes.com/news/business-analytics/hcltech-cohere-partner-to-build-sovereign-ai-solutions-for-enterprises-and-governments/135946935)
  - [Verified] CTS-012 Cognizant: Cognizant launches Patient Hub Operations built with NVIDIA (https://finance.yahoo.com/technology/ai/articles/cognizant-technology-solutions-ctsh-puts-190639419.html)
  - [Verified] CTS-013 Cognizant: Cognizant expands AI cybersecurity partnership with Qualys (https://finance.yahoo.com/technology/ai/articles/cognizant-technology-solutions-ctsh-puts-190639419.html)
  - [Verified] CTS-014 Cognizant: Cognizant opens AI training centre in Chennai (https://www.moneycontrol.com/artificial-intelligence/cognizant-opens-chennai-training-centre-targets-15-000-ai-certified-employees-article-14085042.html)
  - [Verified] CAP-012 Capgemini: Capgemini to lead European Commission AI safety consortium (https://finance.yahoo.com/technology/ai/articles/capgemini-selected-lead-european-commission-073000347.html)
  - [Verified] TEM-010 Tech Mahindra: Tech Mahindra and Rezolve Ai form global agentic commerce alliance (https://finance.yahoo.com/technology/ai/articles/rezolve-ai-tech-mahindra-forge-120000727.html)
  - [Verified] TEM-011 Tech Mahindra: Tech Mahindra Partners With SpaceXSI For AI-Assisted Software Engineering (https://www.rediff.com/business/report/tech-mahindra-and-spacexsi-partner-for-ai-software-engineering/20261022.htm)
  - [Needs review] HCL-014 HCLTech: HCLTech Reports $219 Million in Advanced AI Revenue (https://www.businessworld.in/article/hcltech-flags-early-ai-led-deflation-as-advanced-ai-revenue-hits-219-mn-628175)
  - [Rejected] Infosys: Infosys Launches Topaz for SAP S/4HANA Cloud - event before tracking window

## Analyst review 2026-11-23
- approved 0, rejected 1, could not apply 0, still waiting 16
  - [Rejected] TCS-012 TCS: HCLTech Reports $219 Million in Q2 Advanced AI Revenue - HCLTech news filed under TCS; duplicate of HCL-011

## Analyst review 2026-11-23
- approved 1, rejected 0, could not apply 0, still waiting 15
  - [Approved] CTS-014 Cognizant: Cognizant opens AI training centre in Chennai

## Run 2026-11-24 17:28 UTC
- Trigger: GitHub Actions · run 45445469340
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 28 · LLM errors: 1
- Candidate events: 18 → verified 9, needs review 1, rejected 1, duplicates skipped 7
  - Collected: Accenture: 10 event-like via Bing News, 4 kept, 1 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Infosys: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 1 event-like via GDELT, 1 kept, 1 with article text
  - Collected: Capgemini: 9 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 5 event-like via Bing News, 3 kept, 1 with article text
  - LLM error sample: Gemini (gemini-3.5-flash-lite) HTTP 503: {
  "error": {
    "code": 503,
    "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.",
    "status": "UNAVAILABLE"
  }
}

  - [Verified] ACN-011 Accenture: Accenture reports nearly $74.2 billion in revenue (https://www.fool.com/coverage/better-buy/2026/11/24/accenture-vs-palo-alto-networks-which-tech-stock-is-a-better-buy-for-2027/)
  - [Verified] TCS-016 TCS: TCS publishes global Enterprise AI Study on workplace productivity (https://www.manilatimes.net/2026/11/22/business/sunday-business-it/tcs-ai-use-grows-human-control-stays/2475426)
  - [Verified] INF-012 Infosys: Infosys reports $5.2 billion in large deal wins (https://www.financialexpress.com/business/industry-infosys-q2-results-from-29-jump-in-ai-revenue-to-lower-fy27-guidance-5-key-takeaways-4368075/)
  - [Verified] INF-013 Infosys: Infosys and Crocs sign 10-year IT agreement (https://www.financialexpress.com/business/industry-infosys-q2-results-from-29-jump-in-ai-revenue-to-lower-fy27-guidance-5-key-takeaways-4368075/)
  - [Verified] WIP-017 Wipro: Capco recognized by OpenAI for AI innovation (https://finance.yahoo.com/technology/ai/articles/wipro-builds-ai-momentum-capco-002816032.html)
  - [Verified] HCL-017 HCLTech: HCLTech Reports Q2 FY27 Results with 78% AI Revenue Growth (https://www.dqindia.com/news/hcltechs-ai-revenue-jumps-78-but-ai-led-deflation-is-just-starting-12670107)
  - [Verified] HCL-018 HCLTech: HCLTech Secures USD 1.14 Billion Contract with Mercedes-Benz (https://www.dqindia.com/news/hcltechs-ai-revenue-jumps-78-but-ai-led-deflation-is-just-starting-12670107)
  - [Verified] HCL-019 HCLTech: HCLTech Secures Multiple AI Projects Across Industries (https://www.financialexpress.com/business/industry-hcltech-q2-results-narrows-fy27-guidance-floor-ai-revenue-soars-785-key-takeaways-4359447/)
  - [Verified] CTS-015 Cognizant: Cognizant and Pearson Release June 2026 AI Study (https://www.businesstoday.in/technology/news/story/freshers-are-not-disappearing-their-jobs-are-changing-cognizant-india-chief-on-ai-hiring-567581-2026-11-16)
  - [Needs review] TEM-012 Tech Mahindra: Tech Mahindra launches business development team for Indus LLM (https://www.newsbytesapp.com/news/science/tech-mahindra-launches-business-development-team-to-monetise-indus-llm/tldr)
  - [Rejected] Accenture: CyberArk partners with Accenture for AI agent security - event before tracking window; article text unavailable (headline only)

## Run 2026-11-28 18:59 UTC
- Trigger: GitHub Actions · run 46178281481
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 26 · LLM errors: 0
- Candidate events: 12 → verified 7, needs review 1, rejected 0, duplicates skipped 4
  - Collected: Accenture: 12 event-like via Bing News, 4 kept, 2 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 1 event-like via GDELT, 1 kept, 1 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 2 event-like via GDELT, 1 kept, 1 with article text
  - Collected: Capgemini: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Tech Mahindra: 6 event-like via Bing News, 4 kept, 2 with article text
  - [Verified] TCS-018 TCS: TCS reports nearly $2.5 billion AI annualised run rate (https://www.livemint.com/companies/news/n-chandrasekaran-says-tcs-will-have-as-many-ai-agents-as-employees-in-3-years-11780993716936.html)
  - [Verified] TCS-019 TCS: TCS partners with AMD, AWS, Google and OpenAI (https://www.livemint.com/companies/news/n-chandrasekaran-says-tcs-will-have-as-many-ai-agents-as-employees-in-3-years-11780993716936.html)
  - [Verified] INF-014 Infosys: Infosys achieves world's first CMMI AI Maturity Level 5 (https://finance.yahoo.com/technology/ai/articles/infosys-becomes-worlds-first-organization-095800609.html)
  - [Verified] INF-015 Infosys: Infosys builds internal IT digital twin for AI agents (https://www.expresscomputer.in/news/infosys-wants-ai-agents-to-understand-its-200-enterprise-applications-its-answer-is-a-digital-twin/141748/)
  - [Verified] CTS-016 Cognizant: Cognizant reports Q3 2026 revenue and AI service growth (https://www.fool.com/earnings/takeaways/2026/11/25/cognizant-3-key-takeaways-for-long-term-investors/?source=iedfolrf0000001)
  - [Verified] CAP-013 Capgemini: Capgemini treats agentic AI as a full enterprise redesign (https://finance.yahoo.com/markets/stocks/articles/capgemini-enxtpa-cap-undervalued-cash-081608239.html)
  - [Verified] TEM-013 Tech Mahindra: Tech Mahindra Partners With Infinite Uptime for Physical AI (https://pulse2.com/infinite-uptime-and-tech-mahindra-partner-to-scale-physical-ai-in-manufacturing/)
  - [Needs review] TCS-017 TCS: TCS partners with SKF for AI-led transformation (https://www.financialexpress.com/business/industry-tcs-partners-with-skf-to-drive-ai-led-transformation-across-global-operations-4252523/)

## Run 2026-11-30 13:51 UTC
- Trigger: GitHub Actions · run 46431662579
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 31 · LLM errors: 0
- Candidate events: 16 → verified 6, needs review 1, rejected 1, duplicates skipped 8
  - Collected: Accenture: 9 event-like via Bing News, 4 kept, 4 with article text
  - Collected: TCS: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Infosys: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 12 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Capgemini: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Tech Mahindra: 6 event-like via Bing News, 3 kept, 1 with article text
  - [Verified] ACN-012 Accenture: Accenture to acquire a majority stake in IAV GmbH (https://finance.yahoo.com/technology/ai/articles/volkswagen-group-accenture-form-ai-112900690.html)
  - [Verified] TCS-020 TCS: TCS wins five-year outcome-based contract with Weatherford (https://diginomica.com/tcs-wins-ai-driven-outcome-based-deal-transform-weatherford-oil-operations-heres-why-it-matters)
  - [Verified] TCS-021 TCS: TCS partners with Rezolve Ai for agentic AI commerce (https://finance.yahoo.com/news/tcs-partners-rezolve-ai-scale-093841349.html)
  - [Verified] WIP-018 Wipro: Wipro partners with bp to handle global finance operations (https://www.roi-nj.com/2026/11/30/tech/bp-inks-partnership-with-wipro-to-handle-finance-operations/)
  - [Verified] WIP-019 Wipro: Wipro wins major BP finance transformation deal (https://www.freepressjournal.in/tech/wipro-wins-bp-finance-transformation-deal-to-take-over-around-3000-employees)
  - [Verified] CTS-017 Cognizant: Cognizant integrates ServiceNow AI Agents with Neuro AI Accelerator (https://finance.yahoo.com/technology/ai/articles/cognizant-expands-cross-platform-agentic-123000373.html)
  - [Needs review] CAP-014 Capgemini: Capgemini launches strategic AI framework for enterprises (https://www.nasdaq.com/press-release/capgemini-unveils-strategic-ai-framework-turn-enterprise-ambition-measurable-business)
  - [Rejected] Capgemini: Capgemini partners with Mistral AI and Microsoft for GenAI - event before tracking window

## Analyst review 2026-12-03
- approved 12, rejected 18, could not apply 0, still waiting 10
  - [Approved] ACN-010 Accenture: Accenture and Mondelēz apply agentic AI to Order-to-Cash
  - [Approved] TCS-014 TCS: TCS wins multi-year ABB deal to run global network operations with AI
  - [Approved] TCS-015 TCS: TCS plans up to 8,900 forward-deployed AI engineers and eyes AI acquisitions
  - [Approved] HCL-016 HCLTech: HCLTech and Cohere partner to deliver sovereign AI
  - [Approved] CTS-012 Cognizant: Cognizant launches NVIDIA-built Patient Hub Operations for patient access
  - [Approved] CTS-013 Cognizant: Cognizant joins Qualys Global mROC Alliance for AI-enabled cyber risk operations
  - [Approved] TEM-010 Tech Mahindra: Tech Mahindra and Rezolve Ai form global agentic commerce alliance
  - [Approved] TEM-011 Tech Mahindra: Tech Mahindra partners with SpaceXSI on AI-assisted software engineering
  - [Approved] TCS-016 TCS: TCS Enterprise AI Study: 84% cite productivity, only 10% let AI act without human approval
  - [Approved] CTS-015 Cognizant: Cognizant and Pearson study: AI already does over a third of entry-level tasks
  - [Approved] TCS-018 TCS: TCS AI revenue reaches ~$2.4-2.5B annualised in Q4 FY26
  - [Approved] CTS-016 Cognizant: Cognizant Q3 2026: revenue +4.8% cc; over 50% of code AI-assisted
  - [Rejected] TCS-013 TCS: HCLTech and Anthropic Form Global Premier Partnership - Mislabelled and duplicate: this is the HCLTech-Anthropic partnership, already HCL-013
  - [Rejected] WIP-014 Wipro: Wipro launches AI-Native Business and Platforms Unit - Duplicate: the AI-Native Business & Platforms Unit was announced in Apr 2026 (WIP-003)
  - [Rejected] WIP-015 Wipro: Wipro selected for life sciences supply chain AI platform - Not verifiable: unnamed client in a feature article; no Wipro or client announcement found
  - [Rejected] WIP-016 Wipro: Wipro closes US$2.6bn in total contract value - Out of scope: total contract value for the quarter, not an AI-specific move
  - [Rejected] HCL-015 HCLTech: HCLTech and NetApp partner for STaaS - Out of scope: storage-as-a-service partnership; AI mentioned only as positioning
  - [Rejected] CAP-012 Capgemini: Capgemini to lead European Commission AI safety consortium - Duplicate: EU AI Office consortium already recorded as CAP-007
  - [Rejected] HCL-014 HCLTech: HCLTech Reports $219 Million in Advanced AI Revenue - Duplicate: Q2 FY27 Advanced AI revenue ($219M, $876M annualised) already recorded as HCL-011
  - [Rejected] ACN-011 Accenture: Accenture reports nearly $74.2 billion in revenue - Duplicate: FY26 revenue of $74.2B already recorded in ACN-005
  - [Rejected] INF-012 Infosys: Infosys reports $5.2 billion in large deal wins - Out of scope: total large-deal value for the quarter, not an AI-specific move
  - [Rejected] INF-013 Infosys: Infosys and Crocs sign 10-year IT agreement - Out of scope: Crocs IT transformation deal with no AI angle stated in the source
  - [Rejected] WIP-017 Wipro: Capco recognized by OpenAI for AI innovation - Out of scope: an award to Capco, not a tracked event type (same item rejected earlier as WIP-012)
  - [Rejected] HCL-017 HCLTech: HCLTech Reports Q2 FY27 Results with 78% AI Revenue Growth - Duplicate: Q2 FY27 AI revenue growth already recorded as HCL-011
  - [Rejected] HCL-018 HCLTech: HCLTech Secures USD 1.14 Billion Contract with Mercedes-Benz - Duplicate: the $1.14B deal is already HCL-005 (client reported as Mercedes-Benz)
  - [Rejected] HCL-019 HCLTech: HCLTech Secures Multiple AI Projects Across Industries - Out of scope: a bundle of unnamed-client wins from results commentary, not a single event
  - [Rejected] TEM-012 Tech Mahindra: Tech Mahindra launches business development team for Indus LLM - Not verifiable: single summary article; no Tech Mahindra announcement found
  - [Rejected] TCS-019 TCS: TCS partners with AMD, AWS, Google and OpenAI - Duplicate: restates partnerships already recorded (TCS-001, TCS-002, TCS-004)
  - [Rejected] INF-014 Infosys: Infosys achieves world's first CMMI AI Maturity Level 5 - Out of scope: a certification/recognition (CMMI AI Maturity Level 5), not a tracked event type
  - [Rejected] INF-015 Infosys: Infosys builds internal IT digital twin for AI agents - Out of scope: internal IT initiative from a feature article, not a market-facing move

## Run 2026-12-07 13:41 UTC
- Trigger: GitHub Actions · run 47831746112
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 34 → verified 18, needs review 0, rejected 0, duplicates skipped 16
  - Collected: Accenture: 6 event-like via Bing News, 4 kept, 4 with article text
  - Collected: TCS: 8 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Infosys: 8 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: HCLTech: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 12 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Tech Mahindra: 11 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] ACN-013 Accenture: Accenture and Jio Platforms Launch $480M AI Joint Venture (https://finance.yahoo.com/technology/ai/articles/does-accenture-acn-mean-480-171413319.html)
  - [Verified] ACN-014 Accenture: Accenture Federal Services partners with Reflection for open-weight AI (https://finance.yahoo.com/technology/ai/articles/accenture-federal-services-partners-reflection-110629436.html)
  - [Verified] TCS-022 TCS: TCS expands partnership to manage ABB global network operations (https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions)
  - [Verified] TCS-023 TCS: TCS plans to build team of forward-deployed AI engineers (https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions)
  - [Verified] TCS-024 TCS: TCS Announces Annualised AI Revenue Reaching $3.1 Billion (https://www.businesstoday.in/markets/stocks/story/tcs-vs-hcl-tech-how-2-it-giants-stack-up-in-the-ai-race-after-q2-results-561285-2026-10-13)
  - [Verified] TCS-025 TCS: HCLTech and Anthropic Form Global Premier Partnership for Agentic AI (https://www.businesstoday.in/markets/stocks/story/tcs-vs-hcl-tech-how-2-it-giants-stack-up-in-the-ai-race-after-q2-results-561285-2026-10-13)
  - [Verified] TCS-026 TCS: TCS reports annualised AI revenue of $3.1 billion (https://finance.yahoo.com/technology/ai/articles/tcs-shares-rise-ai-revenue-052911897.html)
  - [Verified] INF-016 Infosys: Infosys achieves world's first CMMI AI Maturity Level 5 (https://finance.yahoo.com/technology/ai/articles/infosys-becomes-worlds-first-organization-095800609.html)
  - [Verified] INF-017 Infosys: Infosys expands AI partnerships with Cognition (https://www.crn.com/news/channel-news/2026/infosys-ceo-ai-driving-business-growth)
  - [Verified] INF-018 Infosys: Infosys launches Topaz Fabric agent services suite (https://www.crn.com/news/channel-news/2026/infosys-ceo-ai-driving-business-growth)
  - [Verified] INF-019 Infosys: Infosys signs $1.6B deal with U.K. NHS (https://www.crn.com/news/channel-news/2026/infosys-ceo-ai-driving-business-growth)
  - [Verified] INF-020 Infosys: Infosys reports Q3 fiscal 2025 financial results (https://www.crn.com/news/channel-news/2026/infosys-ceo-ai-driving-business-growth)
  - [Verified] WIP-020 Wipro: Wipro partners with Factory.ai for agent-native development (https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html)
  - [Verified] WIP-021 Wipro: Wipro reports mixed financial results for December 2025 quarter (https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html)
  - [Verified] HCL-020 HCLTech: HCLTech explores USD 500 million AI and deeptech fund (https://www.analyticsinsight.net/news/hcltech-eyes-usd-500-million-fund-to-expand-ai-deeptech-investments)
  - [Verified] CTS-018 Cognizant: Cognizant secured a three-year engagement with Tyro (https://www.bastillepost.com/global/article/6430243-tyro-selects-cognizant-to-unify-data-platform-and-deploy-agentic-ai-to-transform-the-merchant-experience)
  - [Verified] CAP-015 Capgemini: Capgemini launches Resonance AI Framework (https://finance.yahoo.com/news/capgemini-unveils-strategic-ai-framework-063000916.html)
  - [Verified] TEM-014 Tech Mahindra: Tech Mahindra Launches Forward-Deployed Engineering AI Unit (https://money.rediff.com/news/market/tech-mahindra-launches-fde-unit-with-2-000-ai-engineers/59525220261207)

## Analyst review 2026-12-13
- approved 13, rejected 0, could not apply 0, still waiting 15
  - [Approved] TEM-013 Tech Mahindra: Tech Mahindra partners with Infinite Uptime on Physical AI for manufacturing
  - [Approved] TCS-017 TCS: SKF awards TCS a global AI-led transformation contract
  - [Approved] ACN-012 Accenture: Accenture to take a 70% stake in VW engineering firm IAV
  - [Approved] TCS-020 TCS: TCS wins five-year, outcome-based AI renewal with Weatherford
  - [Approved] TCS-021 TCS: TCS partners with Rezolve Ai to enter agentic commerce
  - [Approved] WIP-019 Wipro: bp moves its core finance operations and ~3,000 staff to Wipro
  - [Approved] ACN-013 Accenture: Accenture and Jio Platforms form a $480M autonomous-AI venture
  - [Approved] ACN-014 Accenture: Accenture Federal Services partners with Reflection on open-weight AI
  - [Approved] INF-017 Infosys: Infosys and Cognition partner to scale the Devin AI software engineer
  - [Approved] WIP-020 Wipro: Wipro partners with Factory on agent-native software development
  - [Approved] CTS-018 Cognizant: Tyro picks Cognizant for a three-year data and agentic AI programme
  - [Approved] CAP-015 Capgemini: Capgemini launches its Resonance AI Framework
  - [Approved] TEM-014 Tech Mahindra: Tech Mahindra launches a Forward Deployed Engineering unit of 2,000+ AI engineers

## Run 2026-12-14 05:18 UTC
- Trigger: GitHub Actions · run 49217513655
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 22 → verified 13, needs review 0, rejected 3, duplicates skipped 6
  - Collected: Accenture: 12 event-like via Bing News, 4 kept, 2 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 8 event-like via Bing News, 4 kept, 2 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 8 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Tech Mahindra: 11 event-like via Bing News, 4 kept, 4 with article text
  - [Verified] ACN-015 Accenture: Intel outsources marketing operations to Accenture (https://www.techspot.com/news/108402-intel-outsource-marketing-accenture-ai-cutting-house-staff.html)
  - [Verified] TCS-027 TCS: TCS wins multi-year AI IT transformation deal from Agfa (https://www.thehindubusinessline.com/info-tech/tcs-selected-by-agfa-to-support-the-ai-led-transformation-of-its-global-it-operations/article71800045.ece)
  - [Verified] INF-021 Infosys: Infosys partners with TITAN Group for AI-led transformation (https://www.moneycontrol.com/news/business/companies/infosys-enters-strategic-partnership-with-titan-group-for-ai-led-digital-transformation-14098981.html)
  - [Verified] INF-022 Infosys: Infosys launches AI first value framework (https://finance.yahoo.com/news/infosys-unveils-ai-first-value-131200803.html)
  - [Verified] WIP-022 Wipro: Wipro Partners With Harness For AI-Native Software Delivery (https://finance.yahoo.com/sectors/technology/articles/wipro-wit-quiet-move-could-201701675.html)
  - [Verified] HCL-021 HCLTech: HCLTech partners with du for AI-driven energy efficiency (https://developingtelecoms.com/telecom-technology/energy-sustainability/21272-uaes-du-and-hcltech-explore-ai-driven-energy-efficiency.html)
  - [Verified] CTS-019 Cognizant: Cognizant pitches Neuro Cybersecurity platform for AI threat remediation (https://www.thehindubusinessline.com/info-tech/indian-it-sector-eyes-opportunity-in-cyber-threat-remediation-amidst-ai-led-security-threats/article71810358.ece)
  - [Verified] CTS-020 Cognizant: Cognizant releases physical AI impact research report (https://vir.com.vn/cognizant-estimates-physical-ai-reaches-1-trillion-us-work-166882.html)
  - [Verified] CAP-016 Capgemini: Capgemini Research Institute releases frontier AI and cybersecurity report (https://www.ad-hoc-news.de/boerse/news/corporate-news/capgemini-stock-report-warns-of-faster-ai-cyber-threats/70665167)
  - [Verified] TEM-015 Tech Mahindra: Tech Mahindra Announces Project Helix and AI Vision at AI Day (https://www.zeebiz.com/market-news/news-tech-mahindra-stock-why-brokerages-are-divided-after-ai-day-check-target-prices-406647)
  - [Verified] TEM-016 Tech Mahindra: Tech Mahindra Implements AI Fraud Detection Solution for Citizens Bank (https://www.zeebiz.com/market-news/news-tech-mahindra-stock-why-brokerages-are-divided-after-ai-day-check-target-prices-406647)
  - [Verified] TEM-017 Tech Mahindra: Tech Mahindra Partners with HPE for Agentic AI Solutions (https://www.tmcnet.com/usubmit/2026/12/09/10493345.htm)
  - [Verified] TEM-018 Tech Mahindra: Tech Mahindra unveils new AI engineering unit for commercial deployment (https://www.moneycontrol.com/news/business/markets/tech-mahindra-stock-rating-brokerages-eye-ai-led-growth-margin-expansion-after-20-rally-this-year-14098410.html)
  - [Rejected] Wipro: Wipro commits $1 billion to AI investments - event before tracking window; article text unavailable (headline only); USD value given but article shows no USD figure
  - [Rejected] Wipro: Wipro launches Wipro ai360 ecosystem - event before tracking window; article text unavailable (headline only)
  - [Rejected] Capgemini: Capgemini partners with Mistral AI for generative AI adoption - event before tracking window; article text unavailable (headline only)

## Run 2026-12-14 05:33 UTC
- Trigger: GitHub Actions · run 49219508705
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 18 → verified 7, needs review 1, rejected 2, duplicates skipped 8
  - Collected: Accenture: 12 event-like via Bing News, 4 kept, 2 with article text
  - Collected: TCS: 11 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 8 event-like via Bing News, 4 kept, 2 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Capgemini: 8 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 11 event-like via Bing News, 4 kept, 4 with article text
  - [Verified] TCS-028 TCS: TCS secures AI-led IT transformation agreement with Agfa-Gevaert Group (https://www.businesstoday.in/markets/stocks/story/tcs-shares-trade-lower-as-company-bags-ai-led-transformation-mandate-from-agfa-572325-2026-12-10)
  - [Verified] HCL-022 HCLTech: HCLTech reports $876M annualized advanced AI revenue run rate (https://www.moneycontrol.com/news/business/information-technology/hcltech-s-ai-labs-undertake-over-1-000-assignments-across-500-enterprises-as-ceos-cfos-step-in-14096394.html)
  - [Verified] CTS-021 Cognizant: Cognizant announces acquisition of Illumifin (https://seekingalpha.com/article/4974807-cognizant-despite-m-and-a-efforts-ai-is-a-threat)
  - [Verified] CTS-022 Cognizant: Cognizant secured a three-year data and agentic AI deal with Tyro. (https://www.bastillepost.com/global/article/6430243-tyro-selects-cognizant-to-unify-data-platform-and-deploy-agentic-ai-to-transform-the-merchant-experience)
  - [Verified] CAP-017 Capgemini: Capgemini Reports Fourth Quarter Bookings and Financial Results (https://www.hindustantimes.com/world-news/capgemini-expects-ai-demand-to-fuel-growth-in-year-ahead-101770978517697.html)
  - [Verified] TEM-019 Tech Mahindra: Tech Mahindra expands partnership with Google Cloud to deploy Gemini Enterprise (https://www.thefastmode.com/technology-solutions/51694-tech-mahindra-to-deploy-google-gemini-enterprise-across-50k-employees-to-accelerate-global-agentic-ai-adoption)
  - [Verified] TEM-020 Tech Mahindra: Tech Mahindra Launches Agentic AI Platform on AWS (https://www.tmcnet.com/usubmit/2026/12/10/10494384.htm)
  - [Needs review] WIP-023 Wipro: Wipro partners with CrowdStrike for AI-powered security (https://www.businesswire.com/news/home/20250912533467/en/Wipro-Partners-with-CrowdStrike-to-Deliver-AI-Powered-Unified-Security-Services)
  - [Rejected] Wipro: Wipro launches Wipro ai360 innovation ecosystem - event before tracking window
  - [Rejected] Wipro: Wipro commits $1 billion investment in AI capabilities - event before tracking window

## Run 2026-12-14 06:07 UTC
- Trigger: GitHub Actions · run 49223647911
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 31 · LLM errors: 0
- Candidate events: 17 → verified 2, needs review 2, rejected 1, duplicates skipped 12
  - Collected: Accenture: 12 event-like via Bing News, 4 kept, 2 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 9 event-like via Bing News, 4 kept, 2 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Capgemini: 8 event-like via Bing News, 3 kept, 3 with article text
  - Collected: Tech Mahindra: 12 event-like via Bing News, 4 kept, 2 with article text
  - [Verified] TCS-029 TCS: TCS reports nearly $2.5 billion AI annualized run rate (https://www.livemint.com/companies/news/n-chandrasekaran-says-tcs-will-have-as-many-ai-agents-as-employees-in-3-years-11780993716936.html)
  - [Verified] TCS-030 TCS: TCS partners with AMD, AWS, Google, and OpenAI (https://www.livemint.com/companies/news/n-chandrasekaran-says-tcs-will-have-as-many-ai-agents-as-employees-in-3-years-11780993716936.html)
  - [Needs review] HCL-023 HCLTech: HCLTech reportedly considers $500M AI and deeptech startup fund (https://techgenyz.com/business/hcltech-500m-ai-deeptech-startup-fund/)
  - [Needs review] TEM-021 Tech Mahindra: Tech Mahindra launches new FDE unit with AI specialists (https://www.business-standard.com/technology/tech-news/tech-mahindra-launches-fde-unit-plans-to-deploy-over-2-000-ai-specialists-126120700888_1.html)
  - [Rejected] Cognizant: Cognizant collaborates with NVIDIA to accelerate enterprise AI adoption - event before tracking window

## Run 2026-12-14 08:34 UTC
- Trigger: GitHub Actions · run 49244448620
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 30 · LLM errors: 0
- Candidate events: 13 → verified 5, needs review 1, rejected 1, duplicates skipped 6
  - Collected: Accenture: 11 event-like via Bing News, 4 kept, 2 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 1 with article text
  - Collected: Infosys: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 8 event-like via Bing News, 3 kept, 1 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 8 event-like via Bing News, 3 kept, 3 with article text
  - Collected: Tech Mahindra: 12 event-like via Bing News, 4 kept, 4 with article text
  - [Verified] HCL-024 HCLTech: HCLTech reports strong Q2 FY27 results with 78% AI revenue growth (https://www.dqindia.com/news/hcltechs-ai-revenue-jumps-78-but-ai-led-deflation-is-just-starting-12670107)
  - [Verified] HCL-025 HCLTech: HCLTech secures USD 1.14 billion contract with Mercedes-Benz (https://www.dqindia.com/news/hcltechs-ai-revenue-jumps-78-but-ai-led-deflation-is-just-starting-12670107)
  - [Verified] TEM-022 Tech Mahindra: Tech Mahindra launches 2,000-strong AI engineering unit (https://telecom.economictimes.indiatimes.com/news/enterprise-services/tech-mahindra-sets-up-forward-deployed-engineering-unit-with-over-2000-ai-engineers/136545475)
  - [Verified] TEM-023 Tech Mahindra: Tech Mahindra Unveils Project Helix for AI Growth (https://www.cnbctv18.com/market/tech-mahindra-share-price-project-helix-hsbc-sees-upside-jpm-nomura-cite-ai-led-pricing-risks-20050202.htm)
  - [Verified] TEM-024 Tech Mahindra: Tech Mahindra and HPE partner for enterprise agentic AI (https://techgenyz.com/artificial-intelligence/tech-mahindra-partnership/)
  - [Needs review] TCS-031 TCS: TCS debuts Payer Competitive Intelligence agentic AI (https://www.newsbytesapp.com/news/science/tcs-debuts-payer-competitive-intelligence-agentic-ai-at-aws-reinvent/tldr)
  - [Rejected] Capgemini: Capgemini launches generative AI methodology for protein engineering - event before tracking window

## Analyst review 2026-12-14
- Review queue tidy: 19 repeat(s) removed, logged in data/retired_ids.csv
  - [Removed] WIP-018: Duplicate of published event WIP-019: bp moves its core finance operations and ~3,000 staff to Wipro
  - [Removed] TCS-022: Duplicate of published event TCS-014: TCS wins multi-year ABB deal to run global network operations with AI
  - [Removed] TCS-023: Duplicate of published event TCS-015: TCS plans up to 8,900 forward-deployed AI engineers and eyes AI acquisitions
  - [Removed] TCS-024: Duplicate of published event TCS-007: TCS annualised AI revenue reaches $3.1B (>10% of revenue)
  - [Removed] TCS-025: Headline is about HCLTech, not TCS
  - [Removed] TCS-026: Duplicate of published event TCS-007: TCS annualised AI revenue reaches $3.1B (>10% of revenue)
  - [Removed] INF-022: Duplicate of published event INF-003: Infosys unveils 'AI First Value Framework' ($300B+ opportunity)
  - [Removed] TCS-028: Duplicate of queue row TCS-027: TCS wins multi-year AI IT transformation deal from Agfa
  - [Removed] HCL-022: Duplicate of published event HCL-011: HCLTech's annualised 'Advanced AI' revenue reaches $876M
  - [Removed] CTS-022: Duplicate of published event CTS-018: Tyro picks Cognizant for a three-year data and agentic AI programme
  - [Removed] CAP-017: Duplicate of published event CAP-003: Capgemini: GenAI/agentic >10% of Q4 bookings
  - [Removed] TCS-029: Duplicate of published event TCS-018: TCS chairman cites $2.4B annualised AI revenue for Q4 FY26
  - [Removed] HCL-023: Duplicate of queue row HCL-020: HCLTech explores USD 500 million AI and deeptech fund
  - [Removed] TEM-021: Duplicate of published event TEM-014: Tech Mahindra launches a Forward Deployed Engineering unit of 2,000+ AI engineers
  - [Removed] HCL-024: Duplicate of published event HCL-011: HCLTech's annualised 'Advanced AI' revenue reaches $876M
  - [Removed] HCL-025: Duplicate of published event HCL-005: HCLTech wins $1.14B AI operating-model deal
  - [Removed] TEM-022: Duplicate of published event TEM-014: Tech Mahindra launches a Forward Deployed Engineering unit of 2,000+ AI engineers
  - [Removed] TEM-023: Duplicate of queue row TEM-015: Tech Mahindra Announces Project Helix and AI Vision at AI Day
  - [Removed] TEM-024: Duplicate of queue row TEM-017: Tech Mahindra Partners with HPE for Agentic AI Solutions

## Run 2026-12-14 08:52 UTC
- Trigger: GitHub Actions · run 49247130538
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 30 · LLM errors: 0
- Candidate events: 16 → verified 0, needs review 0, rejected 1, duplicates skipped 15
  - Collected: Accenture: 11 event-like via Bing News, 4 kept, 2 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 8 event-like via Bing News, 3 kept, 1 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 8 event-like via Bing News, 3 kept, 3 with article text
  - Collected: Tech Mahindra: 12 event-like via Bing News, 4 kept, 3 with article text
  - [Rejected] TCS: TCS secures multi-year AI-led IT transformation deal with Agfa - unknown event_type ''; evidence quote not found in article (possible hallucination)

## Analyst review 2026-12-14
- approved 0, rejected 3, could not apply 0, still waiting 24
  - [Rejected] INF-020 Infosys: Infosys reports Q3 fiscal 2025 financial results - Quarterly results with no AI-specific disclosure; Infosys AI revenue is already tracked in INF-002 and INF-011
  - [Rejected] WIP-021 Wipro: Wipro reports mixed financial results for December 2025 quarter - Quarterly results with no AI-specific disclosure
  - [Rejected] TEM-018 Tech Mahindra: Tech Mahindra unveils new AI engineering unit for commercial deployment - Duplicate of TEM-014: the Forward Deployed Engineering unit (7 Dec), reported again in a brokerage note

## Run 2026-12-14 19:31 UTC
- Trigger: GitHub Actions · run 49371778330
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 19 → verified 4, needs review 0, rejected 0, duplicates skipped 15
  - Collected: Accenture: 8 event-like via Bing News, 4 kept, 1 with article text
  - Collected: TCS: 9 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Wipro: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 7 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 12 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] TCS-032 TCS: TCS reports 130 major clients engaged for AI services (https://cio.economictimes.indiatimes.com/news/artificial-intelligence/tcs-aims-to-be-worlds-largest-ai-tech-firm/131175337)
  - [Verified] TCS-033 TCS: TCS launches HyperVault AI infrastructure business with TPG (https://cio.economictimes.indiatimes.com/news/artificial-intelligence/tcs-aims-to-be-worlds-largest-ai-tech-firm/131175337)
  - [Verified] WIP-024 Wipro: Wipro reports mixed financial results for December 2025 quarter (https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html)
  - [Verified] TEM-025 Tech Mahindra: Tech Mahindra launches new AI-focused engineering initiative (https://www.moneycontrol.com/news/business/markets/tech-mahindra-stock-rating-brokerages-eye-ai-led-growth-margin-expansion-after-20-rally-this-year-14098410.html)

## Run 2026-12-21 10:48 UTC
- Trigger: GitHub Actions · run 50782478139
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 29 · LLM errors: 0
- Candidate events: 13 → verified 6, needs review 0, rejected 1, duplicates skipped 6
  - Collected: Accenture: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 1 event-like via GDELT, 1 kept, 1 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Capgemini: 7 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 9 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] ACN-016 Accenture: Accenture launches 22 specialized AI agents for app development (https://www.crn.com/news/ai/2026/accenture-s-22-ai-agents-show-where-managed-services-is-headed)
  - [Verified] ACN-017 Accenture: Accenture reports first-quarter fiscal 2027 financial results (https://www.crn.com/news/ai/2026/accenture-s-22-ai-agents-show-where-managed-services-is-headed)
  - [Verified] WIP-025 Wipro: Wipro Releases AI Proof Research Survey Report (https://news.webindia123.com/news/Articles/Business/20261217/4534041.html)
  - [Verified] CTS-023 Cognizant: Cognizant launches Agent Optimization for Google Cloud's Gemini for CX (https://finance.yahoo.com/technology/ai/articles/cognizant-collaborates-google-cloud-bring-170000993.html)
  - [Verified] CTS-024 Cognizant: Cognizant and VodafoneThree partner for AI services in UK (https://www.thehindubusinessline.com/info-tech/cognizant-vodafonethree-partner-to-deliver-ai-services-for-uk-enterprises/article71827047.ece)
  - [Verified] CAP-018 Capgemini: Capgemini subsidiary modernizes MBRHE cloud platform (https://www.prnewswire.com/news-releases/mohammed-bin-rashid-housing-establishment-builds-a-unified-cloud-and-ai-ready-foundation-for-citizen-services-with-cloud4c-part-of-capgemini-302968839.html)
  - [Rejected] TCS: Accenture reports Q1FY27 revenue of $19.43 billion - headline is about Accenture, not TCS

## Run 2026-12-23 12:02 UTC
- Trigger: GitHub Actions · run 51325831797
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 0
- Candidate events: 17 → verified 5, needs review 0, rejected 1, duplicates skipped 11
  - Collected: Accenture: 8 event-like via Bing News, 4 kept, 3 with article text
  - Collected: TCS: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Infosys: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 9 event-like via Bing News, 4 kept, 2 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Cognizant: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 8 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 11 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] ACN-018 Accenture: Accenture invests heavily in cybersecurity and operational technology acquisitions (https://www.fool.com/earnings/takeaways/2026/12/17/3-things-long-term-investors-should-know-about-accenture-earnings/)
  - [Verified] TCS-034 TCS: TCS continues annual AI employee training investment (https://yourstory.com/ai-story/tcs-abb-ai-deal-hiring-acquisitions)
  - [Verified] HCL-026 HCLTech: HCLTech opens AMD AI Factory Hub in Chennai (https://www.dqindia.com/business-technologies/hcltech-opens-amd-ai-factory-hub-to-scale-enterprise-ai-12937019)
  - [Verified] CTS-025 Cognizant: Cognizant Expands Palo Alto Networks Partnership for AI Security (https://www.wvgazettemail.com/online_features/press_releases/cognizant-expands-palo-alto-networks-collaboration-to-secure-ai-across-the-ai-lifecycle/article_63ec1639-65a5-5f12-8b9c-6b691929a0a7.html)
  - [Verified] TEM-026 Tech Mahindra: Tech Mahindra partners with CynLr for AI-powered robotics (https://www.moneycontrol.com/technology/cynlr-partners-with-tech-mahindra-to-bring-ai-powered-robotics-to-global-markets-article-14108731.html)
  - [Rejected] Wipro: Wipro publishes research on global enterprise AI adoption and spending - unknown event_type 'Thought leadership / R&D'

## Run 2026-12-28 11:43 UTC
- Trigger: GitHub Actions · run 52286813065
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 28 · LLM errors: 0
- Candidate events: 13 → verified 3, needs review 0, rejected 1, duplicates skipped 9
  - Collected: Accenture: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: TCS: 11 event-like via Bing News, 4 kept, 1 with article text
  - Collected: Infosys: 11 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Wipro: 1 event-like via GDELT, 0 kept, 0 with article text
  - Collected: HCLTech: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Cognizant: 12 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 12 event-like via Bing News, 4 kept, 2 with article text
  - [Verified] CTS-026 Cognizant: Cognizant AI Lab secures three new U.S. patents (https://finance.yahoo.com/sectors/technology/articles/cognizant-ai-lab-earns-three-130000796.html)
  - [Verified] TEM-027 Tech Mahindra: Tech Mahindra introduces vector squad-based pricing structure (https://www.analyticsinsight.net/artificial-intelligence/wipro-ltimindtree-tech-mahindra-how-ai-is-changing-it-deal-pricing)
  - [Verified] TEM-028 Tech Mahindra: Tech Mahindra secures healthcare deal tied to measurable outcomes (https://www.analyticsinsight.net/artificial-intelligence/wipro-ltimindtree-tech-mahindra-how-ai-is-changing-it-deal-pricing)
  - [Rejected] Tech Mahindra: Wipro adopts AI consumption-based pricing models - headline is about Wipro, not Tech Mahindra

## Analyst review 2027-01-01
- Review queue tidy: 4 repeat(s) removed, logged in data/retired_ids.csv
  - [Removed] INF-016: Already decided as INF-014: Out of scope: a certification/recognition (CMMI AI Maturity Level 5), not a tracked event type
  - [Removed] TCS-030: Already decided as TCS-019: Duplicate: restates partnerships already recorded (TCS-001, TCS-002, TCS-004)
  - [Removed] WIP-024: Already decided as WIP-021: Quarterly results with no AI-specific disclosure
  - [Removed] TEM-025: Already decided as TEM-018: Duplicate of TEM-014: the Forward Deployed Engineering unit (7 Dec), reported again in a brokerage note

## Run 2027-01-01 07:40 UTC
- Trigger: GitHub Actions · run 53107421278
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 32 · LLM errors: 1
- Candidate events: 11 → verified 2, needs review 0, rejected 2, duplicates skipped 7
  - Collected: Accenture: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 1 with article text
  - Collected: Infosys: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 12 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 10 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Tech Mahindra: 10 event-like via Bing News, 4 kept, 3 with article text
  - LLM error sample: Expecting property name enclosed in double quotes: line 7 column 7 (char 164)
  - [Verified] ACN-019 Accenture: Accenture and Google Cloud Form Gemini Enterprise Business Group (https://www.businessinsider.com/accenture-google-cloud-business-group-forward-deployed-engineers-ai-agents-2026-9)
  - [Verified] HCL-027 HCLTech: HCLTech to acquire Guardian India global capability center (https://www.prnewswire.com/in/news-releases/hcltech-and-guardian-sign-new-expanded-partnership-for-ai-powered-modernization-across-technology-and-operations-302827572.html)
  - [Rejected] Capgemini: Capgemini, Mistral AI and SAP partner for secure gen AI solutions - event before tracking window
  - [Rejected] Capgemini: Capgemini partners with NVIDIA for enterprise agentic AI solutions - event before tracking window

## Run 2027-01-01 07:50 UTC
- Trigger: GitHub Actions · run 53108522572
- LLM: gemini / gemini-3.5-flash-lite · look-back 14 days
- Articles sent to LLM: 26 · LLM errors: 0
- Candidate events: 11 → verified 4, needs review 0, rejected 0, duplicates skipped 7
  - Collected: Accenture: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 2 event-like via GDELT, 2 kept, 2 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 1 event-like via GDELT, 1 kept, 1 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 9 event-like via Bing News, 3 kept, 2 with article text
  - Collected: Tech Mahindra: 10 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] TCS-035 TCS: TCS launches My First AI Job training program (https://finance.yahoo.com/sectors/technology/articles/tcs-university-cincinnati-announce-first-103000754.html)
  - [Verified] HCL-028 HCLTech: HCLTech AI Labs engage over 500 global enterprises (https://www.thehindubusinessline.com/info-tech/hcltech-sees-rising-demand-to-scale-ai-adoption-across-global-enterprises/article71865877.ece)
  - [Verified] CAP-019 Capgemini: Capgemini secures over €600M intelligent operations contract (https://infotechlead.com/software/capgemini-2025-results-ai-strategy-wns-acquisition-and-q4-growth-drive-revenue-momentum-93640)
  - [Verified] CAP-020 Capgemini: Capgemini expands data sovereignty offerings via hyperscaler partnerships (https://infotechlead.com/software/capgemini-2025-results-ai-strategy-wns-acquisition-and-q4-growth-drive-revenue-momentum-93640)

## Analyst review 2027-01-01
- approved 21, rejected 13, could not apply 0, still waiting 10
  - [Approved] CTS-017 Cognizant: Cognizant connects ServiceNow AI Agents to its Neuro AI multi-agent platform
  - [Approved] INF-018 Infosys: Infosys launches Topaz Fabric, a composable stack of AI agents, services and models
  - [Approved] TCS-027 TCS: TCS wins multi-year AI-led IT transformation deal from Agfa
  - [Approved] INF-021 Infosys: Infosys signs long-term AI-led transformation deal with TITAN Group
  - [Approved] WIP-022 Wipro: Wipro and Harness team up on AI-native software delivery
  - [Approved] CTS-020 Cognizant: Cognizant research: physical AI puts another $1T of US work within AI's reach
  - [Approved] CAP-016 Capgemini: Capgemini research: only 10% run frontier AI in production for cyber defence
  - [Approved] TEM-017 Tech Mahindra: Tech Mahindra and HPE partner to take agentic AI from pilot to production
  - [Approved] CTS-021 Cognizant: Cognizant acquires insurance administrator illumifin
  - [Approved] TEM-019 Tech Mahindra: Tech Mahindra to roll out Gemini Enterprise to 50,000 staff in wider Google Cloud deal
  - [Approved] TEM-020 Tech Mahindra: Tech Mahindra launches agentic AI platform for medical product safety monitoring
  - [Approved] WIP-023 Wipro: Wipro and CrowdStrike launch AI-powered managed security service
  - [Approved] TCS-031 TCS: TCS unveils agentic AI competitive-intelligence tool for US health insurers
  - [Approved] TCS-033 TCS: TPG to invest $1B in HyperVault, TCS's AI data-centre business
  - [Approved] WIP-025 Wipro: Wipro research: 96% plan higher AI spending, but only one in four has transformed end to end
  - [Approved] CTS-023 Cognizant: Cognizant launches tuning service for AI agents built on Google Cloud's Gemini
  - [Approved] CTS-024 Cognizant: Cognizant and Vodafone Business to sell AI-enabled services to UK enterprises
  - [Approved] HCL-026 HCLTech: HCLTech opens an AMD AI Factory Hub in Chennai
  - [Approved] CTS-025 Cognizant: Cognizant adds Palo Alto Networks' Prisma AIRS to its Secure AI Services
  - [Approved] TEM-026 Tech Mahindra: Tech Mahindra and CynLr partner on adaptive AI robotics for factories
  - [Approved] ACN-019 Accenture: Accenture and Google Cloud form a Gemini Enterprise group with 1,000 forward-deployed engineers
  - [Rejected] CAP-013 Capgemini: Capgemini treats agentic AI as a full enterprise redesign - Not verifiable: a stock commentary describing strategy; no Capgemini announcement found
  - [Rejected] CAP-014 Capgemini: Capgemini launches strategic AI framework for enterprises - Duplicate: the same framework launch is already CAP-015 (Resonance AI Framework)
  - [Rejected] CTS-019 Cognizant: Cognizant pitches Neuro Cybersecurity platform for AI threat remediation - Not an event: a feature article on a platform launched in Nov 2024
  - [Rejected] ACN-017 Accenture: Accenture reports first-quarter fiscal 2027 financial results - Quarterly results with no AI-specific disclosure
  - [Rejected] CAP-018 Capgemini: Capgemini subsidiary modernizes MBRHE cloud platform - No AI angle: a cloud modernisation project described as AI-ready
  - [Rejected] ACN-018 Accenture: Accenture invests heavily in cybersecurity and operational technology acquisitions - Not a single event: a results article totalling past acquisitions
  - [Rejected] TCS-034 TCS: TCS continues annual AI employee training investment - Out of scope: ongoing internal training spend, not an announcement
  - [Rejected] TEM-027 Tech Mahindra: Tech Mahindra introduces vector squad-based pricing structure - Not verifiable: an industry article on pricing; no Tech Mahindra announcement found
  - [Rejected] TEM-028 Tech Mahindra: Tech Mahindra secures healthcare deal tied to measurable outcomes - Not verifiable: unnamed client in an industry article on pricing
  - [Rejected] HCL-027 HCLTech: HCLTech to acquire Guardian India global capability center - Duplicate: the Guardian deal and India GCC purchase (16 Jul 2026) is already HCL-008
  - [Rejected] HCL-028 HCLTech: HCLTech AI Labs engage over 500 global enterprises - Not an event: a cumulative client count since 2023 quoted in a feature article
  - [Rejected] CAP-019 Capgemini: Capgemini secures over €600M intelligent operations contract - Duplicate: the EUR 600M+ intelligent operations contract is already recorded in CAP-003
  - [Rejected] CAP-020 Capgemini: Capgemini expands data sovereignty offerings via hyperscaler partnerships - Not a single event: a results article listing existing hyperscaler partnerships

## Run 2027-01-01 09:28 UTC
- Trigger: GitHub Actions · run 53118621171
- LLM: gemini / gemini-3.1-flash-lite · look-back 14 days
- Articles sent to LLM: 31 · LLM errors: 0
- Candidate events: 20 → verified 3, needs review 2, rejected 7, duplicates skipped 8
  - Collected: Accenture: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: TCS: 10 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Infosys: 8 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 4 kept, 4 with article text
  - Collected: Cognizant: 11 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Capgemini: 10 event-like via Bing News, 3 kept, 3 with article text
  - Collected: Tech Mahindra: 11 event-like via Bing News, 4 kept, 3 with article text
  - [Verified] WIP-026 Wipro: Wipro reports metrics on Microsoft 365 Copilot usage and agent deployment (https://finance.yahoo.com/technology/ai/articles/wipro-ai-metrics-distinguishing-activity-143417044.html)
  - [Verified] HCL-030 HCLTech: HCLTech showcases AI-native telecom solutions at MWC 2026 (https://finance.yahoo.com/news/hcltech-drive-dialogues-ai-native-165200802.html)
  - [Verified] CAP-021 Capgemini: Capgemini to hire 45,000 employees with focus on AI skills (https://www.financialexpress.com/life/technology-capgemini-india-to-hire-up-to-45000-in-2025-to-prioritise-ai-ready-workforce-3934551/)
  - [Needs review] HCL-029 HCLTech: HCLTech plans to launch a 500 million dollar deeptech investment fund (https://www.msn.com/en-in/news/other/hcltech-eyes-500-million-deeptech-fund-amid-fears-of-ai-disruption/ar-AA2j2iP2)
  - [Needs review] CTS-027 Cognizant: Cognizant launches agentic AI solution for Oracle finance systems (https://www.msn.com/en-us/news/other/cognizant-introduces-agentic-ai-offering-for-oracle-enterprise-finance/ar-AA2k894O)
  - [Rejected] Accenture: Accenture and Google launch Gemini Enterprise Business Group - unknown event_type ''
  - [Rejected] TCS: Infosys reports growth in AI services revenue contribution - headline is about Infosys, not TCS; unknown event_type ''
  - [Rejected] TCS: TCS reports over $3.1 billion in annualised AI-related service revenue - unknown event_type ''
  - [Rejected] Infosys: Infosys reports growth in AI services revenue contribution - unknown event_type ''
  - [Rejected] Capgemini: Capgemini Research Institute publishes report on AI-driven cybersecurity challenges - unknown event_type ''
  - [Rejected] Tech Mahindra: Tech Mahindra and ServiceNow expand partnership for enterprise AI deployment - unknown event_type ''
  - [Rejected] Tech Mahindra: Tech Mahindra to launch AI and Innovation Center of Excellence - unknown event_type ''; theme outside taxonomy

## Run 2027-01-01 09:39 UTC
- Trigger: GitHub Actions · run 53119863039
- LLM: gemini / gemini-3.1-flash-lite · look-back 14 days
- Articles sent to LLM: 26 · LLM errors: 0
- Candidate events: 10 → verified 0, needs review 0, rejected 0, duplicates skipped 10
  - Collected: Accenture: 1 event-like via GDELT, 1 kept, 1 with article text
  - Collected: TCS: 11 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Infosys: 9 event-like via Bing News, 4 kept, 3 with article text
  - Collected: Wipro: 11 event-like via Bing News, 4 kept, 2 with article text
  - Collected: HCLTech: 11 event-like via Bing News, 3 kept, 2 with article text
  - Collected: Cognizant: 10 event-like via Bing News, 4 kept, 2 with article text
  - Collected: Capgemini: 10 event-like via Bing News, 2 kept, 2 with article text
  - Collected: Tech Mahindra: 11 event-like via Bing News, 4 kept, 3 with article text

## Analyst review 2027-01-01
- approved 2, rejected 3, could not apply 0, still waiting 10
  - [Approved] WIP-026 Wipro: Wipro scales Microsoft 365 Copilot to over 100,000 employees
  - [Approved] CTS-027 Cognizant: Cognizant launches agentic finance service for Oracle users, built on OpenAI models
  - [Rejected] HCL-030 HCLTech: HCLTech showcases AI-native telecom solutions at MWC 2026 - Not an event: a trade-show preview (MWC 2026) of existing solutions
  - [Rejected] CAP-021 Capgemini: Capgemini to hire 45,000 employees with focus on AI skills - Out of scope: a general hiring plan for 2025; AI training is part of onboarding, not an AI talent commitment
  - [Rejected] HCL-029 HCLTech: HCLTech plans to launch a 500 million dollar deeptech investment fund - Duplicate: the same reported $500M fund is already waiting as HCL-020

## Analyst review 2027-01-01
- approved 8, rejected 0, could not apply 0, still waiting 10
  - [Approved] TCS-036 TCS: TCS scales Microsoft 365 Copilot to over 100,000 employees
  - [Approved] INF-023 Infosys: Infosys scales Microsoft 365 Copilot to over 100,000 employees
  - [Approved] ACN-020 Accenture: Accenture Edge and AWS offer six ready-made services to mid-market firms
  - [Approved] INF-024 Infosys: Infosys and AWS collaborate to speed up enterprise use of generative AI
  - [Approved] HCL-031 HCLTech: HCLTech signs AWS collaboration agreement for AI in financial services
  - [Approved] CAP-022 Capgemini: Capgemini offers sovereign-ready cloud and AI on the AWS European Sovereign Cloud
  - [Approved] CAP-023 Capgemini: Capgemini joins OpenAI's Frontier Alliance as a founding member
  - [Approved] WIP-027 Wipro: Wipro opens an Applied AI centre for Anthropic's Claude models

## Analyst review 2027-01-01
- approved 10, rejected 0, could not apply 0, still waiting 10
  - [Approved] CTS-028 Cognizant: Cognizant adopts Anthropic's Claude and opens it to up to 350,000 staff
  - [Approved] CTS-029 Cognizant: Cognizant joins OpenAI's first group of Codex partners
  - [Approved] ACN-021 Accenture: Accenture and Mistral AI sign a multi-year collaboration
  - [Approved] ACN-022 Accenture: Accenture, Avanade and Microsoft build an agentic factory system
  - [Approved] ACN-023 Accenture: Accenture and ServiceNow start a joint forward-deployed engineering programme
  - [Approved] HCL-032 HCLTech: HCLTech widens its Google Cloud alliance for agentic AI
  - [Approved] HCL-033 HCLTech: HCLTech and ServiceNow bring AI agents to Gemini Enterprise
  - [Approved] HCL-034 HCLTech: HCLTech joins the Microsoft Discovery platform for AI-led research
  - [Approved] CAP-024 Capgemini: Capgemini and Microsoft plan managed sovereign cloud and AI services
  - [Approved] TEM-029 Tech Mahindra: Tech Mahindra and AMD sign a multi-year deal on AI infrastructure
