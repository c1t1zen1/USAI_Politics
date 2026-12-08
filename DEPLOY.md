# USAIPOLITICS.COM — Deployment & Go-Live Runbook

Goal: the website serves itself and the autonomous engine refreshes
`manifest.json` + `html/` on an hourly schedule **on the webserver itself**.

The frontend (`index.html`) is a static shell that fetches `/manifest.json` at
runtime, so the engine only needs to write the manifest and article pages — no
page rebuild is required per cycle.

---

## 0. Prerequisites

- FTPS access to the web root (credentials in `usaipolitics_login.md`).
- SSH (or hosting control panel) access to the server for cron/systemd setup.
- Python 3.10+ on the server (the engine is **stdlib-only** — no pip installs).

---

## 1. Local preparation (already done)

- [x] Fabricated dispatches purged; `manifest.json` rebuilt from real engine pages.
- [x] Credentials moved out of the web root into `.env` (`usAIpolitics.txt` removed).
- [x] `.htaccess` denies `.env`, `usaipolitics_login.md`, `usAIpolitics.txt`, logs.
- [x] Engine loads `.env` (server config first, then repo-local).

---

## 2. Deploy files to the server (FTPS)

Preview what will be uploaded (no changes):

```bash
python deploy.py --dry-run
```

Upload:

```bash
python deploy.py
```

Uploaded set: `index.html`, `manifest.json`, `.htaccess`, `sponsor.html`,
`subscribe-simple.php`, `data/states.json`, `data/topic-cycle.json`,
`html/*.html`, and the `cronjob/` engine + runner scripts.

> `.env` is **never** uploaded — it lives outside the web root on the server.

---

## 3. Server setup (SSH / control panel)

### 3a. Secrets outside the web root

```bash
sudo mkdir -p /etc/usaipolitics
sudo cp /var/www/usaipolitics.com/.env.example /etc/usaipolitics/.env   # then edit
sudo chmod 600 /etc/usaipolitics/.env
sudo chown www-data:www-data /etc/usaipolitics/.env
```

Fill in `NEWSAPI_KEY`, `OPENAI_API_KEY`, and (if running Ollama locally)
`USAIPOLITICS_LOCAL_LLM_URL` / `USAIPOLITICS_LOCAL_MODEL`.

### 3b. Writable paths for the engine

The engine writes `manifest.json`, `html/`, `data/`, and `BAD/`:

```bash
sudo chown -R www-data:www-data /var/www/usaipolitics.com/{html,data,BAD}
sudo chown www-data:www-data /var/www/usaipolitics.com/manifest.json
```

### 3c. Schedule the hourly cycle — pick ONE

**Option A — cron:**

```bash
sudo crontab -u www-data -e
# add:
0 * * * * /var/www/usaipolitics.com/cronjob/run_hourly.sh >> /var/log/usaipolitics-cron.log 2>&1
```

**Option B — systemd timer (recommended):**

```bash
sudo cp /var/www/usaipolitics.com/cronjob/usaipolitics.service /etc/systemd/system/
sudo cp /var/www/usaipolitics.com/cronjob/usaipolitics.timer   /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now usaipolitics.timer
systemctl list-timers usaipolitics.timer
```

---

## 4. Verify

Run one cycle manually and inspect the log:

```bash
sudo -u www-data python3 /var/www/usaipolitics.com/cronjob/usaipolitics_engine.py --run-once
sudo -u www-data python3 /var/www/usaipolitics.com/cronjob/usaipolitics_engine.py --status
```

Confirm the live site updates:

```bash
curl -sI https://usaipolitics.com/manifest.json
curl -s  https://usaipolitics.com/manifest.json | head -c 400
```

The homepage reads the manifest at runtime, so a browser refresh shows new
dispatches immediately after a successful cycle.

---

## 5. Rollback

A full pre-change mirror is stored under `backup/webserver/<timestamp>/`.
Re-upload any file with `deploy.py` after restoring it locally, or use the FTPS
`STOR` command directly (see `usaipolitics_login.md`).
