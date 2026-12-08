#!/usr/bin/env python3
"""
USAIPOLITICS.COM - Full Backup Utility

Step 1: Mirror the remote web root (FTPS) into backup/webserver/<timestamp>/
Step 2: Zip the local workspace into backup/local/<timestamp>.zip

Credentials are parsed at runtime from usaipolitics_login.md - never hard-coded.
"""

import os
import re
import sys
import ssl
import ftplib
import zipfile
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
LOGIN_MD = os.path.join(BASE_DIR, "usaipolitics_login.md")
BACKUP_ROOT = os.path.join(BASE_DIR, "backup")
TIMESTAMP = datetime.now().strftime("%Y%m%d-%H%M%S")

REMOTE_BACKUP_DIR = os.path.join(BACKUP_ROOT, "webserver", TIMESTAMP)
LOCAL_ZIP_PATH = os.path.join(BACKUP_ROOT, "local", f"usaipolitics_local_{TIMESTAMP}.zip")

# Skip noisy/regenerable items from the local zip
LOCAL_EXCLUDE_DIRS = {".git", ".venv", "venv", "env", "__pycache__", "node_modules", "backup"}
LOCAL_EXCLUDE_FILES = {LOCAL_ZIP_PATH}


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


def is_dir(ftp, name):
    cwd = ftp.pwd()
    try:
        ftp.cwd(name)
        ftp.cwd(cwd)
        return True
    except ftplib.error_perm:
        return False


def download_tree(ftp, remote_dir, local_dir, stats):
    os.makedirs(local_dir, exist_ok=True)
    try:
        entries = ftp.nlst(remote_dir)
    except ftplib.error_perm as e:
        print(f"[WARN] Cannot list {remote_dir}: {e}")
        return

    for entry in entries:
        name = os.path.basename(entry.rstrip("/"))
        if name in (".", ".."):
            continue
        remote_path = remote_dir.rstrip("/") + "/" + name
        local_path = os.path.join(local_dir, name)

        if is_dir(ftp, remote_path):
            download_tree(ftp, remote_path, local_path, stats)
        else:
            try:
                with open(local_path, "wb") as f:
                    ftp.retrbinary("RETR " + remote_path, f.write)
                stats["files"] += 1
                stats["bytes"] += os.path.getsize(local_path)
                if stats["files"] % 25 == 0:
                    print(f"  ... {stats['files']} files downloaded")
            except Exception as e:
                stats["errors"] += 1
                print(f"[WARN] Failed {remote_path}: {e}")


def backup_remote(creds):
    print(f"[REMOTE] Connecting to {creds['host']} ...")
    ftp = connect(creds)
    print(f"[REMOTE] Logged in. Mirroring web root -> {REMOTE_BACKUP_DIR}")
    stats = {"files": 0, "bytes": 0, "errors": 0}
    download_tree(ftp, "/", REMOTE_BACKUP_DIR, stats)
    ftp.quit()
    print(f"[REMOTE] Done: {stats['files']} files, {stats['bytes']/1024/1024:.1f} MB, {stats['errors']} errors")
    return stats


def backup_local():
    print(f"[LOCAL] Zipping workspace -> {LOCAL_ZIP_PATH}")
    os.makedirs(os.path.dirname(LOCAL_ZIP_PATH), exist_ok=True)
    count = 0
    with zipfile.ZipFile(LOCAL_ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(BASE_DIR):
            dirs[:] = [d for d in dirs if d not in LOCAL_EXCLUDE_DIRS]
            for fname in files:
                full = os.path.join(root, fname)
                if full in LOCAL_EXCLUDE_FILES:
                    continue
                arc = os.path.relpath(full, BASE_DIR)
                zf.write(full, arc)
                count += 1
    size_mb = os.path.getsize(LOCAL_ZIP_PATH) / 1024 / 1024
    print(f"[LOCAL] Done: {count} files, {size_mb:.1f} MB")
    return count, size_mb


if __name__ == "__main__":
    creds = parse_credentials(LOGIN_MD)
    os.makedirs(REMOTE_BACKUP_DIR, exist_ok=True)

    rstats = backup_remote(creds)
    lcount, lsize = backup_local()

    print("\n===== BACKUP SUMMARY =====")
    print(f"Remote mirror: {REMOTE_BACKUP_DIR}  ({rstats['files']} files, {rstats['errors']} errors)")
    print(f"Local zip:     {LOCAL_ZIP_PATH}  ({lcount} files, {lsize:.1f} MB)")
    sys.exit(0 if rstats["errors"] == 0 else 1)
