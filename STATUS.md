# STATUS — Work Completed & Outstanding
*Last updated: Dec 8, 2026 (GitHub migration + state-coverage engine upgrade)*

## ✅ DONE — Dec 8, 2026 session (GitHub + state coverage)

### GitHub migration
- [x] Repo created & pushed: **github.com/c1t1zen1/USAI_Politics** (public; Pages publishes repo root via `deploy.yml`)
- [x] `.gitignore` **bug fixed**: inline `#` comments silently broke rules — `backup/` (credential backups + `subscribers.csv`) and `usaipolitics_login.md` were almost committed. Now on standalone lines; secrets verified absent from history
- [x] **Live snapshot pulled into repo**: cPanel manifest (100 dispatches, Dec 4–8) + all 100 article pages downloaded — Pages now has full parity with the live site
- [x] **SEO regression fixed**: `generate_new_index.py` was missing the entire SEO head (canonical, OG/Twitter, JSON-LD, icons) — restored from live markup + regenerated `index.html`; Pages deploys no longer strip it
- [x] `.github/workflows/engine.yml` — **hourly topic cycle** (`:07`) + **3-hourly least-covered state sweep** (`:23`, 8 states) that commits fresh `manifest.json`/`html/`/`feed.xml`/`sitemap.xml`/`data/` back to `main`, which triggers Pages deploy — **verified end-to-end in CI** (`chore(engine): autonomous dispatches`)
- [x] **GitHub Pages live**: `c1t1zen1.github.io/USAI_Politics` (gh-pages branch, legacy build) — `deploy.yml` needed `permissions: contents: write` (first run 403'd); Pages enabled via API; index + manifest (101 dispatches) + feed all serve 200
- [x] **Relative-path fix for project URL**: all `href="/..."`/`fetch("/...")` in generator + engine article template + 106 `html/` pages → relative (`html/`, `../`) — absolute paths 404 under the `/USAI_Politics/` project path
- [x] `ToDo.md` + `USAIPOLITICS_MASTER_ROADMAP.md` checkboxes synced to reality

### Engine upgrades (state coverage was the complaint)
- [x] `--states-sweep --max-states N`: iterates the N least-covered states, each with a 4-angle query ladder (primary → adjacent → `ai_focus` from `states.json` → generic)
- [x] **Least-covered rotation**: `state_capitol_watch` now picks the state with the stalest wire (was: fixed alphabetical pointer) — never-covered states go first
- [x] **Headline dedupe**: normalized-title check before + after synthesis — kills the duplicate-story reposts the live manifest had (e.g. same Slotkin/Altman titles ×3)
- [x] **Topical gate**: sources ranked on-topic-first; a run aborts (`ABORTED_OFF_TOPIC` + `BAD/` record) when no source mentions AI terms — caught live in testing (an off-topic housing story was leading the AK wire)
- [x] Manifest cap 100 → **300** (~12 days) so states accumulate cards
- [x] **`feed.xml` RSS 2.0** generated on every publish (`--build-feed` flag); `<link rel="alternate">` in regenerated `index.html`; `deploy.py` uploads it
- [x] `run_hourly.sh`: optional `USAIPOLITICS_SWEEP_MAX` (default 2) sweep after each cPanel cycle
- [x] Verified locally: dry-run + real sweep published a topical AK dispatch; sitemap 103 URLs; feed 30 items; `test_recency_gate.py` all passing

## ⬜ OUTSTANDING — updated

### Needs you (tokens / decisions)
- [ ] **Add repo secrets** for Actions runs: `OPENAI_API_KEY` (+ optionally `NEWSAPI_KEY`) at github.com/c1t1zen1/USAI_Politics/settings/secrets/actions — without them Actions uses the deterministic fallback (works, but shallow summaries)
- [ ] **Decide canonical host**: Pages is live at the project URL; `usaipolitics.com` still serves cPanel (which runs its own hourly cron writing the *cPanel* manifest — the two engines now publish independently and will diverge). Options: point DNS at Pages (free hosting, Actions-driven) or keep cPanel canonical
- [ ] **OpenAI API key** — still 401s on the server; local `.env` blank (same as before)
- [ ] **Google Search Console** — verify + submit sitemap
- [ ] **`subscribe-simple.php` won't run on Pages** (static host, no PHP) — the signup form silently fails there. Options: keep cPanel as canonical for the form, or switch to Formspree/Beehiiv embed
- [ ] **Move credentials above the web root** — unchanged from before

### Blueprint gaps (next build targets, in leverage order)
- [ ] **AI Politics Incident Tracker** (Priority Asset #1 — the SEO moat): persistent `incidents.json` + filterable page; engine already produces incident-adjacent dispatches
- [ ] **Politicians on AI Database** (Asset #2): statements/positions/votes per official
- [ ] **Gov primary sources**: Congress.gov, Federal Register, GovInfo, OpenStates connectors (free keys — the trust upgrade)
- [ ] **Trust pages**: About / Methodology / Ethics / Corrections (Phase 0 requirement)
- [ ] **Newsletter** pipeline (weekly digest from manifest) — capture exists, sending doesn't
- [ ] `aipolitician.world` coming-soon page
- [ ] Entity extraction, prompt versioning, failure alerts (email/webhook)
- [ ] Social clips + podcast pipelines (Phase 2+ per blueprint)

---

*Previous STATUS sections (Nov 29 and earlier) below.*

## ✅ DONE (historical)

### Homepage UX (Nov 29 session)
- [x] Map dissolve blur now driven by actual overlap of the floating news layer over the sticky hero — starts at **50% coverage** on desktop, **75% on mobile (≤1024px)**, fully dissolved at 100% (was: any scroll > 0px)
- [x] Card streams are continuous: removed the 5-card caps — local column shows selected state first, then an "Earlier Coverage — All State Wires" archive divider + every other state dispatch; national & global render all matching dispatches; idle ticker no longer evicts older cards (dedupe by `data-id`)
- [x] Live manifest refresh every 5 min — newly published dispatches slide in on top, all older cards stay put
- [x] Date+time stamps (`Oct 12, 2026 • 03:00 UTC` in `<time datetime>`) on every card headline + exec-wire row
- [x] `index.html` regenerated via `generate_new_index.py`; verified with `test_harness.js` (Node DOM stub — 41 dispatches, no dup ids)

### Backups
- [x] Full backup **before** any changes — remote mirror + local zip (`backup/…-20261011-042416`)
- [x] Second full backup after SEO deploy (`backup/…-20261011-050135` — 54 files, 0 errors)
- [x] Pre-deploy rollback points: `pre-deploy-…-042936`, `-044225`, `-050257`

### Security hardening
- [x] `.htaccess` rebuilt: HTTPS 301, `Options -Indexes`, `BAD/`+`backup/`+`cronjob/` return 404
- [x] Deny list covers `.py .sh .md .csv .log .lock .bak .sql .ini .env .git*` + internal state JSON
- [x] Headers: CSP, HSTS, Permissions-Policy, nosniff, X-Frame-Options, Referrer-Policy
- [x] Engine XSS fixes: all rendered values HTML-escaped, source URLs scheme-validated, fields sanitized + length-capped
- [x] `subscribe-simple.php`: CSV formula-injection neutralized, validation, honeypot, per-IP 60 s rate limit (**429 verified live**), CORS restricted to own origin
- [x] Server strays deleted (backed up first): `htaccess`, `subscribe.php`, `index_old.html`
- [x] `public_html/.env` permissions → `600` (owner-only)
- [x] Live-verified: sensitive paths 403/404, HTTPS enforced (apex + www), throttle file web-denied

### Search optimization (news coverage)
- [x] Topic matrix **26 → 47 families** (+6 states OH/IL/WA/MD/UT/TN, +5 national, +4 cultural, +4 global)
- [x] `state_capitol_watch` sweeps all **50 states + DC** via persistent rotation pointer
- [x] Umbrella fallback queries + 7-day recency window; `GLOBAL` scope bug fixed

### Content integrity — stale-news gate (Oct 12 UTC session)
- [x] **Root cause found & fixed live**: a 2002 CNET story ("FTC, DOJ reverse merger review plans") was published as current news — Bing's `when:7d` operator proved unreliable and the engine had **no hard date validation** of source `pubDate`s
- [x] **Hard recency gate** in engine: source dates parsed (RFC 822 + ISO 8601); sources older than `USAIPOLITICS_MAX_SOURCE_AGE_DAYS` (default 7) dropped; undated sources kept but **demoted** (can never lead a dispatch); NewsAPI queries now use a `from=` window
- [x] **Bing apiclick redirect unwrap**: engine now extracts the real destination URL + publisher domain from `bing.com/news/apiclick` wrappers instead of trusting them (fixes dedup keys too — all wrapped items previously collapsed under one "News Wire" key)
- [x] Deterministic synthesis now ranks fresh-dated sources first, so dispatch titles come from dated articles
- [x] Regression tests: `test_recency_gate.py` (offline, stdlib-only, all passing)
- [x] Deployed live via `deploy.py --fresh-manifest` (42 dispatches preserved, engine + shell re-uploaded)

### Editorial purge tooling
- [x] New: **`purge_dispatch.py`** — `--slug <slug>[,<slug2>] [--dry-run]` removes dispatch(es) from the LIVE manifest, deletes their `html/` pages, rebuilds + re-uploads `sitemap.xml`; everything removed is mirrored to `backup/webserver/purge-<ts>/` for zero-loss rollback; also snapshots server `cron.log` / `jobs_log.json` into the backup for verification
- [x] Stale 2002 FTC/DOJ dispatch purged live: manifest 42 → 41, article 404 (verified), sitemap clean (verified) — rollback mirror: `backup/webserver/purge-20261011-203908`

### Local cleanup
- [x] Verification scratch files (`server_cron.log`, `server_jobs_log.json`, `live_manifest.json`, `live_sitemap.xml`) moved to `backup/scratch-20261011-*/` (workspace root clean)

### SEO / discoverability
- [x] Brand assets generated: `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-192/512.png`, `og-image.png` (1200×630)
- [x] Homepage head: canonical, `og:url`/`og:image`, Twitter card, robots meta, keywords, theme-color, webmanifest, **JSON-LD** (Organization + WebSite)
- [x] `robots.txt` + `sitemap.xml` — engine **auto-rebuilds the sitemap after every publish** (`--build-sitemap` flag for manual runs)
- [x] Article template: canonical, `og:url`, `og:image`, `twitter:card` (verified on live dispatches)

### Continuous running / resilience
- [x] `run_hourly.sh`: **`flock` single-instance lock** — overlapping cycles can never race on `manifest.json`
- [x] Corrupt `manifest.json` → **quarantined to `BAD/`** instead of silently resetting the portal (tested)
- [x] `BAD/` retention capped at newest 50 records (no unbounded disk growth)
- [x] Missing/corrupt `state-rotation.json` **self-heals** from `states.json` (tested)
- [x] Atomic JSON writes (`.tmp` + `os.replace`); deploy uses `--fresh-manifest` merge (zero prod rollback) + size-skip
- [x] **Cron verified end-to-end**: 12:00 & 13:00 UTC cycles ran the new engine (lock active) and published
- [x] Continuous operation proven: publishing every hour through 17:00 UTC — **32 dispatches, 16 states covered**

### Docs
- [x] `HOW_TO.md` updated: repo map, engine flags, deploy set, cron diagnosis, resilience notes, troubleshooting matrix

---

## ⬜ OUTSTANDING

### Needs you (tokens / decisions)
- [ ] **OpenAI API key** — the key on the server 401s, and the **local `.env` has `OPENAI_API_KEY=` blank too** (as is `NEWSAPI_KEY=`). Paste a valid key and it can be written to both the local `.env` and the server `public_html/.env` (FTP). Until then the engine uses the deterministic fallback for synthesis.
- [ ] **Google Search Console** — add your verification meta tag, then submit `https://usaipolitics.com/sitemap.xml`. Everything else is crawler-ready.
- [ ] **Move credentials above the web root** — `usaipolitics_login.md` / `usAIpolitics.txt` are `.htaccess`-denied, but ideally live outside `public_html`. FTP is chrooted to the web root → use **cPanel File Manager**.
- [ ] **Worth a manual editorial sweep** of the live feed (https://usaipolitics.com) — the recency gate now blocks the stale-article vector, but only one bad dispatch was confirmed & purged; a human skim of the remaining 40 dispatches is cheap insurance.

### Recommended (small)
- [ ] External uptime monitor (e.g., UptimeRobot) on `https://usaipolitics.com/manifest.json` — alert if `generated_at` stalls > 2 h
- [ ] Low priority: `data/cron.log` grows slowly (~400 KB/yr); rotate via cPanel if it ever matters

### Strategic (from `ToDo.md` master plan)
- [ ] Phase 2+: custom CMS/PostgreSQL, newsletter + podcast pipelines, social automation, membership tiers, database product
- [ ] `aipolitician.world` landing page (parked for now)

> **Note:** one test notification email was sent to `news@usaipolitics.com` during the live rate-limit verification; the test subscriber row was removed from `subscribers.csv` (3 real rows preserved).
