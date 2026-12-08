# US AI Politics — Master Build Plan & Walkthrough

Complete phased checklist and walkthrough to build usaipolitics.com as the definitive authority on AI in American politics, targeting the **November 3, 2026 midterm elections**.

> **SYNC NOTE (Dec 8, 2026):** Boxes ticked `[x]` below were verified against the
> codebase + `STATUS.md`. **Architecture divergence:** Phases 2–7 were planned as a
> PHP CMS + PostgreSQL stack; the shipped architecture is the lighter
> `markgitup-research-desk` pattern (static site + `manifest.json` ledger + Python
> cron engine + one PHP subscribe endpoint — see `USAIPOLITICS_MASTER_ROADMAP.md`).
> The DB-schema items remain as the future "database product" reference. Repo now
> lives at github.com/c1t1zen1/USAI_Politics and deploys to GitHub Pages.

---

## Project Summary

| Item | Decision |
|------|----------|
| **Domain** | `usaipolitics.com` (primary), `aipolitician.world` (landing page only for now) |
| **Hosting** | RackNerd VPS (web) + second VPS (heavy compute) |
| **Web Stack** | Apache/Nginx + custom slim/vanilla PHP CMS |
| **Database** | PostgreSQL |
| **Backend Workers** | Python 3.13 on VPS → pushes to HTTPS webserver |
| **AI (Large)** | Anthropic Claude / OpenAI API (blog posts, deep analysis) |
| **AI (Small/Fast)** | Local LLM on VPS (summaries, tagging, entity extraction) |
| **TTS** | Kokoro on VPS (or newer local TTS models) |
| **Newsletter** | Custom HTML emails, own SMTP, cron-automated |
| **Social Posting** | Buffer or Make.com, all 6 platforms |
| **Social Platforms** | LinkedIn, TikTok, X, Threads, Instagram, YouTube |
| **Monetization** | Free beta → paid tiers later (General + Pro) |
| **Design** | Drudge Report style: 3-column layout, fast, information-dense |
| **Content Cadence** | 1 blog/day + all daily news across 3 columns |

---

## Site Layout (Drudge Report Style)

```
┌─────────────────────────────────────────────────────┐
│  LOGO  │  US AI POLITICS  │  Byline + Summary       │
│         AI Disclaimer Banner                         │
├─────────────────────────────────────────────────────┤
│           ◄ Blog Carousel (latest posts) ►           │
├────────────────┬────────────────┬────────────────────┤
│  USA FOCUS     │  GLOBAL FOCUS  │  STATE-LEVEL FOCUS │
│  (left col)    │  (center col)  │  (right col)       │
│  Headlines +   │  Headlines +   │  Headlines +        │
│  summaries     │  summaries     │  summaries          │
│  ...           │  ...           │  ...                │
├────────────────┴────────────────┴────────────────────┤
│  [Database Access - Members Only]                    │
│  Footer / About / Ethics / Contact                   │
└─────────────────────────────────────────────────────┘
```

---

## PHASE 1 — Security, Setup & Foundation

### 1.1 Security & Housekeeping
- [ ] Move `usAIpolitics.txt` credentials out of web-accessible directory into server config (e.g., `/etc/usaipolitics/`) — *still outstanding: file is `.htaccess`-denied but inside webroot; needs cPanel File Manager move*
- [x] Rename `htaccess` → `.htaccess` (Apache requires the leading dot)
- [x] Set up Git repo for the project; add `.gitignore` with `.env`, `*.csv`, credentials — *repo: github.com/c1t1zen1/USAI_Politics (Dec 8, 2026)*
- [x] Create `.env` file pattern for all secrets (API keys, DB creds, SMTP creds)
- [x] Archive `usAIpolitics.html` (simpler version); use `index (2).html` as canonical landing page base — *canonical is now generated `index.html` via `generate_new_index.py`*
- [x] Rate-limit the subscription endpoint (`subscribe-simple.php`) to prevent abuse — *60s/IP cooldown + honeypot + CSV injection neutralized (429 verified live)*

### 1.2 Domain & Server Configuration
- [x] Confirm DNS for `usaipolitics.com` pointing to host — *live on cPanel/LiteSpeed; GitHub Pages mirror at c1t1zen1.github.io/USAI_Politics*
- [ ] Point `aipolitician.world` DNS to same VPS (or a simple landing page host)
- [x] Set up SSL certificates (Let's Encrypt) for both domains — *HTTPS enforced via `.htaccess` 301 on usaipolitics.com*
- [x] Configure Apache virtual hosts for both domains — *cPanel host*
- [ ] Configure email deliverability: SPF, DKIM, DMARC for `@usaipolitics.com`
- [ ] Verify own SMTP server is working for newsletter sending
- [ ] ~~Install PostgreSQL on VPS~~ — *deferred: static JSON ledger instead (see sync note)*
- [ ] ~~Install Python 3.13 virtual environment (`venv`) on the worker VPS~~ — *engine runs via cPanel cron + GitHub Actions*
- [ ] ~~Install Redis on worker VPS (for task queuing with Celery)~~ — *deferred: hourly cron + `flock` instead*

### 1.3 Brand Identity
- [x] Finalize logo (simple, bold, works at all sizes)
- [x] Lock color palette and typography (Inter font already chosen)
- [x] Design favicon, social media profile images, OG share images — *`make_brand_assets.py`; favicon.svg/ico, apple-touch-icon, icon-192/512, og-image*
- [ ] Write core copy: About, Mission, Methodology
- [x] Write **AI Disclaimer** text — *partial: "Published autonomously… Two-Lens Editorial Standard" footer on every dispatch; dedicated banner/podcast script pending*
- [ ] Write Ethics & Transparency page (AI labeling, editorial independence, corrections policy)

### 1.4 Register API Keys & Accounts
- [x] NewsAPI — **already have** ✓ *(key blank in `.env` — re-add to activate connector)*
- [ ] Congress.gov API — register at api.congress.gov
- [ ] Federal Register API — register at federalregister.gov/developer
- [ ] GovInfo API — register at api.govinfo.gov
- [ ] OpenStates API — register at openstates.org
- [x] GDELT — no key needed, free access *(connector not yet written)*
- [ ] Anthropic Claude API key
- [ ] OpenAI API key — *server key 401s; engine on deterministic fallback until replaced*
- [ ] Create accounts on: LinkedIn, TikTok, X, Threads, Instagram, YouTube
- [ ] Set up Buffer or Make.com account for social scheduling

---

## PHASE 2 — Custom CMS & Database

> **DIVERGED (Dec 8 sync):** The shipped architecture is static HTML + `manifest.json`
> + Python engine (per `USAIPOLITICS_MASTER_ROADMAP.md`), not PHP/PostgreSQL.
> Items below are the reference design for the future "database product" tier —
> equivalences noted per item. `region_scope`, `sources`, `tags`, `confidence_score`,
> `jobs_log` all exist today as JSON, not SQL.

### 2.1 PostgreSQL Database Schema

**Walkthrough:** Design the core schema that powers everything — news articles, blogs, entities, tags, users, and the membership system.

- [ ] Design and create core tables:
  - `articles` — id, title, summary, body, source_url, source_name, published_at, ingested_at, region_scope (usa/global/state), state_code, article_type (news/blog), is_published, ai_generated, confidence_score
  - `tags` — id, name, slug, category (topic/region/risk_type/entity_type)
  - `article_tags` — article_id, tag_id (many-to-many)
  - `entities` — id, name, type (person/org/agency/bill), description
  - `article_entities` — article_id, entity_id
  - `users` — id, email, password_hash, display_name, tier (free/general/pro), created_at, is_active
  - `subscribers` — id, email, subscribed_at, source, is_active (for newsletter-only signups)
  - `podcasts` — id, title, description, audio_url, duration, published_at, script_text, article_ids (source articles)
  - `jobs_log` — id, job_type, started_at, ended_at, status, error_msg, retry_count
  - `prompts` — id, name, version, prompt_text, created_at (for prompt versioning/auditing)
  - `newsletters` — id, subject, html_body, sent_at, recipient_count
- [ ] Add indexes on: `articles.published_at`, `articles.region_scope`, `article_tags`, `entities.name`
- [x] Implement `region_scope` field: `usa`, `global`, `state` (+ `state_code` for state-level) — *in manifest dispatch records*
- [ ] Create seed data migration script
- [ ] Import the 5 headline URLs from the business brief as initial seed articles

### 2.2 Custom PHP CMS — Core Framework

**Walkthrough:** Slim vanilla PHP with a clean MVC-ish structure. No heavy framework — fast, debuggable, fully yours.

- [ ] Set up project directory structure:
  ```
  /var/www/usaipolitics.com/
  ├── public/              # Web root (Apache points here)
  │   ├── index.php        # Front controller / router
  │   ├── assets/          # CSS, JS, images
  │   └── uploads/         # Media uploads
  ├── app/
  │   ├── config.php       # DB connection, env vars
  │   ├── router.php       # URL routing
  │   ├── controllers/     # Page controllers
  │   ├── models/          # DB query classes
  │   ├── views/           # PHP templates
  │   └── helpers/         # Utility functions
  ├── admin/               # Admin panel (protected)
  │   ├── index.php
  │   ├── controllers/
  │   └── views/
  ├── api/                 # Internal API endpoints (for Python workers to push to)
  │   └── index.php
  ├── templates/
  │   └── email/           # HTML email templates
  └── .env                 # Secrets (gitignored)
  ```
- [ ] Build front controller (`public/index.php`) with simple URL router
- [ ] Build database connection class (PDO + PostgreSQL)
- [ ] Build base model class with CRUD helpers
- [ ] Build base view/template renderer (PHP includes, no template engine needed)
- [ ] Set up Apache `.htaccess` rewrite rules for clean URLs

### 2.3 Public-Facing Pages

**Walkthrough:** Drudge Report-inspired layout. Information-dense, fast-loading, sticky.

- [x] **Homepage** — the main 3-column Drudge-style page *(live: `index.html`)*:
  - Top 1/3: Logo + "US AI Politics" + byline + short summary for new visitors
  - AI Disclaimer banner (persistent, visible) — *partial: footer disclaimer line; full banner pending*
  - ~~Blog carousel~~ *→ interactive 50-state map + ticker instead*
  - Three columns below:
    - **Left column:** Local/state headlines (`region_scope = 'state'`, GeoJS auto-select)
    - **Center column:** US national headlines (`region_scope = 'usa'`)
    - **Right column:** Global headlines (`region_scope = 'global'`)
  - Each headline links to source article (external) with summary shown inline
  - Database access teaser / member login link — *"USAIPOLITICS Pro" teaser sections live*
- [ ] **Blog post page** — full AI-generated blog article with:
  - Title, date, AI-generated label, tags, related entities
  - Share buttons for all 6 social platforms
  - "Related articles" sidebar
  - Comment section (members only — Phase 5)
- [ ] **About page** — mission, team, methodology, source hierarchy
- [ ] **Ethics & Transparency page** — AI usage disclosure, corrections policy, editorial independence
- [x] **Contact/sponsor page** — *`sponsor.html` rate card + desk emails (contact form still pending)*
- [ ] **Newsletter archive page** — past issues viewable on site
- [ ] **Podcast page** — episode list with embedded audio player, RSS link
- [ ] **Login / Register pages** — for member accounts (free tier at launch)
- [ ] **Member dashboard** — personalized watchlist, saved articles, account settings (Phase 5 feature, stub now)
- [ ] **aipolitician.world landing page** — simple "Coming Soon" with email signup, cross-link to usaipolitics.com
- [x] **Dispatch article pages** — *`/html/<slug>.html` per dispatch with canonical/OG/Twitter meta + sources ledger (not in original spec, shipped instead of blog pages)*

### 2.4 Admin Panel

**Walkthrough:** Your command center. Full control over content, AI settings, and user management.

- [ ] **Dashboard** — quick stats: articles today, subscribers, pending review items
- [ ] **Article manager** — list/search/filter all articles (news + blogs), edit/delete/unpublish
- [ ] **Blog editor** — create/edit blog posts, rich text editor, preview, schedule publish
- [ ] **AI settings panel** — toggle between Claude/OpenAI/Local LLM per task type (admin-configurable)
  - Set which model handles: blog generation, summarization, tagging, podcast scripts
  - API key management
  - Prompt editor with version history
- [ ] **User/subscriber manager** — view all users, change tiers, export list
- [ ] **Newsletter composer** — create/edit HTML email newsletters, preview, send/schedule
- [ ] **Podcast manager** — view generated episodes, approve/edit/delete, regenerate audio
- [ ] **Jobs monitor** — view ingestion/generation job logs, rerun failed jobs
- [ ] **Content review queue** — AI-generated content waiting for optional human review
  - Default: auto-publish (AI generates → stored in DB → auto-published on schedule)
  - Admin can toggle to "review-first" mode for any content type
  - Admin can always edit/delete/unpublish after auto-publish

---

## PHASE 3 — AI Content Pipeline (Python Backend)

### 3.1 Python Worker Environment

**Walkthrough:** Python on the worker VPS handles all AI processing and pushes results to the PHP webserver via HTTPS API.

- [x] Python engine operational — *stdlib-only `cronjob/usaipolitics_engine.py` on cPanel cron + GitHub Actions (not Celery/VPS)*
- [ ] ~~Install Redis + Celery for task queuing~~ — *`run_hourly.sh` + `flock` single-instance instead*
- [x] Core dependencies — *zero-dep stdlib (urllib/ElementTree); no pip needed*
- [x] Build configuration system (`.env` for API keys, model selection, endpoints) — *`load_dotenv` chain: `/etc/usaipolitics/.env` → parent → repo `.env`*
- [ ] Build HTTPS API client module to push processed data to PHP webserver — *n/a: engine writes static files directly*
- [x] Logging framework — *`data/jobs_log.json` (last 200 runs) + stdout cron log*
- [x] Idempotent job runner — *atomic JSON writes, quarantine-on-corrupt manifest, safe reruns; per-run status in `jobs_log.json`*

### 3.2 News Ingestion Pipeline

**Walkthrough:** Fetch news from multiple APIs daily, dedupe, and store raw articles.

- [x] Build **NewsAPI connector** — *implemented, `from=` recency window; inactive until key re-added*
- [x] **Google News RSS + Bing News RSS connectors** — *not in original spec; shipped as primary ingestion incl. Bing apiclick unwrapping*
- [ ] Build **Congress.gov API connector** — fetch AI-related bills, summaries, sponsors, status
- [ ] Build **Federal Register API connector** — AI executive orders, proposed rules, notices
- [ ] Build **OpenStates API connector** — state-level AI legislation
- [ ] Build **GDELT connector** — global AI-politics coverage
- [ ] Build **GovInfo API connector** — official documents and metadata
- [x] Implement deduplication logic (URL-based + title similarity) — *domain/publisher+title keys + slug dedupe in manifest*
- [x] Auto-classify each article into `region_scope`: usa / global / state — *per dispatch record*
- [x] Store raw ingested data with source attribution and canonical URLs — *`sources[]` ledger per dispatch*
- [x] Set up cron schedule: run ingestion 2–3x daily — *exceeded: hourly via crontab + Actions*

### 3.3 AI Processing Pipeline

**Walkthrough:** Take raw articles, generate summaries/tags/entities using AI, push to webserver.

- [x] **Summarizer** — *dispatch summary+implications per story; local LLM→OpenAI→deterministic chain; model attribution shown on each page*
  - Use local LLM for speed/cost on news summaries
  - Use Claude/OpenAI for blog-quality content
  - Always label output as "AI-generated summary" — *"Published autonomously" + `model_attribution` per dispatch*
- [x] **Tagger** — *3–6 tags per dispatch + `state_code`/`category`/`region_scope` classification*
- [ ] **Entity extractor** — identify people, organizations, agencies, bill numbers
- [ ] **Blog generator** — daily blog post pipeline:
  - Select top stories of the day
  - Generate 800–1500 word analysis post using Claude/OpenAI
  - Include source citations and evidence URLs
  - Push to PHP CMS via HTTPS API → auto-publish (or queue for review)
- [ ] **Prompt versioning** — store all prompts in `prompts` table with version numbers — *prompts currently inline in engine*
- [ ] **Caching** — cache summaries/tags so reruns don't cost money
- [x] **Evidence trail** — *every dispatch links `sources[]` URLs; prompt-version half pending*

### 3.4 HTTPS API Endpoints (PHP Side)

**Walkthrough:** Secure API endpoints that the Python workers push processed content to.

- [ ] `POST /api/articles` — receive processed articles from Python pipeline
- [ ] `POST /api/blogs` — receive generated blog posts
- [ ] `POST /api/podcasts` — receive generated podcast data (script + audio URL)
- [ ] `POST /api/newsletters` — receive generated newsletter HTML
- [ ] API authentication via shared secret / API key (stored in `.env` on both sides)
- [ ] Input validation and sanitization on all endpoints
- [ ] Rate limiting on API endpoints

---

## PHASE 4 — Newsletter & Podcast Automation

### 4.1 Newsletter Pipeline

**Walkthrough:** AI compiles the week's top stories into a rich HTML email, sent automatically via your own SMTP.

- [ ] Design HTML email template (responsive, branded, matches site style)
- [ ] Build newsletter sections:
  1. **This Week's Power Shift** (one thesis — AI-generated)
  2. **Policy & Regulation Tracker** (auto-compiled from DB)
  3. **Campaign Tech & Persuasion** (curated + AI summary)
  4. **Disinfo & Platform Enforcement** (auto-compiled)
  5. **Data Center Politics** (auto-compiled)
  6. **Forecast: Next 2–4 Weeks** (AI-generated analysis)
- [ ] Build Python script to compile newsletter from weekly data
- [ ] Build PHP email sender using own SMTP server
- [ ] Set up cron: auto-generate newsletter draft → admin can review in admin panel → auto-send on schedule (e.g., Sunday AM)
- [ ] Track send/open/click metrics (custom tracking pixels or integrate with analytics)
- [ ] Newsletter archive auto-publishes to site

### 4.2 Podcast Pipeline

**Walkthrough:** Fully automated. AI writes the script from articles/blogs → Kokoro TTS generates audio → auto-publish with RSS.

- [ ] Build **script generator**: Python takes top articles + blog → sends to Claude/OpenAI → generates 15–20 min podcast script
  - Structure: intro (with AI disclaimer in first minute) → 3–4 segments → outro
  - Mark **30-second to 1-minute "teaser sections"** in the script for social media clips
- [ ] Build **TTS pipeline**: feed script to Kokoro (or newer local TTS model) on VPS
  - Generate full episode audio (MP3)
  - Generate separate teaser clips from marked sections
- [ ] Build **podcast publisher**:
  - Save audio files to web server (served directly)
  - Generate/update RSS feed XML after each episode
  - Create episode entry in DB (title, description, audio URL, duration, script)
  - Push episode data to PHP CMS via HTTPS API
- [ ] Add **intro/outro** audio (optional music bed or clean transition sounds)
- [ ] Submit RSS feed to: Apple Podcasts, Spotify, Google Podcasts, YouTube Podcasts
- [ ] Set up cron: generate 2 episodes per week automatically
  - Episode A: 15–20 min weekly briefing
  - Episode B: 15–20 min deep dive on one topic

---

## PHASE 5 — Engagement & Community Features

### 5.1 User Registration & Membership System

**Walkthrough:** Free beta accounts with clear upgrade path. Build the audience before monetizing.

- [ ] Build registration/login system (email + password, secure hashing)
- [ ] Email verification flow
- [ ] Password reset flow
- [ ] User profile page (display name, bio, interests/topics)
- [ ] Membership tiers in DB (free / general / pro) — all free at launch
- [ ] "Coming Soon" badges on gated features (database deep search, pro insights)
- [ ] Member-only areas clearly marked but teased to non-members

### 5.2 Community Features (Beta Priority)
- [ ] **Comments system** — on blog posts and podcast episodes (members only)
- [ ] **Upvoting/reactions** on comments
- [ ] **Member profiles** — public profile showing activity, interests
- [ ] **Discussion threads** — standalone discussion topics (not tied to specific article)
- [ ] **Polls** — weekly polls on AI policy topics (drives engagement + generates content ideas)

### 5.3 Personalization (Beta Priority)
- [ ] **"My Watchlist"** — users save specific bills, topics, states to follow
- [ ] **Custom topic alerts** — email notification when new article matches user's interests
- [ ] **Personalized daily digest** — email with articles matching user's watchlist (optional)
- [ ] **Reading history** — track what user has read, highlight new content

### 5.4 Live Events (Beta Priority)
- [ ] Plan and schedule first **X/Twitter Space** (weekly or biweekly)
- [ ] Plan and schedule **LinkedIn Live** sessions
- [ ] Plan and schedule **YouTube Live** Q&As
- [ ] Create event calendar page on site
- [ ] Post-event: auto-generate recap article from transcript

---

## PHASE 6 — Social Media Automation

### 6.1 Content-to-Social Pipeline

**Walkthrough:** Blog publishes → AI generates platform-specific posts → Buffer/Make.com schedules them.

- [ ] Build Python script that monitors new blog/article publications
- [ ] **For each new blog post**, AI generates:
  - LinkedIn post (professional tone, 1–2 paragraph summary + link)
  - X/Twitter post (punchy hook + link, under 280 chars)
  - Threads post (conversational, link in bio reference)
  - Instagram caption (visual-friendly, hashtags)
  - TikTok caption (for later video phase, text teaser now)
  - YouTube community post (if applicable)
- [ ] Push generated posts to Buffer or Make.com via API for scheduled posting
- [ ] Social posting schedule: stagger across platforms throughout the day
- [ ] **Podcast teaser clips** → auto-post the 30s–1min audio/video teasers to TikTok, Instagram Reels, YouTube Shorts, X

### 6.2 Recurring Social Series Templates
- [ ] **"This is legally wild"** — state/federal clash, new bill, court action
- [ ] **"The Deepfake of the week"** — breakdown + detection + why it matters
- [ ] **"AI ad teardown"** — technique, audience, risk analysis
- [ ] **"30 seconds of context"** — one chart, one quote, one takeaway
- [ ] **"The backlash meter"** — jobs, bias, energy, privacy sentiment tracking
- [ ] Hook-first format: hook in 1.5s → 1 claim → 2 receipts → 1 implication → share prompt

### 6.3 Video Content (Later Phase)
- [ ] Build text-on-video generation pipeline
- [ ] Integrate Kling or WAN video generators for lip-synced AI host
- [ ] Auto-generate short-form video from podcast teaser scripts
- [ ] Post to TikTok, Instagram Reels, YouTube Shorts

---

## PHASE 7 — Database Product & Paid Tiers

### 7.1 Searchable Database (The Moat)

**Walkthrough:** After a few weeks of data accumulation, open the database to members with tiered access.

- [ ] Deploy search engine (Meilisearch or PostgreSQL full-text search to start)
- [ ] Build database search UI:
  - Search by keyword, tag, entity, date range, region, state
  - Filter by article type (news/blog/bill/executive order)
  - Timeline view for legislation tracking
- [ ] **General tier** — database access + links to source articles
- [ ] **Pro tier** — everything in General + deep-dive insights, think-tank-style analysis, consulting-grade briefings
- [ ] Build policy tracker pages:
  - **Federal AI Bills Tracker** (status, sponsors, summary, timeline)
  - **State AI Legislation Tracker** (powered by OpenStates)
  - **Executive Orders & Agency Actions** tracker

### 7.2 Paid Tier Activation
- [ ] Integrate payment system (Stripe recommended)
- [ ] Implement paywall logic in PHP CMS:
  - Free: daily news columns + limited blog access + podcast
  - General ($8–12/mo): full blog + database search + article links + full newsletter
  - Pro ($29–79/mo): all General + deep dives + insider analysis + consulting insights
- [ ] Build upgrade/downgrade flow in member dashboard
- [ ] Build billing management page (Stripe customer portal)

### 7.3 Advisory Product (Later Phase)
- [ ] Package "Campaign AI Risk Kit" (fixed-fee product)
- [ ] Package "Monthly Policy Intelligence Retainer" ($500–$2,500/mo)
- [ ] Create advisory services sales page
- [ ] Begin outreach to campaigns, political consultants, PACs, orgs

---

## PHASE 8 — Scale, Election Sprint & Beyond

### 8.1 2026 Election Sprint
- [ ] Launch **"AI Election Incidents Tracker"** — real-time database
- [ ] Publish weekly **"Narrative Shift Report"**
- [ ] Increase podcast to 3x/week during election season
- [ ] Daily newsletter during final 4 weeks before election
- [ ] Rapid-response social clips for breaking incidents
- [ ] Collaborate with election integrity orgs for co-branded content

### 8.2 Media & Partnerships
- [ ] Pitch op-eds to major outlets
- [ ] Offer free AI election risk briefings to journalists
- [ ] Partner with fact-checking organizations
- [ ] Pursue speaking slots at political tech conferences
- [ ] Build media kit with audience stats for sponsors

### 8.3 aipolitician.world Expansion
- [ ] Build full site pulling from shared DB with `region_scope = 'global'`
- [ ] Separate homepage, newsletter, and branding
- [ ] Cross-promote between US and World sites

### 8.4 Post-Midterms Consolidation
- [ ] Publish comprehensive "AI & the 2026 Midterms" report
- [ ] Evaluate exit options: acquisition vs sustainable operation
- [ ] Plan 2028 presidential election cycle strategy
- [ ] Build API access tier for institutional subscribers

---

## Ongoing / Cross-Cutting Tasks

### Editorial Discipline
- [x] Enforce **"two-lens rule"** (benefits + risks) on every story — *in synthesis system prompt*
- [ ] Steelman opposing interpretations in deep dives
- [ ] Maintain and publish corrections log
- [ ] Weekly editorial review (even with 2-person team)
- [x] **AI Disclaimer** on every page and in first minute of every podcast — *page footer done; podcast n/a*

### Technical Operations
- [x] Monitor ingestion/generation jobs daily; fix failures within 24 hours — *`jobs_log.json` + `--status`; failure alerting still pending*
- [x] Keep API keys rotated and secure (`.env` only, never in Git) — *`.gitignore` hardened; login md + backups excluded*
- [ ] Maintain prompt versioning and audit trail
- [x] Daily backup of PostgreSQL database — *`backup_all.py` mirrors site+data (files, not Postgres)*
- [ ] Weekly backup of subscriber/member list
- [ ] Monitor VPS resource usage (CPU, RAM, disk) — especially during TTS generation

### Growth Metrics to Track
- [ ] Email subscribers (free + paid)
- [ ] Newsletter open rate + click rate
- [ ] Podcast downloads per episode
- [ ] Social media followers + engagement rate per platform
- [ ] Site traffic (unique visitors, page views, time on site, return rate)
- [ ] Paid conversion rate (free → general → pro)
- [ ] Advisory revenue pipeline

### Competitor Intelligence (Weekly Loop)
- [ ] Monitor: Axios AI+, Tech Policy Press, Politico Pro tech, Nextgov/FedScoop
- [ ] Track research: CSET, Brookings, Brennan Center, AI Now Institute
- [ ] Log: what they cover, what they miss, emerging language frames
- [ ] Publish: "3 Undercovered Moves This Week" (differentiation wedge)
