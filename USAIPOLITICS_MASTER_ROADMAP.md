# USAIPOLITICS.COM — Master Architecture & Autonomous Execution Roadmap
**"The Premiere Place to Follow AI Politics"**

---

## 1. Executive Summary & Core Transfer from `markgitup-research-desk`

By adopting the proven unattended architectural pattern from `markgitup-research-desk` and tailoring it specifically to **USAIPOLITICS.COM**, we establish a fully autonomous, server-side news and intelligence machine with zero human maintenance required:

1. **Persistent Topic Cycle & Novelty Ledger**:
   - Instead of generic AI topics, rotate through 24-32 distinct **US Political AI topic families** (Federal Legislation, FEC & Campaign Finance, Deepfakes & Synthetic Audio/Video, State Legislation, AI Lobbying, Defense/Procurement, Data Center Power Fights, Court Precedents, etc.).
   - Persistent `search-history.json` tracks query angles over a 7-day cooldown window to eliminate repetitiveness.

2. **Dual-Tier Model Chain with Automatic Fallback**:
   - Primary: Local LLM (`/v1/chat/completions`) or fast low-cost model.
   - Automatic Fallback: Hermes / OpenAI / Claude API if the primary inference is down, times out (>45s), or outputs malformed JSON.
   - Strict Integrity: Validated JSON output only. The model outputs structured schema fields (headline, summary, tags, state code, verified source citations, policy sentiment/implication); it never authors unescaped HTML.

3. **Multi-Source Evidence Verification (Minimum 2 Sources)**:
   - News retrieval via NewsAPI, Congress.gov, Federal Register, OpenStates, Bing News RSS, and SearXNG.
   - Every dispatch requires at least 2 distinct, authoritative sources. If <2 sources exist for a proposed angle, the system retries or halts without mutating the public ledger.

4. **The Killer Location Hook (Zero-Input IP Geolocation Hero)**:
   - Client-side zero-permission IP lookup via GeoJS (`https://get.geojs.io/v1/ip/geo.json`) or Cloudflare/server header injection.
   - Automatically maps visitor IP to their respective US State (e.g. PA, CA, TX, GA, NY, MI, AZ).
   - Dynamically highlights **Local State AI Political News & Legislation** right inside the primary Hero News Deck, while battleground states and national breaking stories anchor the secondary deck.
   - Includes seamless manual State Override Selector so political junkies can drill into any state.

5. **Monetization Engine (Pre-Election Sprint Ready)**:
   - Top Tier Header & Sticky Billboards for political sponsors, tech advocacy coalitions, PACs, and legal firms.
   - Native sponsored dispatches ("Featured Policy Intelligence").
   - Pro Member Database & Historical Archive access wall (Stripe / Ghost / LemonSqueezy integration point).
   - Automated Newsletter sponsorship blocks.

---

## 2. Multi-Phase Master Implementation Checklist

### PHASE 1: Data Contracts, Topic Cycles & Repository Structure
- [ ] **1.1 Directory Scaffolding**:
  - `data/topic-cycle.json` (US AI Politics 28-family matrix)
  - `data/search-history.json` (Query novelty ledger)
  - `data/states.json` (50 States + DC mapping, legislative bodies, battleground flags)
  - `manifest.json` (Authoritative dispatch ledger)
  - `html/` (Deterministic standalone article pages)
  - `cronjob/` (Autonomous engine daemon & fallback runner)
  - `assets/` (CSS, JS, neural visual canvas, icons, ad assets)
- [ ] **1.2 Topic Matrix Setup**:
  - 28 high-velocity US Political AI categories:
    1. White House & Federal Executive Orders
    2. Congressional AI Regulation Bills (Senate & House)
    3. Campaign Deepfakes & Synthetic Candidate Voice Tracking
    4. State-Level AI Bills (California, Texas, Florida, NY, etc.)
    5. FEC, FCC & Political Ad Disclosures
    6. AI Lobbying Expenditures & Big Tech Super PACs
    7. AI in Defense, Pentagon & Intelligence Contracting
    8. Copyright, Fair Use & Media Political Lawsuits
    9. Data Center Land Battles, Water & Energy Grid Politics
    10. State Attorneys General Antitrust & Algorithmic Collusion
    11. Voter Microtargeting & LLM-Driven Canvassing
    12. Autonomous Weapons & National Security Directives
    13. Election Administration & AI Cyber Threats
    14. Critical Battleground State Spotlights (PA, GA, MI, WI, NC, NV, AZ)
- [ ] **1.3 Dispatch Schema Contract**:
  - `id`, `slug`, `title`, `summary` (2-3 sentences), `analysis` (key implications), `region_scope` (`usa`, `state`), `state_code` (e.g., `CA`, `TX`, `ALL`), `topic_family`, `sources` (`[{title, url, publisher}]`), `published_at`, `model_attribution`, `tags`, `is_breaking`, `confidence_score`.

---

### PHASE 2: Autonomous Crawler & Fallback Synthesis Engine
- [ ] **2.1 Multi-Engine Search Harvester**:
  - Connectors: NewsAPI + Bing News RSS direct extraction + Congress.gov + OpenStates + Federal Register.
  - Multi-query formulation: Generates primary and adjacent search queries per topic family.
  - Deduplication filter: Strict URL and title similarity matching against `search-history.json`.
- [ ] **2.2 Strict 2-Source Verification Gate**:
  - Reject reports with <2 unique domains or invalid URLs before LLM synthesis.
- [ ] **2.3 Dual-Inference Pipeline with Auto-Fallback**:
  - Primary Inference: Local Ollama / vLLM / OpenAI-compatible endpoint.
  - Secondary Inference: Claude 3.5 Sonnet / OpenAI GPT-4o via API fallback if primary times out or returns malformed data.
  - JSON schema enforcement: Strict parsing check; quarantine failed attempts in `BAD/` folder.
- [ ] **2.4 Deterministic HTML & Manifest Generator**:
  - Generate standalone article pages under `/html/[slug].html` with OpenGraph tags, canonical URLs, and schema.org microdata.
  - Atomic write to `manifest.json` (newest dispatches first, capped archive).
  - Generate RSS 2.0 and Atom feeds for syndication (`feed.xml`).

---

### PHASE 3: Next-Gen "Drudge Meets High-Tech" Portal with Location Hero
- [ ] **3.1 Zero-Input IP Geolocation Engine**:
  - Direct async call to `https://get.geojs.io/v1/ip/geo.json` (fallback: Cloudflare geo headers if on CF, or ipapi).
  - Extract `region` (State Name) and `country_code`.
  - Discard raw IP immediately; client caches detected state in `sessionStorage` for snappy performance.
- [ ] **3.2 Location-Reactive Hero News Deck**:
  - Hero Card 1 (Local Impact): "YOUR STATE REPORT: [State Name] AI Policy & Incidents". If visitor is in Ohio, instantly highlights Ohio AI political news or nearest regional action.
  - Hero Card 2 (National Power Shift): Breaking Federal AI action / White House / Congress.
  - Hero Card 3 (2026 Election Watch): Critical Battleground / Campaign AI exploitation alert.
  - Fallback State Mode: If visitor is non-US or location lookup fails, defaults to National Battleground Spotlight with instant state switcher.
- [ ] **3.3 Drudge-Density 3-Column Live Grid**:
  - Column 1: **Federal & Capital Hill** (White House, Congress, Agencies, Courts).
  - Column 2: **Campaigns & Midterms 2026** (Deepfakes, Ads, Super PACs, Voter Tech).
  - Column 3: **50 States Watch** (State bills, local data center battles, Attorneys General).
- [ ] **3.4 Live Interactive Features**:
  - Interactive US State Filter: Click any state badge or dropdown to filter dispatches instantly.
  - Live AI Bias & Verification Badge: Visible source counter ("2 Verified Sources", "Gov Primary Citation").
  - Neural Canvas Background: Lightweight, non-intrusive interactive p5.js / canvas background.
  - Day / Night Reading Mode.

---

### PHASE 4: Monetization Architecture (Pre-Election Season Launch)
- [ ] **4.1 Premium Ad & Sponsor Slots**:
  - **Slot A (Masthead Sponsor)**: High-visibility 728x90 / responsive sponsor strip right under the masthead ("Presented by [Sponsor] — Policy Intelligence for the AI Era").
  - **Slot B (Hero Native Card)**: Branded policy brief / think-tank whitepaper / sponsor card dynamically blended into grid.
  - **Slot C (Column Sponsor Placements)**: 300x250 sidebar / inline sponsor cards between news clusters.
  - **Slot D (Newsletter Masthead Sponsor)**.
- [ ] **4.2 "Pro Database & Archive Access" Gating System**:
  - Teaser locks on historical articles older than 14 days or deep analytical dossiers.
  - Clean "Unlock Full AI Politics Policy Ledger — Join USAIPOLITICS Pro" modal.
  - Newsletter capture integration with instant CSV/database logging.
- [ ] **4.3 Sponsor Inquiries & Media Kit Page**:
  - `/sponsor.html`: Live rate card, audience demographics, automated inquiry form.

---

### PHASE 5: Unattended Server Daemon & Production Deployment
- [ ] **5.1 Server Scheduler Daemon**:
  - Python runner configured as an hourly systemd service / cron job (`0 * * * *`).
  - Self-healing watchdog: Logs job runs to `data/jobs_log.json`, alerts on consecutive failures, retries on transient network disconnects.
- [ ] **5.2 Security & Protection**:
  - Web root lockdown via `.htaccess` (protect `.csv`, `.json` internal config, scripts).
  - Rate limiting on subscriber and inquiry endpoints.
- [ ] **5.3 Automated Static Delivery**:
  - Apache / Nginx serving pure static HTML, JSON, and assets with cache-control headers (`max-age=300` for `manifest.json`, `max-age=3600` for assets).
- [ ] **5.4 Browser & Mobile Quality Verification**:
  - Verify responsive rendering on Mobile, Tablet, and Desktop.
  - Test geolocation resolution across different US states and non-US fallback.
  - Validate 100% autonomous cycle execution.
