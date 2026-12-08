# STATUS — Work Completed & Outstanding
*Last updated: Nov 29, 2026 (homepage: dissolve timing, continuous card streams, card timestamps)*

## ✅ DONE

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
