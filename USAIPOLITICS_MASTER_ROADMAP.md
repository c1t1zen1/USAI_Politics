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

> **SYNC NOTE (Dec 8, 2026):** `[x]` = verified live in code/production. Repo:
> github.com/c1t1zen1/USAI_Politics (GitHub Pages). Live manifest: 100 dispatches,
> engine publishing hourly.

### PHASE 1: Data Contracts, Topic Cycles & Repository Structure
- [x] **1.1 Directory Scaffolding**:
  - `data/topic-cycle.json` (US AI Politics 28-family matrix — *shipped with 47 families*)
  - `data/search-history.json` (Query novelty ledger)
  - `data/states.json` (50 States + DC mapping, legislative bodies, battleground flags)
  - `manifest.json` (Authoritative dispatch ledger)
  - `html/` (Deterministic standalone article pages)
  - `cronjob/` (Autonomous engine daemon & fallback runner)
  - ~~`assets/`~~ *(inline CSS/JS in generated index.html + root icon/OG files)*
- [x] **1.2 Topic Matrix Setup**:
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
- [x] **1.3 Dispatch Schema Contract**:
  - `id`, `slug`, `title`, `summary` (2-3 sentences), `implications` (was `analysis`), `region_scope` (`usa`, `state`, `global`), `state_code` (e.g., `CA`, `TX`, `US`, `GLOBAL`), `topic_family`, `category`, `sources` (`[{title, url, publisher}]`), `published_at`, `model_attribution`, `tags`, `is_breaking`, `confidence_score`.

---

### PHASE 2: Autonomous Crawler & Fallback Synthesis Engine
- [x] **2.1 Multi-Engine Search Harvester**:
  - Connectors: NewsAPI + Bing News RSS + Google News RSS — *shipped*; Congress.gov + OpenStates + Federal Register — *still pending (gov-source trust upgrade)*
  - Multi-query formulation: Generates primary and adjacent search queries per topic family. — *+ umbrella fallback pool*
  - Deduplication filter: Strict URL and title similarity matching against `search-history.json`. — *domain/publisher+title keys; slug dedupe at manifest*
- [x] **2.2 Strict 2-Source Verification Gate**:
  - Reject reports with <2 unique domains or invalid URLs before LLM synthesis. — *under-sourced runs quarantined to `BAD/`; hard 7-day recency gate added Oct 12*
- [x] **2.3 Dual-Inference Pipeline with Auto-Fallback**:
  - Primary Inference: Local Ollama / vLLM / OpenAI-compatible endpoint.
  - Secondary Inference: Claude 3.5 Sonnet / OpenAI GPT-4o via API fallback if primary times out or returns malformed data. — *+ third tier: deterministic generator*
  - JSON schema enforcement: Strict parsing check; quarantine failed attempts in `BAD/` folder.
- [x] **2.4 Deterministic HTML & Manifest Generator**:
  - Generate standalone article pages under `/html/[slug].html` with OpenGraph tags, canonical URLs, and schema.org microdata.
  - Atomic write to `manifest.json` (newest dispatches first, capped archive). — *`.tmp`+`os.replace`, cap 300*
  - [ ] Generate RSS 2.0 and Atom feeds for syndication (`feed.xml`). — *next up*

---

### PHASE 3: Next-Gen "Drudge Meets High-Tech" Portal with Location Hero
- [x] **3.1 Zero-Input IP Geolocation Engine**:
  - Direct async call to `https://get.geojs.io/v1/ip/geo.json` — *live in index.html*
  - Extract `region` (State Name) and `country_code`.
  - Discard raw IP immediately; client caches detected state — *session/localStorage*
- [x] **3.2 Location-Reactive Hero News Deck**:
  - Interactive 50-state map hero: click/geolocate a state → left column becomes that state's wire — *shipped (map-driven variant of the 3-hero-card spec)*
  - Federal "Capitol Hill & White House Executive Wire" section below the grid
  - Fallback State Mode: manual state selector + GeoJS auto-detect
- [x] **3.3 Drudge-Density 3-Column Live Grid**:
  - Column 1: **Local State Report** (selected state's wire + all-state archive)
  - Column 2: **US National Hottest** (federal/campaigns)
  - Column 3: **General Global News**
- [x] **3.4 Live Interactive Features**:
  - Interactive US State Filter: clickable SVG map + mobile state chips.
  - Live AI Bias & Verification Badge: visible source counter per dispatch.
  - Neural Canvas Background: space/telemetry hero treatment.
  - [ ] Day / Night Reading Mode. — *dark-only today*

---

### PHASE 4: Monetization Architecture (Pre-Election Season Launch)
- [x] **4.1 Premium Ad & Sponsor Slots** *(placements exist; no sold sponsors yet)*:
  - **Slot A (Masthead Sponsor)**: "Leaderboard Partner" strip under ticker — *live*
  - **Slot B (Hero Native Card)**: "Sponsored Midterm Intelligence" dossier card in grid — *live*
  - **Slot C (Column Sponsor Placements)**: sponsor box inside article template — *live*
  - **Slot D (Newsletter Masthead Sponsor)** — *pending newsletter*
- [ ] **4.2 "Pro Database & Archive Access" Gating System** — *teaser sections live; no auth/paywall backend yet*:
  - Teaser locks on historical articles older than 14 days or deep analytical dossiers.
  - Clean "Unlock Full AI Politics Policy Ledger — Join USAIPOLITICS Pro" modal.
  - [x] Newsletter capture integration with instant CSV/database logging. — *`subscribe-simple.php` → `subscribers.csv`*
- [x] **4.3 Sponsor Inquiries & Media Kit Page**:
  - `/sponsor.html`: Live rate card, audience demographics, automated inquiry form. — *rate card live; demographics + form pending*

---

### PHASE 5: Unattended Server Daemon & Production Deployment
- [x] **5.1 Server Scheduler Daemon**:
  - Python runner configured as an hourly systemd service / cron job (`0 * * * *`). — *cPanel cron + `flock`; verified end-to-end*
  - Self-healing watchdog: Logs job runs to `data/jobs_log.json` — *done*; alerts on consecutive failures — *still pending*
- [x] **5.2 Security & Protection**:
  - Web root lockdown via `.htaccess` (protect `.csv`, `.json` internal config, scripts). — *+ CSP/HSTS/nosniff headers*
  - Rate limiting on subscriber and inquiry endpoints. — *60s/IP, 429 verified*
- [x] **5.3 Automated Static Delivery**:
  - Apache serving pure static HTML, JSON, and assets — *LiteSpeed/cPanel + GitHub Pages*
- [x] **5.4 Browser & Mobile Quality Verification**:
  - Verify responsive rendering on Mobile, Tablet, and Desktop. — *mobile chips bar + breakpoints live*
  - Test geolocation resolution across different US states and non-US fallback.
  - Validate 100% autonomous cycle execution. — *100-dispatch rolling manifest, hourly verified*
