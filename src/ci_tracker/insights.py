"""Analyst layer: key findings and battle cards.

Written by the analyst from the verified events in data/ci_events.csv (event IDs
cited in brackets). The LLM helps collect and structure the data; the "so what"
is human judgement. Update after each refresh.
"""

AS_OF = "1 Jan 2027"

KEY_FINDINGS = [
    {
        "title": "Access to frontier models is now table stakes, so the race has moved to delivery capacity",
        "evidence": "7 of 8 firms announced a tie-up with OpenAI or Anthropic, and 5 with both: Accenture, "
                    "TCS, Infosys, HCLTech and Cognizant [ACN-001, ACN-002, TCS-002, TCS-006, INF-001, INF-008, "
                    "HCL-001, HCL-013, CTS-028, CTS-029]. Capgemini announced OpenAI and lists itself as an Anthropic partner, without a "
                    "dated announcement [CAP-023]; Wipro announced a Claude centre [WIP-027]. All 8 "
                    "work with Google Cloud. TCS is tied to all 8 partners on the map [TCS-001, TCS-002, TCS-003, TCS-004, "
                    "TCS-005, TCS-006, TCS-031, TCS-036]; Accenture and HCLTech to 7 each.",
        "so_what": "Saying 'we partner with OpenAI' no longer sets a firm apart. Buyers should ask who has "
                   "certified people and live production references on each model. Tech Mahindra is "
                   "the only firm with neither tie-up in the tracker, which leaves it exposed in model-led deals.",
    },
    {
        "title": "Talent has become the product: 'forward-deployed' and 'frontier' squads",
        "evidence": "Cognizant: 25,000+ for Claude, 25,000+ for OpenAI and 18,000+ for Gemini "
                    "[CTS-010, CTS-009, CTS-008]. "
                    "TCS: up to 8,900 forward-deployed engineers planned [TCS-015]. Wipro: 1,500 forward-deployed engineers [WIP-008]. Tech Mahindra: a Forward Deployed Engineering unit of 2,000+ [TEM-014]. Accenture: 1,000 forward-deployed engineers for Gemini Enterprise [ACN-019]. Capgemini: Outcome Deployed Engineer "
                    "pods [CAP-004]. Accenture and HCLTech: dedicated Anthropic business units [ACN-002, HCL-013].",
        "so_what": "Expect AI work to be sold as named, certified pods priced on outcomes, not on headcount. "
                   "The people-model of IT services is being repackaged rather than replaced.",
    },
    {
        "title": "Two M&A playbooks: global majors buy scale, Indian majors buy vertical depth",
        "evidence": "Capgemini–WNS $3.3B [CAP-001]. Accenture: $4.9B across 17 deals in FY26 [ACN-005], then a 70% stake in Volkswagen's engineering firm IAV [ACN-012]. "
                    "Cognizant: Astreya (~$600M), Wizeline and illumifin [CTS-004, CTS-011, CTS-021]. Indian peers made tuck-ins: Infosys in "
                    "healthcare ($465M) and insurance ($95M) [INF-004, INF-005]; Tech Mahindra in payments [TEM-002]; "
                    "Wipro bought contracts and raised its insurtech stake [WIP-005, WIP-007].",
        "so_what": "WNS on its own ($3.3B) is worth more than every disclosed acquisition and stake bought by the "
                   "five Indian firms in the tracker put together (about $2.6B). Indian majors are trading scale "
                   "for domain credibility.",
    },
    {
        "title": "Buying a client's captive centre (GCC) has become a way to win deals",
        "evidence": "HCLTech bought Guardian's India GCC "
                    "for $10.5M with a 7-year deal [HCL-008]. TCS is taking over Best Buy's India GCC "
                    "[TCS-008]. Infosys is building Truist's GCC [INF-009]. Wipro is taking over bp's finance operations and about 3,000 staff [WIP-019].",
        "so_what": "2 of 8 firms took over a client GCC in 2026 (HCLTech, TCS); Infosys is building one for Truist, and Wipro is absorbing bp's finance team. Clients' GCC leaders now face providers offering "
                   "to absorb their centres. This is a key watch area for GCC-focused intelligence teams.",
    },
    {
        "title": "Firms are racing to disclose AI services revenue, but the numbers can't be compared directly",
        "evidence": "TCS: $3.1B annualised, more than 10% of revenue [TCS-007]. HCLTech: 'Advanced AI' up from "
                    "$620M to $876M annualised in two quarters [HCL-003, HCL-011]. Infosys: 10.5% of quarterly "
                    "revenue in Sep-26, up from 5.5% in Dec-25 [INF-011, INF-002]. Capgemini: more than 10% of "
                    "Q4 2025 bookings [CAP-003].",
        "so_what": "Each firm defines 'AI services revenue' differently: run-rate, bookings or a share of the "
                   "quarter. Normalise the definitions before benchmarking, or the league table misleads.",
    },
    {
        "title": "Sovereign and India-built AI is a new axis of competition",
        "evidence": "HCLTech: $150M in Sarvam AI plus 50MW of AI data centres [HCL-004, HCL-007], and a Cohere partnership for sovereign AI in Canada and Germany [HCL-016]. "
                    "TCS HyperVault: 100MW with OpenAI and up to $1B from TPG [TCS-002, TCS-033]. Capgemini: sovereign cloud and AI with AWS and Microsoft [CAP-022, CAP-024]. Accenture: Mistral models for clients that want sovereign AI [ACN-021]. Tech Mahindra: BharatGPT combined with "
                    "Project Indus [TEM-004].",
        "so_what": "Public-sector and regulated buyers in India, the Middle East and Europe will weigh where "
                   "models and data sit. Firms without a sovereignty story risk being left out of those deals.",
    },
]

WATCH_LIST = [
    "TCS's first AI acquisitions after saying it is eyeing them alongside its forward-deployed engineer plan [TCS-015]",
    "Whether Tech Mahindra announces a frontier-lab alliance (the only firm with no OpenAI or Anthropic tie-up tracked), and whether Wipro adds OpenAI [WIP-027]",
    "Accenture's planned ~$5B of further acquisitions in FY27: IAV (70%, with Volkswagen) is the first large one; which AI targets follow [ACN-005, ACN-012]",
    "Cognizant's first deployment-ready Frontier cohort (planned for Q4 2026) and named client results [CTS-005]",
    "Q3 FY27 results (Jan 2027): AI services revenue disclosures from TCS, Infosys and HCLTech [TCS-007, INF-011, HCL-011]",
    "Cognizant's Wizeline integration and Accenture's Qantas transition: early tests of AI-era outsourcing [CTS-011, ACN-009]",
]

# How to compete is written for a hypothetical mid-tier IT services challenger.
BATTLE_CARDS = {
    "Accenture": {
        "positioning": "'Reinvention partner of choice': the most client-focused, AI-enabled firm",
        "ai_assets": "Accenture Anthropic Business Group; OpenAI flagship programme; Faculty Frontier; ~110k AI & data staff",
        "key_moves": "Anthropic and OpenAI alliances (Dec-25); Faculty acquisition, whose CEO became CTO (Jan-26); Avanseus telecom AI and Mistral collaboration (Feb-26); agentic factory system with Microsoft (Apr-26); forward-deployed engineering with ServiceNow (May-26); 17 deals worth $4.9B in FY26; Gemini Enterprise group with 1,000 forward-deployed engineers and mid-market AI services with AWS (Sep-26); Sagacity and Avicado (Oct-26); Qantas outsourcing deal, Mondelēz agentic Order-to-Cash and 70% of VW's engineering firm IAV (Nov-26); $480M autonomous-AI venture with Jio and Reflection open-weight AI for US federal agencies (Dec-26)",
        "strengths": "Largest M&A firepower; C-suite access; allied with OpenAI, Anthropic and Mistral; pre-built industry assets (telecom, construction, customer)",
        "gaps": "Premium pricing; 17 acquisitions in FY26 to integrate at once",
        "how_to_win": "Compete where price and outcome certainty matter (run-heavy deals, mid-market). Offer fixed-outcome pilots and faster time-to-value than a large Accenture programme",
    },
    "TCS": {
        "positioning": "Aims to be 'the world's largest AI-led technology services company'",
        "ai_assets": "HyperVault AI infrastructure (100MW with OpenAI); Claude business unit; Gemini Enterprise across its portfolio",
        "key_moves": "Weatherford outcome-based AI renewal (Aug-25); ListEngage $72.8M (Oct-25); up to $1B from TPG for HyperVault (Nov-25); Coastal Cloud (Dec-25, largest TCS deal); AMD (Jan); OpenAI and HyperVault (Feb); ServiceNow (Feb); Google Cloud (Apr); Mistral Forge, Rezolve Ai agentic commerce and SKF AI-led contract (May); Microsoft 365 Copilot for 100,000+ staff, Anthropic Global Premier Partner and $2.4B AI run-rate cited at the AGM (Jun); ABB AI network deal and plan for up to 8,900 forward-deployed engineers (Jul); Best Buy GCC (Oct); Enterprise AI Study (Nov); Agfa AI-led IT deal and AWS-built insurer intelligence tool (Dec)",
        "strengths": "Broadest partner coverage: tie-ups with all 8 AI partners on the map; AI services revenue of $3.1B, more than 10% of the total; huge delivery scale; strong BFSI franchise",
        "gaps": "Headline growth is slow (~2.8% YoY in constant currency in Q2 FY27); so many partners risks diluting focus",
        "how_to_win": "Present breadth as complexity. Lead with one deep, certified platform partnership and a named team the client can meet",
    },
    "Infosys": {
        "positioning": "AI-first services firm targeting a $300B+ AI services opportunity",
        "ai_assets": "Infosys Topaz and Topaz Fabric; AI First Value Framework (6 value pools); Anthropic CoE (telecom); Columbia Enterprise AI Center",
        "key_moves": "Topaz Fabric agentic AI suite (Nov-25); AWS generative AI collaboration and Cognition Devin (Jan); Anthropic, AI services revenue at 5.5% and AI First Value Framework (Feb); Optimum Healthcare ($465M) and Stratus ($95M) (Mar); OpenAI Codex and Google Cloud (Apr); Microsoft 365 Copilot for 100,000+ staff (Jun); Columbia centre and Truist GCC (Oct); AI services revenue at 10.5% of revenue (Oct); TITAN Group AI-led transformation (Dec)",
        "strengths": "Clear AI service taxonomy that buyers can follow; new depth in healthcare and P&C insurance; Finacle as a ready channel for banking AI",
        "gaps": "FY27 growth guidance cut to 1-2% despite AI services revenue at 10.5%; two healthcare and insurance acquisitions still to integrate",
        "how_to_win": "In healthcare and insurance, expect Optimum and Stratus references. Counter with outcome-priced pilots and platform-neutral delivery",
    },
    "Wipro": {
        "positioning": "Consulting-led, AI-powered firm with a separate AI-native platforms business",
        "ai_assets": "Wipro Intelligence (WINGS, WEGA, NetOxygen, CROAMIS); LIFT framework; 1,500 forward-deployed engineers on Gemini",
        "key_moves": "CyberShield managed security with CrowdStrike (Sep-25); HARMAN DTS ($375M, closed Dec-25); Factory agent-native development (Jan); AI-powered operating model (Feb); Harness AI software delivery (Mar); AI-Native Platforms Unit (Apr); Mindsprint with $1B+ Olam deal (Apr); Alpha Net contracts (Apr); ServiceNow (May); Microsoft 365 Copilot for 100,000+ staff, Applied AI centre for Claude, Aggne stake to 80% and METRO cloud exit (Jun); Google Cloud and LIFT (Aug); FlarreAI stake (Oct); Labelbox and bp finance operations with ~3,000 staff (Nov); AI Proof research (Dec)",
        "strengths": "Creative deal structures (acquisition plus contract); IP separated from services; engineering depth from DTS",
        "gaps": "No OpenAI alliance at group level tracked, and its Claude centre is recent (Jun-26); AI bets are small stakes (FlarreAI for $2,000) rather than scale deals",
        "how_to_win": "Ask for live production references on Gemini and Claude, not centre launches. Lead with multi-model options and production references in the client's industry",
    },
    "HCLTech": {
        "positioning": "Services plus software: AI Force across engineering, operations and applications",
        "ai_assets": "AI Force 2.0; AI Foundry; HCLSoftware (UnO Agentic, Actian, Jaspersoft); OpenAI partner; Anthropic Global Premier Partner with a dedicated business unit",
        "key_moves": "OpenAI partnership (Jun-25); AWS agreement for AI in financial services (Nov-25); Microsoft Discovery (Dec-25); wider Google Cloud alliance (Mar); AI Force 2.0 (Apr); ServiceNow agents on Gemini (Jun); Sarvam $150M (Jun); $1.14B AI deal and Jaspersoft (Jul); ₹3,500 cr AI data centres (Jul); Guardian GCC (Jul); Robotiq.ai (Sep, closed Oct); Anthropic partnership and $876M AI run-rate (Oct); mainframe AI agents and Cohere sovereign AI (Nov); AMD AI Factory Hub in Chennai (Dec)",
        "strengths": "Owns software IP and is now building its own AI infrastructure; won a $1B+ AI-led deal; sovereign-AI stake",
        "gaps": "'Advanced AI' revenue ($876M annualised) is defined narrowly and differently from peers; several software acquisitions to integrate",
        "how_to_win": "In infrastructure and run deals they bundle software. Position on openness and freedom from lock-in, and ask about exit costs",
    },
    "Cognizant": {
        "positioning": "'AI Builder': bridging AI investment and enterprise value",
        "ai_assets": "Neuro AI; Flowsource; Claude (25k), OpenAI (25k) and Gemini (18k) Frontier Capability Groups; Astreya AI OpsHub",
        "key_moves": "Claude for up to 350,000 staff (Nov-25); Microsoft (Dec-25); 3Cloud (Jan); Cognition (Jan); OpenAI Codex partner and Astreya ~$600M (Apr); Pearson entry-level work study and ServiceNow agent link-up (Jun); Frontier talent pledge (Jul); 37% Odyssey saving (Sep); Activate unit, Google and OpenAI groups, Q3 results (Oct); Wizeline, Claude group, Patient Hub with NVIDIA, Qualys cyber alliance and Chennai AI training centre (Nov); illumifin insurance operations, Tyro agentic AI programme, physical-AI research, Gemini agent tuning, Oracle agentic finance with OpenAI models, Vodafone Business and Palo Alto Networks (Dec)",
        "strengths": "Most aggressive public talent commitments; a measured proof point (37% net saving with Cognition); stack running from AI infrastructure to software engineering",
        "gaps": "Announcements lean on headcount and badges, with few named client results; four acquisitions in 2026 (3Cloud, Astreya, Wizeline, illumifin) to integrate",
        "how_to_win": "Ask for production references, not certification numbers. Lead with measured case studies and accountable delivery leads",
    },
    "Capgemini": {
        "positioning": "Catalyst for enterprise-wide AI adoption, led by agentic 'Intelligent Operations'",
        "ai_assets": "WNS Intelligent Operations; OpenAI Frontier Alliance (founding member); Google Cloud AI Enterprise Hub; Outcome Deployed Engineer pods",
        "key_moves": "Resonance AI Framework (Jul-25); WNS $3.3B (Jul-25, closed Oct-25); Cloud4C (Nov-25); GenAI over 10% of Q4 bookings, sovereign cloud and AI with AWS and Microsoft, and OpenAI Frontier Alliance (Feb); Google Hub (Apr); sale of US federal unit (Sep); Q3 +11.7% (Oct); EU AI Office consortium, Telia mandate and 'AI Yield' research (Nov); frontier-AI cyber defence research (Dec)",
        "strengths": "Largest AI-motivated acquisition tracked; strong in operations and BPO; European sovereignty credentials",
        "gaps": "About 5 points of 2026 growth is acquired, not organic; ~€700M restructuring; leaving the US federal market",
        "how_to_win": "Capgemini plus WNS is strong in operations deals. Compete on transition risk, US-specific references and price",
    },
    "Tech Mahindra": {
        "positioning": "Telecom-first AI and India-built ('sovereign') AI platforms",
        "ai_assets": "Project Indus; TechM Orion; ontology-driven agentic platform with Microsoft; ServiceNow AI & Innovation CoE; Forward Deployed Engineering unit (2,000+)",
        "key_moves": "AMD infrastructure deal (Sep-25); Microsoft agentic platform for telecom (Mar); Avant acquisition (Apr); ServiceNow Client Zero and CoE (Aug); Uniphore Agentic AI Factory and Rezolve Ai agentic commerce (Aug); AWS Agentic Process Transformation Center, CoRover BharatGPT and Infinite Uptime Physical AI (Sep); Google Cloud expansion, 12,500+ staff on Gemini, and SpaceXSI AI coding (Oct); Forward Deployed Engineering unit, Gemini Enterprise for 50,000 staff, HPE agentic AI, 3Analytics product-safety platform and CynLr robotics (Dec)",
        "strengths": "Deep telecom domain; sovereign-AI story; credibility from using the ServiceNow platform itself first ('Client Zero')",
        "gaps": "No frontier-lab alliance tracked; small-ticket M&A",
        "how_to_win": "Outside telecom and manufacturing their AI story is thinner. Compete in BFSI with stronger model partnerships",
    },
}
