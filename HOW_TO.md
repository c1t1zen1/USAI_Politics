# HOW TO — USAIPOLITICS.COM Operations Guide (for AI Agents)

> **Audience:** future AI agents (and humans) maintaining **usaipolitics.com**.
> This guide is the single source of truth for working on the project **locally**
> and **live on the webserver** (RackNerd shared hosting / cPanel).
> Read it end-to-end before making changes. When in doubt, back up first.

---

## Table of Contents

1. [System at a glance](#1-system-at-a-glance)
2. [Repository map](#2-repository-map)
3. [Local development workflow](#3-local-development-workflow)
4. [The autonomous engine](#4-the-autonomous-engine)
5. [Secrets & `.env` handling](#5-secrets--env-handling)
6. [Deploying to the live server (FTPS)](#6-deploying-to-the-live-server-ftps)
7. [cPanel access (RackNerd)](#7-cpanel-access-racknerd)
8. [Server-side scheduling (cron)](#8-server-side-scheduling-cron)
9. [Verifying a live cycle](#9-verifying-a-live-cycle)
10. [Troubleshooting matrix](#10-troubleshooting-matrix)
11. [Rules of operation (do / don't)](#11-rules-of-operation-do--dont)
12. [Quick command reference](#12-quick-command-reference)

---

## 1. System at a glance

USAIPOLITICS.COM is a **static site** whose homepage (`index.html`) fetches
`/manifest.json` at runtime. A **stdlib-only Python engine** runs on the server
every hour, discovers news, enforces a **≥ 2 independent source** gate, renders a
standalone article into `html/`, and atomically updates `manifest.json`. No page
rebuild is needed per cycle — the frontend reflects new dispatches on refresh.

| Layer | Technology | Where it runs |
|---|---|---|
| Frontend shell | Vanilla HTML/CSS/JS | `public_html/index.html` (server) |
| Data contract | `manifest.json` | `public_html/manifest.json` (server) |
| Article pages | Static HTML | `public_html/html/*.html` (server) |
| Engine | Python 3 (stdlib only) | `public_html/cronjob/usaipolitics_engine.py` (server) |
| Scheduler | cPanel Cron | `0 * * * *` hourly |
| Deploy | FTPS (`deploy.py`) | Local → server |
| Host | RackNerd shared hosting (cPanel) | `fiber17-r.iaasdns.com` |

**Two environments, one repo:**

- **Local** (`d:\USAI_Politics` on Windows) — edit code, run the engine, preview.
- **Live** (`/home/usaipoli/public_html` on the server) — served to the public.

---

## 2. Repository map

```
USAI_Politics/
├─ index.html                 # Homepage shell (fetches manifest.json at runtime)
├─ manifest.json              # Authoritative dispatch ledger (engine writes this)
├─ sponsor.html               # Sponsor rate card / inquiry page
├─ subscribe-simple.php       # Newsletter signup endpoint (hardened)
├─ .htaccess                  # Hardening: HTTPS 301, no dir indexes, BAD//cronjob/backup/ hidden (404),
│                             # .env/.py/.sh/.md/.csv/logs denied, CSP + HSTS + Permissions-Policy headers
├─ .env                       # LOCAL secrets (gitignored) — never commit
├─ .env.example               # Template for .env
├─ deploy.py                  # FTPS deploy utility (reads usaipolitics_login.md)
├─ usaipolitics_login.md      # FTPS credentials + agent rules (gitignored)
├─ data/
│   ├─ topic-cycle.json       # 47-family topic matrix + fallback_queries pool (engine input)
│   ├─ state-rotation.json    # 51-state rotation pointer (state_capitol_watch family)
│   ├─ states.json            # 50 states + DC mapping
│   ├─ search-history.json    # Novelty ledger (engine writes)
│   └─ jobs_log.json          # Run history (engine writes)
├─ html/                      # Generated article pages ([slug]-[ts].html)
├─ BAD/                       # Quarantined under-sourced runs (audit)
├─ cronjob/
│   ├─ usaipolitics_engine.py # The engine (stdlib only)
│   ├─ run_hourly.sh          # Linux/cron runner (auto-detects Python)
│   ├─ run_hourly.bat         # Windows Task Scheduler runner
│   ├─ usaipolitics.service   # systemd unit (VPS option)
│   └─ usaipolitics.timer     # systemd timer (VPS option)
├─ backup/webserver/          # Pre-deploy mirrors (auto-created by deploy.py)
├─ README.md                  # Project overview
├─ DEPLOY.md                  # Deployment runbook (VPS-oriented)
└─ HOW_TO.md                  # ← this file
```

> **Generated vs. source:** `manifest.json`, `html/*.html`, `data/jobs_log.json`
> and `data/search-history.json` are **engine outputs**. Edit them only
> deliberately (e.g. purging bad dispatches), and re-deploy afterwards.

---

## 3. Local development workflow

**Prerequisites:** Python 3.10+ (3.13 recommended), Git. No `pip install` needed —
the engine is stdlib-only.

### 3.1 Run the engine locally

```powershell
# From the repo root (d:\USAI_Politics)
python cronjob\usaipolitics_engine.py --run-once      # one full cycle (publishes)
python cronjob\usaipolitics_engine.py --dry-run       # search + verify, no publish
python cronjob\usaipolitics_engine.py --status        # print last 10 job runs
python cronjob\usaipolitics_engine.py --force-topic congressional_ai_bills
```

### 3.2 Preview the site locally

```powershell
python -m http.server 8000
# open http://localhost:8000
```

The homepage reads `manifest.json` at runtime, so a refresh shows new dispatches.

### 3.3 Typical edit → verify loop

1. Edit code (engine, `index.html`, `deploy.py`, etc.).
2. Run `python cronjob\usaipolitics_engine.py --dry-run` to sanity-check the engine.
3. Run `python cronjob\usaipolitics_engine.py --run-once` to generate a dispatch.
4. Preview with `python -m http.server 8000`.
5. Deploy (see [§6](#6-deploying-to-the-live-server-ftps)).

---

## 4. The autonomous engine

`cronjob/usaipolitics_engine.py` — **stdlib only**, no dependencies.

**Cycle logic (`run_cycle`):**

1. Pick the next topic from `data/topic-cycle.json` (LRU via `search-history.json`).
   The `state_capitol_watch` family rotates through all 50 states + DC using
   the persistent pointer in `data/state-rotation.json` (advances each run).
2. Discover sources (Google News RSS + Bing News RSS, both with a 7-day recency
   window; NewsAPI if `NEWSAPI_KEY` is set). If under-sourced, escalate: run the
   topic's `adjacent_query`, then up to 2 umbrella queries from the top-level
   `fallback_queries` pool in `data/topic-cycle.json`.
3. **Verification gate:** require `USAIPOLITICS_MIN_SOURCES` (default **2**) unique
   domains. Under-sourced runs are quarantined in `BAD/` and the portal is left
   unchanged.
4. Synthesize via the **dual-inference chain**: local LLM
   (`USAIPOLITICS_LOCAL_LLM_URL`) → cloud fallback (`OPENAI_API_KEY`) →
   **Deterministic Multi-Source Engine** (always available, no keys required).
5. Render a standalone article to `html/<slug>-<timestamp>.html`.
6. Atomically update `manifest.json` (prepend dispatch, dedupe by slug, cap 100).
7. Record `data/search-history.json` and `data/jobs_log.json`.

**CLI flags:**

| Flag | Effect |
|---|---|
| `--run-once` | Execute one cycle immediately (used by cron). |
| `--dry-run` | Search + verify only; never publishes. |
| `--force-topic <id>` | Force a specific topic family. |
| `--status` | Print the last 10 job runs as JSON. |

**Exit codes:** `0` = success, `1` = cycle failed/under-sourced.

> The deterministic fallback means the engine **works with zero API keys** — it
> simply attributes dispatches to the "Deterministic Multi-Source Engine".

> **Render security:** every value interpolated into article HTML is HTML-escaped,
> source URLs are scheme-validated (http/https only), and all LLM/feed fields are
> sanitized, validated, and length-capped before manifest insertion. Global topics
> use `state_code: "GLOBAL"` / `region_scope: "global"`.

> **Resilience:** a corrupt `manifest.json` is quarantined to `BAD/` (as
> `manifest-corrupt-<ts>.json`) instead of silently resetting the portal; `BAD/`
> retention keeps only the 50 newest quarantine records; a missing/corrupt
> `data/state-rotation.json` self-heals from `states.json`.

---

## 5. Secrets & `.env` handling

The engine loads secrets in this order (real env vars always win):

1. `/etc/usaipolitics/.env` — VPS convention (not writable on shared hosting).
2. `BASE_DIR/../.env` — the **home directory** (e.g. `/home/usaipoli/.env`).
3. `BASE_DIR/.env` — the **web root** (`public_html/.env`).

On RackNerd shared hosting, FTPS is **chrooted to the web root**, so the practical
location is **`public_html/.env`**, which `.htaccess` denies (verified: requesting
`https://usaipolitics.com/.env` returns **HTTP 403**).

**Key variables** (see `.env.example`):

```
NEWSAPI_KEY=
OPENAI_API_KEY=
USAIPOLITICS_LOCAL_LLM_URL=http://127.0.0.1:11434/v1/chat/completions
USAIPOLITICS_LOCAL_MODEL=llama3
USAIPOLITICS_FALLBACK_URL=https://api.openai.com/v1/chat/completions
USAIPOLITICS_FALLBACK_MODEL=gpt-4o-mini
USAIPOLITICS_MIN_SOURCES=2
```

**Rules:**

- `.env` is **gitignored** — never commit it.
- Deploy it explicitly with `python deploy.py --with-env` (see [§6](#6-deploying-to-the-live-server-ftps)).
- After any `.env` change, **re-verify** `https://usaipolitics.com/.env` returns 403.

---

## 6. Deploying to the live server (FTPS)

`deploy.py` uploads the site shell, data contracts, article pages and the engine
to the web root. Credentials are parsed at runtime from `usaipolitics_login.md`.

```powershell
python deploy.py --dry-run          # list what WOULD be uploaded (no changes)
python deploy.py                    # upload (backs up each remote file first)
python deploy.py --with-env         # ALSO upload .env (secrets)
python deploy.py --fresh-manifest   # download live manifest.json first and merge
                                     # local-only dispatches on top (never rolls back prod)
```

**What gets uploaded** (`UPLOAD_FILES` + `UPLOAD_DIRS` in `deploy.py`):

- `index.html`, `manifest.json`, `.htaccess`, `sponsor.html`, `subscribe-simple.php`
- `data/states.json`, `data/topic-cycle.json`, `data/state-rotation.json`
- `cronjob/usaipolitics_engine.py`, `cronjob/run_hourly.sh`,
  `cronjob/usaipolitics.service`, `cronjob/usaipolitics.timer`
- everything under `html/` (recursive; files whose remote size is unchanged are skipped)

**Never uploaded:** `.env` (unless `--with-env`), `usaipolitics_login.md`,
`usAIpolitics.txt`, `jobs_log.json`, `search-history.json` (see `EXCLUDE`).

**Backups:** every overwritten remote file is mirrored to
`backup/webserver/pre-deploy-<timestamp>/` before upload. To roll back, restore the
file locally from that mirror and re-run `deploy.py`.

**Cleanup:** deploy.py also deletes stray legacy files listed in `CLEANUP_REMOTE`
(currently `htaccess`, `subscribe.php`, `index_old.html`) after mirroring them
into the pre-deploy backup. Edit the list in `deploy.py` if strays reappear.

> **Adding a new file to the deploy set:** edit `UPLOAD_FILES` (or `UPLOAD_DIRS`)
> in `deploy.py`, then run `python deploy.py --dry-run` to confirm it appears.

**FTPS connection facts** (from `usaipolitics_login.md`):

| Setting | Value |
|---|---|
| Host | `fiber17-r.iaasdns.com` |
| Port | `21` (explicit FTPS / TLS) |
| User | `agent@usaipolitics.com` |
| Root | `/` = `public_html` (chrooted) |
| Client | Python `ftplib.FTP_TLS` + `prot_p()` + passive |

---

## 7. cPanel access (RackNerd)

The site is on **RackNerd shared hosting** with cPanel.

**Login path:**

1. Go to **`https://my.racknerd.com`** and sign in.
2. Open the **usaipolitics.com** service (product id `539091`).
3. Click **"Log in to cPanel"** (WHMCS SSO). The SSO URL looks like:
   `https://my.racknerd.com/clientarea.php?action=productdetails&id=539091&dosinglesignon=1`
4. You land in cPanel at `https://fiber17-r.iaasdns.com:2083/cpsess<token>/...`.

**cPanel facts:**

| Item | Value |
|---|---|
| cPanel user | `usaipoli` |
| Home directory | `/home/usaipoli` |
| Web root | `/home/usaipoli/public_html` |
| Shell / Terminal | **DISABLED** on this account |
| File Manager | Hides dotfiles by default — enable **Settings → Show Hidden Files** |

**Useful cPanel tools:**

- **File Manager** — browse `/home/usaipoli`; create/edit/delete files. Note: the
  code **editor opens in a new tab** (not scriptable by browser automation).
- **Cron Jobs** — add/edit/delete the hourly job (see [§8](#8-server-side-scheduling-cron)).
- **Terminal** — present but returns *"Shell access is not enabled"*; do not rely on it.

> **Automation tip:** cPanel's "Add New Cron Job" form is easiest to drive by
> setting field values directly via JavaScript (`#minute`, `#hour`, `#day`,
> `#month`, `#weekday`, `#command`) and calling `document.getElementById('add_new_cron').click()`.
> Deleting a job: click `#lnkDelete_<n>` then `#delete_line_<n>`. Row IDs
> (`info_row_<n>`) **re-index after each change** — always re-query before acting.

---

## 8. Server-side scheduling (cron)

The live scheduler is a **cPanel cron job**:

```
0 * * * * /bin/bash /home/usaipoli/public_html/cronjob/run_hourly.sh >> /home/usaipoli/public_html/data/cron.log 2>&1
```

- **Minute** `0`, **Hour** `*`, **Day** `*`, **Month** `*`, **Weekday** `*` (hourly).
- Output is appended to `data/cron.log` (denied by `.htaccess`, so not web-readable).

**`run_hourly.sh` responsibilities:**

1. Resolves `ROOT_DIR` and exports `PYTHONPATH` / `USAIPOLITICS_PORTAL_DIR`.
2. Sources secrets from `/etc/usaipolitics/.env` **or** `public_html/.env`.
3. **Auto-detects the Python interpreter** (see below).
4. Runs `usaipolitics_engine.py --run-once`.
5. **Locks against overlapping cycles** (`flock` on `data/engine.lock`, skipped
   gracefully if `flock` is unavailable) so two engine runs can never race on
   `manifest.json`.

### 8.1 CRITICAL: the Python interpreter path

**There is NO `/usr/bin/python3` on this host.** Python 3 lives under `/opt/alt`:

```
/opt/alt/python313/bin/python3   ← newest
/opt/alt/python312/bin/python3
/opt/alt/python311/bin/python3
/opt/alt/python310/bin/python3
/opt/alt/python39/bin/python3
```

`run_hourly.sh` already probes `/usr/bin`, `/usr/local/bin` and the `/opt/alt`
paths above, so no change is normally needed. If you must pin one explicitly, set
`PYTHON_BIN` in the cron command, e.g.:

```
0 * * * * PYTHON_BIN=/opt/alt/python313/bin/python3 /bin/bash /home/usaipoli/public_html/cronjob/run_hourly.sh >> /home/usaipoli/public_html/data/cron.log 2>&1
```

> **Diagnosing the interpreter:** add a temporary every-minute cron that runs a
> locator script writing to a **`.txt`** file (`.txt` is web-readable; `.log` is
> not), fetch it with `curl`, then delete the temp cron. See [§9](#9-verifying-a-live-cycle).

### 8.2 VPS alternative (not used on RackNerd)

On a VPS with systemd, use `cronjob/usaipolitics.service` + `usaipolitics.timer`
(see `DEPLOY.md`). On Windows, use `cronjob/run_hourly.bat` with Task Scheduler.

---

## 9. Verifying a live cycle

Because the hourly job only fires once an hour, verify with a **temporary
every-minute cron** when you need immediate feedback:

1. **Add a temp cron** (cPanel → Cron Jobs) that logs to a web-readable `.txt`:
   ```
   * * * * * /bin/bash /home/usaipoli/public_html/cronjob/run_hourly.sh >> /home/usaipoli/public_html/data/cron_out.txt 2>&1
   ```
2. **Wait ~90–150 s**, then fetch the log and the manifest:
   ```powershell
   curl.exe -s https://usaipolitics.com/data/cron_out.txt -o cron_out.txt
   curl.exe -s https://usaipolitics.com/manifest.json  -o live_manifest.json
   ```
3. **Inspect** `cron_out.txt` for a healthy cycle:
   ```
   [CYCLE] Starting run for topic: ...
   [SEARCH] Discovered N unique sources for ...
   [SYNTH] Generated dispatch: '...' using Deterministic Multi-Source Engine
   [RENDER] Wrote standalone article: /home/usaipoli/public_html/html/...
   [SUCCESS] Manifest updated. Total live dispatches: N
   ```
   and confirm `live_manifest.json` → `generated_at` advanced and
   `stats.total_dispatches` incremented.
4. **Delete the temp cron** and the `cron_out.txt` file when done.

**Health checks (no cron needed):**

```powershell
curl.exe -s -o NUL -w "%{http_code}" https://usaipolitics.com/.env          # expect 403
curl.exe -s -o NUL -w "%{http_code}" https://usaipolitics.com/manifest.json # expect 200
curl.exe -s https://usaipolitics.com/manifest.json | Select-String generated_at
```

> **Windows note:** PowerShell can treat `curl` progress on stderr as a
> terminating error. Use `curl.exe -s` and write output to a file, then read it.

---

## 10. Troubleshooting matrix

| Symptom | Likely cause | Fix |
|---|---|---|
| Cron runs but nothing publishes | Wrong Python path | Confirm `/opt/alt/python3XX/bin/python3`; `run_hourly.sh` auto-detects — check `cron.log`/`cron_out.txt`. |
| `[ABORT] Under-sourced topic` | < 2 unique sources found | Normal; engine retries next topic/cycle. Inspect `BAD/`. |
| `429 Too Many Requests` on `/subscribe-simple.php` | Per-IP 60 s anti-flood cooldown | Expected; the throttled IP can retry after 60 s. |
| `[LLM] Local inference unavailable` | No local Ollama | Expected on shared hosting; deterministic fallback handles it. |
| `530 Login incorrect` (FTPS) | Username/password | Username must include `@usaipolitics.com`; single-quote the password (contains `!`). |
| `550 Permission denied` (FTPS) | Outside web root | FTPS is chrooted; use paths relative to `/` (= `public_html`). |
| `.env` returns 200 | `.htaccess` not applied | Re-deploy `.htaccess`; confirm Apache `AllowOverride` allows it. |
| Changes not visible | Cache | `.htaccess` sets 5-min cache on HTML/JSON; hard-refresh or wait. |
| cPanel File Manager missing `.env` | Dotfiles hidden | Settings → **Show Hidden Files**. |
| cPanel editor unusable via automation | Opens a new tab | Edit locally and deploy via FTPS instead. |

---

## 11. Rules of operation (do / don't)

**Do**

- **Back up before destructive changes.** `deploy.py` auto-mirrors overwritten
  files to `backup/webserver/`; keep them until verified.
- **Dry-run first:** `python deploy.py --dry-run` and
  `usaipolitics_engine.py --dry-run`.
- **Verify after every change:** re-list the remote dir and `curl -sI` the URL.
- **Report back:** state which files were uploaded/changed/deleted and where the
  backup lives.
- **Keep the engine stdlib-only.** No `pip install` on the server.

**Don't**

- **Never commit or echo secrets** (`.env`, `usaipolitics_login.md`, passwords).
- **Never delete whole directories** or wipe the site without explicit instruction.
- **Don't assume `/usr/bin/python3` exists** — use the `/opt/alt` paths.
- **Don't edit generated files** (`manifest.json`, `html/*.html`) unless the task
  requires it; prefer letting the engine regenerate them.
- **Don't rely on cPanel Terminal** — shell access is disabled.

---

## 12. Quick command reference

```powershell
# --- Local ---
python cronjob\usaipolitics_engine.py --run-once      # run a cycle
python cronjob\usaipolitics_engine.py --dry-run       # verify only
python cronjob\usaipolitics_engine.py --status        # recent runs
python -m http.server 8000                            # preview site

# --- Deploy (FTPS) ---
python deploy.py --dry-run                            # preview upload set
python deploy.py                                      # upload
python deploy.py --with-env                           # upload incl. .env
python deploy.py --fresh-manifest                     # merge live manifest first

# --- Verify live ---
curl.exe -s -o NUL -w "%{http_code}" https://usaipolitics.com/.env           # expect 403
curl.exe -s -o NUL -w "%{http_code}" https://usaipolitics.com/manifest.json  # expect 200
curl.exe -s -o NUL -w "%{http_code}" https://usaipolitics.com/cronjob/       # expect 404
curl.exe -s -o NUL -w "%{http_code}" https://usaipolitics.com/BAD/           # expect 404
curl.exe -s https://usaipolitics.com/manifest.json -o live_manifest.json
```

```text
# --- Server paths ---
Home:      /home/usaipoli
Web root:  /home/usaipoli/public_html
Engine:    /home/usaipoli/public_html/cronjob/usaipolitics_engine.py
Runner:    /home/usaipoli/public_html/cronjob/run_hourly.sh
Cron log:  /home/usaipoli/public_html/data/cron.log
Python:    /opt/alt/python3XX/bin/python3   (NO /usr/bin/python3)

# --- Live cron job (cPanel → Cron Jobs) ---
0 * * * * /bin/bash /home/usaipoli/public_html/cronjob/run_hourly.sh >> /home/usaipoli/public_html/data/cron.log 2>&1
```

---

*Keep the intelligence sharp, the secrets sealed, and the backups close.*
