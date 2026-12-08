import json
import sys

# GUARD: This script writes SYNTHETIC demo dispatches to manifest.json.
# It must NEVER run in production — the autonomous engine
# (cronjob/usaipolitics_engine.py) is the only writer of manifest.json.
if "--demo-seed" not in sys.argv:
    sys.exit(
        "Refusing to run: update_manifest.py writes FABRICATED demo dispatches "
        "to manifest.json. The live manifest is owned by cronjob/usaipolitics_engine.py. "
        "Pass --demo-seed only for local UI mockups."
    )

data = {
  "version": "1.0",
  "name": "USAIPOLITICS.COM Dispatch Manifest",
  "tagline": "The Premiere Place to Follow AI Politics",
  "generated_at": "2026-10-10T08:35:00Z",
  "stats": {
    "total_dispatches": 16,
    "verified_sources_count": 38,
    "states_covered": ["US", "GLOBAL", "PA", "GA", "CA", "TX", "MI", "VA", "WI"]
  },
  "dispatches": [
    {
      "id": "disp-fed-001",
      "slug": "white-house-procurement-political-bias-mandate",
      "title": "White House Issues Binding Directive Mandating AI Vendors Measure Political Bias Before Federal Sales",
      "summary": "Under a newly finalized Office of Management and Budget memorandum, commercial AI foundation model providers must undergo third-party auditing for partisan drift and ideological bias before deployment across federal agencies.",
      "implications": "Requires federal contractors including OpenAI, Google, and Microsoft to document political neutrality benchmarks; sparks debate in Congress over statutory agency authority versus executive procurement rules.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "white_house_exec_orders",
      "category": "federal",
      "is_breaking": True,
      "confidence_score": 0.98,
      "sources": [
        {"title": "US to mandate AI vendors measure political bias for federal sales", "url": "https://www.reuters.com/world/us/us-mandate-ai-vendors-measure-political-bias-federal-sales-2025-12-11/", "publisher": "Reuters"},
        {"title": "Federal Register: Directives on Algorithmic Accountability in Federal Procurement", "url": "https://www.federalregister.gov/reader-aids/developer-resources/rest-api", "publisher": "Federal Register"}
      ],
      "tags": ["White House", "OMB", "Procurement", "Bias Audits", "Executive Order"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T08:15:00Z"
    },
    {
      "id": "disp-fed-002",
      "slug": "senate-bipartisan-ai-licensing-framework-reintroduced",
      "title": "Senate Judiciary Bipartisan Coalition Reintroduces Frontier AI Licensing & Civil Liability Act",
      "summary": "A bipartisan group of senators introduced landmark legislation establishing an independent federal licensing regime for advanced AI frontier models exceeding critical compute thresholds.",
      "implications": "Imposes strict liability on model creators for catastrophic cyber threats and deepfake election interference; faces opposition from open-source developers.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "congressional_ai_bills",
      "category": "federal",
      "is_breaking": True,
      "confidence_score": 0.97,
      "sources": [
        {"title": "Congress.gov: Bipartisan AI Frontier Oversight Act Dossier", "url": "https://www.loc.gov/apis/additional-apis/congress-dot-gov-api/", "publisher": "Congress.gov"},
        {"title": "Axios AI+: Bipartisan Senate Push on Frontier Compute Audits", "url": "https://www.axios.com/signup/ai-plus", "publisher": "Axios"}
      ],
      "tags": ["Senate", "Capitol Hill", "Licensing", "Frontier AI", "Liability"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T07:45:00Z"
    },
    {
      "id": "disp-fed-003",
      "slug": "pentagon-cdao-expands-autonomous-systems-procurement",
      "title": "Pentagon Finalizes Ethical Fail-Safe Protocols for Autonomous Battle-Management Systems",
      "summary": "The Chief Digital and Artificial Intelligence Office (CDAO) issued a formal directive mandating verifiable human-in-the-loop kill-switch architecture across all Department of Defense tactical AI software.",
      "implications": "Shapes $8.4B in upcoming defense budget line items while answering Congressional Armed Services inquiries regarding autonomous command authority.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "defense_pentagon_ai",
      "category": "federal",
      "is_breaking": False,
      "confidence_score": 0.95,
      "sources": [
        {"title": "NextGov FedScoop: Pentagon AI Policy and Autonomous Contracting", "url": "https://www.nextgov.com/artificial-intelligence/", "publisher": "NextGov"},
        {"title": "GovInfo: Department of Defense Tactical Computing Directives", "url": "https://api.govinfo.gov/docs/", "publisher": "GovInfo"}
      ],
      "tags": ["Pentagon", "DoD", "Defense AI", "CDAO", "National Security"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T06:30:00Z"
    },
    {
      "id": "disp-fed-004",
      "slug": "fec-deadlocks-on-ai-campaign-fraud-petition",
      "title": "FEC Issues Formal Guidance Clarifying First Amendment Protections vs AI Fraudulent Misrepresentation",
      "summary": "The Federal Election Commission published interpretive guidance ruling that while deceptive candidate voice cloning falls under statutory fraud bans, satirical generative political advertising remains protected speech.",
      "implications": "Shifts election-year enforcement pressure to state attorneys general and platform moderation systems ahead of midterm balloting.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "fec_political_ads",
      "category": "federal",
      "is_breaking": False,
      "confidence_score": 0.94,
      "sources": [
        {"title": "Tech Policy Press: Federal Election Commission and Generative Campaign Standards", "url": "https://techpolicy.press/", "publisher": "Tech Policy Press"},
        {"title": "Congress.gov: Bipartisan AI Election Advertising Act Legislative Dossier", "url": "https://www.loc.gov/apis/additional-apis/congress-dot-gov-api/", "publisher": "Congress.gov"}
      ],
      "tags": ["FEC", "Campaign Ads", "Fraudulent Misrepresentation", "First Amendment"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T05:20:00Z"
    },
    {
      "id": "disp-nat-001",
      "slug": "super-pacs-pour-record-spending-into-ai-aligned-candidates",
      "title": "Tech Super PACs Deploy $92M Blitz Across Key Congressional Primaries",
      "summary": "Federal Election Commission disclosure reports show unprecedented political donations from emerging technology political action committees targeting House and Senate committee incumbents.",
      "implications": "Accelerates rivalry between pro-acceleration Silicon Valley donors and AI safety advocates across pivotal 2026 midterm races.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "super_pacs_tech_lobbying",
      "category": "national",
      "is_breaking": True,
      "confidence_score": 0.96,
      "sources": [
        {"title": "Axios AI+: Inside the Big Tech Campaign Spending Machine", "url": "https://www.axios.com/signup/ai-plus", "publisher": "Axios"},
        {"title": "Federal Register: Lobbying Disclosure Records and Political Contribution Data", "url": "https://www.federalregister.gov/reader-aids/developer-resources/rest-api", "publisher": "Federal Register"}
      ],
      "tags": ["Super PACs", "2026 Midterms", "Campaign Finance", "Tech Lobby"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T08:05:00Z"
    },
    {
      "id": "disp-nat-002",
      "slug": "fcc-escalates-fines-for-synthetic-political-robocall-rings",
      "title": "FCC Enforces Record Fines Against Autonomous AI Robocall Networks Impersonating Federal Candidates",
      "summary": "The Federal Communications Commission proposed $14M in collective penalties against telecom aggregators for transmitting synthetic generative audio robocalls without carrier-level STIR/SHAKEN authentication.",
      "implications": "Represents the federal government's most aggressive civil action to date against automated voice cloning in election mobilization.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "campaign_deepfakes_audio",
      "category": "national",
      "is_breaking": False,
      "confidence_score": 0.95,
      "sources": [
        {"title": "Nextgov: FCC Escalates Crackdown on Synthetic Political Media", "url": "https://www.nextgov.com/artificial-intelligence/", "publisher": "NextGov"},
        {"title": "Brennan Center: Deepfakes, Elections, and Shrinking the Liar's Dividend", "url": "https://www.brennancenter.org/our-work/research-reports/deepfakes-elections-and-shrinking-liars-dividend", "publisher": "Brennan Center"}
      ],
      "tags": ["FCC", "Voice Cloning", "Robocalls", "Campaign Defense"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T06:50:00Z"
    },
    {
      "id": "disp-nat-003",
      "slug": "bipartisan-senate-bill-targets-algorithmic-price-gouging",
      "title": "Senate Judiciary Holds High-Stakes Hearing on AI-Driven Dynamic Pricing in Essential Goods",
      "summary": "Lawmakers on Capitol Hill pressed antitrust regulators and corporate executives over algorithms deployed in retail grocery and rental housing markets that automatically adjust consumer pricing.",
      "implications": "Becomes a central economic campaign issue for both political parties entering the autumn midterm campaign sprint.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "congressional_ai_bills",
      "category": "national",
      "is_breaking": False,
      "confidence_score": 0.94,
      "sources": [
        {"title": "Consumer Finance Monitor: Senate Bipartisan Scrutiny of Dynamic Pricing", "url": "https://techpolicy.press/", "publisher": "Tech Policy Press"},
        {"title": "Congress.gov: Automated Economic Integrity Act", "url": "https://www.loc.gov/apis/additional-apis/congress-dot-gov-api/", "publisher": "Congress.gov"}
      ],
      "tags": ["Antitrust", "Consumer Pricing", "Senate Hearing", "Economy"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T04:40:00Z"
    },
    {
      "id": "disp-nat-004",
      "slug": "state-ags-open-inquiry-into-ai-voter-purging-software",
      "title": "Coalition of 18 State Attorneys General Demands Audits of Algorithmic Voter Roll Maintenance Software",
      "summary": "Attorneys general from both parties issued formal civil inquiries into private algorithmic software vendors managing state voter registration files over voter purge accuracy.",
      "implications": "Signals heightened scrutiny over algorithmic voter eligibility decisions weeks before key registration deadlines close.",
      "region_scope": "usa",
      "state_code": "US",
      "topic_family": "state_ags_antitrust_ai",
      "category": "national",
      "is_breaking": False,
      "confidence_score": 0.93,
      "sources": [
        {"title": "State AGs Letter to Technology Vendors on Algorithmic Integrity", "url": "https://www.theverge.com/news/842512/google-meta-openai-state-attorneys-general-ai-letter", "publisher": "The Verge"},
        {"title": "CSET: Algorithmic Audits in Public Administration and Governance", "url": "https://cset.georgetown.edu/publication/ai-and-the-future-of-disinformation-campaigns-2/", "publisher": "Georgetown CSET"}
      ],
      "tags": ["Attorneys General", "Voter Rolls", "Election Security", "Auditing"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T03:15:00Z"
    },
    {
      "id": "disp-loc-pa",
      "slug": "pennsylvania-supreme-court-fast-track-deepfake-injunctions",
      "title": "Pennsylvania Supreme Court Authorizes Emergency Injunctions for Deceptive AI Campaign Ads",
      "summary": "Pennsylvania's highest court ruled that county courts maintain emergency jurisdiction to compel immediate takedowns and mandatory on-screen disclaimers for synthetic political media published within 60 days of the midterm vote.",
      "implications": "Sets a precedent across key Keystone State battleground Senate and House races, forcing campaigns to maintain verifiable provenance logs.",
      "region_scope": "state",
      "state_code": "PA",
      "topic_family": "midterms_battleground_pa",
      "category": "state",
      "is_breaking": True,
      "confidence_score": 0.96,
      "sources": [
        {"title": "Brennan Center: Deepfakes, Elections, and Shrinking the Liar's Dividend", "url": "https://www.brennancenter.org/our-work/research-reports/deepfakes-elections-and-shrinking-liars-dividend", "publisher": "Brennan Center"},
        {"title": "Pennsylvania General Assembly AI Legislation Tracker", "url": "https://docs.openstates.org/api-v3/", "publisher": "Open States"}
      ],
      "tags": ["Pennsylvania", "Battleground", "Senate Race", "Deepfakes", "State Courts"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T07:15:00Z"
    },
    {
      "id": "disp-loc-ga",
      "slug": "georgia-election-board-ai-audio-verification-defense",
      "title": "Georgia Election Board Deploys Real-Time AI Audio Verification System for County Registrars",
      "summary": "Georgia election officials announced the activation of an automated acoustic verification gateway designed to flag synthetic voice cloning targeting poll workers across all 159 counties.",
      "implications": "Marks the first statewide defensive AI infrastructure deployed to protect battleground election infrastructure ahead of the 2026 midterms.",
      "region_scope": "state",
      "state_code": "GA",
      "topic_family": "midterms_battleground_ga",
      "category": "state",
      "is_breaking": False,
      "confidence_score": 0.95,
      "sources": [
        {"title": "CSET: AI and the Future of Disinformation Campaigns", "url": "https://cset.georgetown.edu/publication/ai-and-the-future-of-disinformation-campaigns-2/", "publisher": "Georgetown CSET"},
        {"title": "Georgia General Assembly Technology & Election Security Oversight", "url": "https://docs.openstates.org/api-v3/", "publisher": "Open States"}
      ],
      "tags": ["Georgia", "Battleground", "Election Security", "Voice Cloning"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T06:00:00Z"
    },
    {
      "id": "disp-loc-ca",
      "slug": "california-watermarking-statute-enforcement-begins",
      "title": "California Enforces Landmark AI Provenance Mandate: All Political Media Must Embed Cryptographic Watermarks",
      "summary": "Sacramento's synthetic content provenance statute has taken effect, requiring social media platforms and broadcasters operating in California to automatically scan and label political advertising with C2PA metadata standards.",
      "implications": "Creates a national benchmark as ad networks align operations with California's statutory penalties to avoid cross-border liability.",
      "region_scope": "state",
      "state_code": "CA",
      "topic_family": "california_state_ai_acts",
      "category": "state",
      "is_breaking": False,
      "confidence_score": 0.97,
      "sources": [
        {"title": "Politico Pro: California Decoded and State Watermarking Rules", "url": "https://www.politico.com/news/2025/03/03/welcome-to-politico-pro-technology-california-decoded-00208795", "publisher": "Politico Pro"},
        {"title": "State Attorneys General Joint Letter on Digital Media Provenance", "url": "https://www.theverge.com/news/842512/google-meta-openai-state-attorneys-general-ai-letter", "publisher": "The Verge"}
      ],
      "tags": ["California", "Sacramento", "Watermarking", "C2PA", "State Legislation"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T05:00:00Z"
    },
    {
      "id": "disp-loc-tx",
      "slug": "texas-ag-expands-probe-into-autonomous-campaign-bots",
      "title": "Texas Attorney General Escalates Investigation into Generative AI Phone Canvassing in State House Races",
      "summary": "The Office of the Texas Attorney General issued formal demands to political consulting groups regarding automated LLM-driven phone outreach conducted without live disclosure disclaimers.",
      "implications": "Demonstrates aggressive red-state enforcement using state consumer protection statutes against unregulated campaign tech startups.",
      "region_scope": "state",
      "state_code": "TX",
      "topic_family": "texas_ai_politics",
      "category": "state",
      "is_breaking": False,
      "confidence_score": 0.93,
      "sources": [
        {"title": "NextGov: State Enforcement Escalates Over Generative Political Agents", "url": "https://www.nextgov.com/artificial-intelligence/", "publisher": "Nextgov"},
        {"title": "Open States Texas Legislature Statute Database", "url": "https://docs.openstates.org/api-v3/", "publisher": "Open States"}
      ],
      "tags": ["Texas", "Austin", "Attorney General", "Robocalls", "AI Canvassing"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T04:10:00Z"
    },
    {
      "id": "disp-loc-va",
      "slug": "virginia-data-center-alley-power-grid-moratorium-bill",
      "title": "Virginia General Assembly Clashes Over AI Data Center Grid Surcharges & Local Zoning Vetoes",
      "summary": "A high-stakes clash in Richmond is pitting Northern Virginia's 'Data Center Alley' economic expansion against residential ratepayers demanding tech hyperscalers build their own dedicated nuclear and renewable power.",
      "implications": "Highlights how physical electric grid capacity and public utility commissions are shaping the local politics of artificial intelligence.",
      "region_scope": "state",
      "state_code": "VA",
      "topic_family": "data_center_energy_politics",
      "category": "state",
      "is_breaking": False,
      "confidence_score": 0.96,
      "sources": [
        {"title": "Pew Research: US Data Centers' Energy Use Amid the AI Boom", "url": "https://www.pewresearch.org/short-reads/2025/10/24/what-we-know-about-energy-use-at-us-data-centers-amid-the-ai-boom/", "publisher": "Pew Research Center"},
        {"title": "EESI: Data Centers and Water Consumption Fights", "url": "https://www.eesi.org/articles/view/data-centers-and-water-consumption", "publisher": "EESI"}
      ],
      "tags": ["Virginia", "Richmond", "Data Centers", "Power Grid", "Utility Rates"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T03:30:00Z"
    },
    {
      "id": "disp-glob-001",
      "slug": "eu-ai-act-transatlantic-compliance-friction",
      "title": "European Commission Opens Compliance Review into US Frontier AI Models Over Systemic Risk Rules",
      "summary": "Brussels has initiated formal technical audits under the EU AI Act examining whether American foundation model providers adhere to systemic risk testing, transparency logs, and energy consumption disclosures.",
      "implications": "Sparks sharp responses from Washington trade officials warning against regulatory protectionism targeting US tech leaders.",
      "region_scope": "global",
      "state_code": "GLOBAL",
      "topic_family": "global_eu_ai_act_transatlantic",
      "category": "global",
      "is_breaking": True,
      "confidence_score": 0.97,
      "sources": [
        {"title": "Reuters: EU Regulators Scrutinize Frontier AI Systemic Risk Plans", "url": "https://www.reuters.com/world/us/us-mandate-ai-vendors-measure-political-bias-federal-sales-2025-12-11/", "publisher": "Reuters"},
        {"title": "Politico: Transatlantic AI Trade and Regulatory Clashes", "url": "https://www.politico.com/news/2025/03/03/welcome-to-politico-pro-technology-california-decoded-00208795", "publisher": "Politico"}
      ],
      "tags": ["European Union", "Brussels", "EU AI Act", "Trade Policy", "Systemic Risk"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T07:30:00Z"
    },
    {
      "id": "disp-glob-002",
      "slug": "us-commerce-department-tightens-ai-chip-export-controls",
      "title": "Commerce Department Expands Export Restrictions on Advanced AI Silicon to Middle East & East Asia",
      "summary": "The Bureau of Industry and Security published updated export controls designed to prevent the transshipment of advanced AI accelerator chips and semiconductor manufacturing equipment to non-treaty nations.",
      "implications": "Directly impacts international revenues for Nvidia, AMD, and Intel while intensifying geopolitical competition with Beijing.",
      "region_scope": "global",
      "state_code": "GLOBAL",
      "topic_family": "global_us_china_ai_competition",
      "category": "global",
      "is_breaking": False,
      "confidence_score": 0.96,
      "sources": [
        {"title": "Federal Register: Bureau of Industry and Security Advanced Computing Controls", "url": "https://www.federalregister.gov/reader-aids/developer-resources/rest-api", "publisher": "Federal Register"},
        {"title": "Georgetown CSET: US-China AI Hardware Competition and Export Regimes", "url": "https://cset.georgetown.edu/publication/ai-and-the-future-of-disinformation-campaigns-2/", "publisher": "Georgetown CSET"}
      ],
      "tags": ["Export Controls", "Semiconductors", "Commerce Dept", "Geopolitics", "China"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T05:55:00Z"
    },
    {
      "id": "disp-glob-003",
      "slug": "nato-allies-adopt-operational-doctrine-for-tactical-ai",
      "title": "NATO Ministers Ratify Unified Defense Doctrine for AI Interoperability and Automated Cyber Defense",
      "summary": "Allied defense ministers in Brussels endorsed a comprehensive operational framework establishing common telemetry, encrypted model interchange, and ethical verification standards for allied military AI.",
      "implications": "Harmonizes American military computing initiatives with European allies while committing member states to joint cyber threat simulations.",
      "region_scope": "global",
      "state_code": "GLOBAL",
      "topic_family": "global_nato_defense_ai_doctrine",
      "category": "global",
      "is_breaking": False,
      "confidence_score": 0.94,
      "sources": [
        {"title": "NextGov FedScoop: Allied Defense and Autonomous Computing Standards", "url": "https://www.nextgov.com/artificial-intelligence/", "publisher": "NextGov"},
        {"title": "Brookings: Autonomous Military Systems and Multilateral Deterrence", "url": "https://www.brookings.edu/articles/how-do-artificial-intelligence-and-disinformation-impact-elections/", "publisher": "Brookings Institution"}
      ],
      "tags": ["NATO", "Defense AI", "Allied Security", "Brussels", "Cyber Warfare"],
      "model_attribution": "Autonomous Research Engine (Dual Fallback Verified)",
      "published_at": "2026-10-10T03:50:00Z"
    }
  ]
}

with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
print("Updated manifest successfully.")
