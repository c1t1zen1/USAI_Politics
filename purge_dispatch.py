#!/usr/bin/env python3
"""
USAIPOLITICS.COM — Editorial dispatch purge tool.

Removes published dispatch(es) (by slug) from the LIVE manifest.json, deletes
their article pages from html/, and rebuilds + re-uploads sitemap.xml so the
URLs drop from the sitemap. Everything removed is mirrored locally into
backup/webserver/purge-<timestamp>/ first (zero-loss rollback).

Usage:
    python purge_dispatch.py --slug <dispatch-slug>          # purge one dispatch
    python purge_dispatch.py --slug <slug1>,<slug2>          # purge several
    python purge_dispatch.py --slug <slug> --dry-run         # show what would happen
"""
import os
import sys
import json
import io
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, os.path.join(BASE_DIR, "cronjob"))

import deploy  # reuses parse_credentials / connect / fetch_remote_bytes / backup_remote_file
import usaipolitics_engine as engine


def main():
    slug_arg = ""
    dry = "--dry-run" in sys.argv
    for i, a in enumerate(sys.argv):
        if a == "--slug" and i + 1 < len(sys.argv):
            slug_arg = sys.argv[i + 1]
    slugs = [s.strip() for s in slug_arg.split(",") if s.strip()]
    if not slugs:
        raise SystemExit(__doc__)

    backup_root = os.path.join(
        BASE_DIR, "backup", "webserver",
        "purge-" + datetime.now().strftime("%Y%m%d-%H%M%S"),
    )
    creds = deploy.parse_credentials(deploy.LOGIN_MD)
    print(f"[FTP] Connecting to {creds['host']} ...")
    ftp = deploy.connect(creds)

    # 1. Download the live manifest
    remote_bytes = deploy.fetch_remote_bytes(ftp, "/manifest.json")
    if not remote_bytes:
        ftp.quit()
        raise SystemExit("[ERROR] Live manifest.json could not be downloaded.")
    manifest = json.loads(remote_bytes.decode("utf-8"))
    dispatches = manifest.get("dispatches", [])
    print(f"[MANIFEST] Live dispatches: {len(dispatches)} (generated_at {manifest.get('generated_at', '?')})")

    # 2. Locate the target dispatches
    removed = [d for d in dispatches if d.get("slug") in slugs]
    missing = [s for s in slugs if s not in {d.get("slug") for d in removed}]
    if missing:
        print(f"[WARN] Slug(s) not found in live manifest: {', '.join(missing)}")
    if not removed:
        ftp.quit()
        raise SystemExit("[ERROR] Nothing to purge. No changes made.")

    for d in removed:
        print(f"[PURGE] Matched: {d.get('slug')} — \"{d.get('title', '')[:70]}\"")

    if dry:
        ftp.quit()
        print(f"\n[DRY-RUN] Would remove {len(removed)} dispatch(es), delete {len(removed)} html page(s), rebuild sitemap. No changes made.")
        return

    # 3. Back up everything we are about to change (zero-loss rollback)
    deploy.BACKUP_ROOT = backup_root  # backup_remote_file mirrors into the purge folder
    os.makedirs(os.path.join(backup_root, "html"), exist_ok=True)
    with open(os.path.join(backup_root, "manifest.json"), "wb") as f:
        f.write(remote_bytes)
    with open(os.path.join(backup_root, "manifest.removed.json"), "w", encoding="utf-8") as f:
        json.dump(removed, f, indent=2, ensure_ascii=False)

    # 4. Clean the manifest and mirror it locally (repo copy == live minus purged)
    keep = [d for d in dispatches if d.get("slug") not in slugs]
    manifest["dispatches"] = keep
    manifest["stats"] = {
        "total_dispatches": len(keep),
        "verified_sources_count": sum(len(d.get("sources", [])) for d in keep),
        "states_covered": sorted({d.get("state_code", "US") for d in keep}),
    }
    local_manifest = os.path.join(BASE_DIR, "manifest.json")
    with open(local_manifest, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    # 5. Upload cleaned manifest
    with open(local_manifest, "rb") as f:
        ftp.storbinary("STOR /manifest.json", f)
    print(f"[FTP] Uploaded cleaned manifest.json ({len(keep)} dispatches).")

    # 6. Delete the article pages (backed up first)
    for d in removed:
        remote_html = f"/html/{d.get('slug')}.html"
        if deploy.backup_remote_file(ftp, remote_html):
            try:
                ftp.delete(remote_html)
                print(f"[FTP] Deleted article page: {remote_html}")
            except Exception as e:
                print(f"[WARN] Could not delete {remote_html}: {e}")
        else:
            print(f"[WARN] Article page not found remotely: {remote_html}")

    # 7. Rebuild sitemap locally from the cleaned manifest, then upload it
    count = engine.build_sitemap()
    with open(engine.SITEMAP_PATH, "rb") as f:
        ftp.storbinary("STOR /sitemap.xml", f)
    print(f"[SEO] sitemap.xml rebuilt from cleaned manifest ({count} URLs) and uploaded.")

    # 8. Snapshot server logs into the backup folder for verification
    vdir = os.path.join(backup_root, "verification")
    os.makedirs(vdir, exist_ok=True)
    for remote_name, local_name in [("/data/jobs_log.json", "jobs_log.json"), ("/data/cron.log", "cron.log")]:
        try:
            with open(os.path.join(vdir, local_name), "wb") as f:
                ftp.retrbinary("RETR " + remote_name, f.write)
        except Exception as e:
            print(f"[WARN] Could not snapshot {remote_name}: {e}")

    ftp.quit()
    print(f"\n[PURGE] Done. Removed {len(removed)} dispatch(es). Rollback mirror: {backup_root}")
    print("[PURGE] Tip: show the newest engine cycles with:  python -c \"import sys;sys.path.insert(0,'cronjob');import usaipolitics_engine as e;print(e.load_json(e.JOBS_LOG_PATH,{}).get('runs',[])[:3])\"")


if __name__ == "__main__":
    main()
