#!/usr/bin/env python3
"""
USAIPOLITICS.COM - FTPS deploy utility.

Uploads the site shell, data contracts, article pages and the autonomous engine
to the web root. Credentials are parsed at runtime from usaipolitics_login.md.

Usage:
    python deploy.py --dry-run        # list what would be uploaded (no changes)
    python deploy.py                  # upload (backs up each remote file first)
    python deploy.py --with-env       # ALSO upload .env (secrets)
    python deploy.py --fresh-manifest # merge live manifest.json first (never rolls back prod dispatches)
"""

import os
import re
import io
import sys
import ssl
import json
import ftplib
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
LOGIN_MD = os.path.join(BASE_DIR, "usaipolitics_login.md")
BACKUP_ROOT = os.path.join(
    BASE_DIR, "backup", "webserver",
    "pre-deploy-" + datetime.now().strftime("%Y%m%d-%H%M%S"),
)

# Explicit files to publish (relative to repo root -> remote path)
UPLOAD_FILES = [
    "index.html",
    "manifest.json",
    ".htaccess",
    "sponsor.html",
    "subscribe-simple.php",
    "robots.txt",
    "sitemap.xml",
    "feed.xml",
    "site.webmanifest",
    "favicon.ico",
    "favicon.svg",
    "apple-touch-icon.png",
    "icon-192.png",
    "icon-512.png",
    "og-image.png",
    "data/states.json",
    "data/topic-cycle.json",
    "data/state-rotation.json",
    "cronjob/usaipolitics_engine.py",
    "cronjob/run_hourly.sh",
    "cronjob/usaipolitics.service",
    "cronjob/usaipolitics.timer",
]

# Directories to publish recursively
UPLOAD_DIRS = ["html"]

# Never publish these, even if found inside an uploaded directory
EXCLUDE = {
    ".env", "usaipolitics_login.md", "usAIpolitics.txt",
    "jobs_log.json", "search-history.json",
}

# Stray/legacy files to delete from the remote web root during deploy
# (each is mirrored into BACKUP_ROOT first). None are referenced by live pages.
CLEANUP_REMOTE = ["htaccess", "subscribe.php", "index_old.html"]


def parse_credentials(path):
    text = open(path, "r", encoding="utf-8").read()

    def grab(key):
        m = re.search(rf"^{key}=(\S+)", text, re.M)
        if not m:
            raise SystemExit(f"[ERROR] {key} not found in {path}")
        return m.group(1).strip()

    return {
        "host": grab("FTP_HOST"),
        "port": int(grab("FTP_PORT")),
        "user": grab("FTP_USER"),
        "password": grab("FTP_PASS"),
    }


def connect(creds):
    ctx = ssl.create_default_context()
    ftp = ftplib.FTP_TLS(context=ctx, timeout=30)
    ftp.connect(creds["host"], creds["port"], timeout=30)
    ftp.login(creds["user"], creds["password"])
    ftp.prot_p()
    ftp.set_pasv(True)
    return ftp


def ensure_remote_dir(ftp, remote_dir):
    path = ""
    for part in [p for p in remote_dir.split("/") if p]:
        path = f"{path}/{part}" if path else part
        try:
            ftp.mkd(path)
        except ftplib.error_perm:
            pass  # already exists


def backup_remote_file(ftp, remote_path):
    local = os.path.join(BACKUP_ROOT, remote_path.lstrip("/"))
    os.makedirs(os.path.dirname(local), exist_ok=True)
    try:
        with open(local, "wb") as f:
            ftp.retrbinary("RETR " + remote_path, f.write)
        return True
    except ftplib.error_perm:
        return False  # new file, nothing to back up


def fetch_remote_bytes(ftp, remote_path):
    buf = io.BytesIO()
    try:
        ftp.retrbinary("RETR " + remote_path, buf.write)
        return buf.getvalue()
    except ftplib.error_perm:
        return None


def merge_fresh_manifest(ftp):
    """
    Download the live manifest.json, merge in any local dispatches missing from
    the server (by slug), and write the merged manifest locally so the upload
    never rolls back production content.
    """
    remote_bytes = fetch_remote_bytes(ftp, "/manifest.json")
    local_path = os.path.join(BASE_DIR, "manifest.json")
    with open(local_path, "r", encoding="utf-8") as f:
        local = json.load(f)
    if not remote_bytes:
        print("[MANIFEST] No remote manifest.json found; uploading local manifest as-is.")
        return
    try:
        remote = json.loads(remote_bytes.decode("utf-8"))
    except Exception as e:
        print(f"[WARN] Could not parse remote manifest.json ({e}); uploading local manifest as-is.")
        return
    remote_slugs = {d.get("slug") for d in remote.get("dispatches", [])}
    local_only = [d for d in local.get("dispatches", []) if d.get("slug") not in remote_slugs]
    if local_only:
        print(f"[MANIFEST] Merging {len(local_only)} local-only dispatch(es) ahead of {len(remote.get('dispatches', []))} live ones.")
    remote["dispatches"] = local_only + remote.get("dispatches", [])
    remote["stats"] = {
        "total_dispatches": len(remote["dispatches"]),
        "verified_sources_count": sum(len(d.get("sources", [])) for d in remote["dispatches"]),
        "states_covered": sorted({d.get("state_code", "US") for d in remote["dispatches"]}),
    }
    with open(local_path, "w", encoding="utf-8") as f:
        json.dump(remote, f, indent=2, ensure_ascii=False)
    print(f"[MANIFEST] Fresh merge complete: {len(remote['dispatches'])} dispatches staged for upload.")


def collect_uploads(include_env=False):
    items = []
    files = list(UPLOAD_FILES)
    if include_env:
        files.append(".env")
    for rel in files:
        local = os.path.join(BASE_DIR, rel)
        if os.path.isfile(local):
            items.append((local, rel.replace("\\", "/")))
    for d in UPLOAD_DIRS:
        for root, _, files in os.walk(os.path.join(BASE_DIR, d)):
            for fname in files:
                if fname in EXCLUDE:
                    continue
                local = os.path.join(root, fname)
                rel = os.path.relpath(local, BASE_DIR).replace("\\", "/")
                items.append((local, rel))
    return items


def main():
    dry = "--dry-run" in sys.argv
    include_env = "--with-env" in sys.argv
    fresh_manifest = "--fresh-manifest" in sys.argv
    items = collect_uploads(include_env=include_env)

    print(f"{'[DRY-RUN] ' if dry else ''}Prepared {len(items)} files for upload:")
    for _, remote in items:
        print(f"  {remote}")

    if dry:
        print("\nDry run complete. No changes made.")
        return

    creds = parse_credentials(LOGIN_MD)
    print(f"\n[FTP] Connecting to {creds['host']} ...")
    ftp = connect(creds)
    os.makedirs(BACKUP_ROOT, exist_ok=True)

    # Merge live manifest with local-only dispatches (never roll back prod content)
    if fresh_manifest:
        merge_fresh_manifest(ftp)

    # Remove stray legacy files from the web root (backed up to BACKUP_ROOT first)
    for stray in CLEANUP_REMOTE:
        remote_path = "/" + stray
        if backup_remote_file(ftp, remote_path):
            try:
                ftp.delete(remote_path)
                print(f"  deleted stray remote file: {stray}")
            except ftplib.error_perm as e:
                print(f"[WARN] Could not delete {stray}: {e}")

    uploaded = 0
    skipped = 0
    for local, remote in items:
        remote_dir = os.path.dirname(remote)
        if remote_dir:
            ensure_remote_dir(ftp, remote_dir)
        # Skip unchanged article pages (identical size) to keep deploys fast
        if remote.startswith("html/"):
            try:
                if ftp.size(remote) == os.path.getsize(local):
                    skipped += 1
                    continue
            except Exception:
                pass
        backup_remote_file(ftp, "/" + remote)
        with open(local, "rb") as f:
            ftp.storbinary("STOR " + remote, f)
        uploaded += 1
        print(f"  uploaded {remote}")

    ftp.quit()
    print(f"\n[FTP] Done: {uploaded} files uploaded, {skipped} unchanged html files skipped.")
    print(f"[FTP] Pre-deploy backup of overwritten files: {BACKUP_ROOT}")


if __name__ == "__main__":
    main()
