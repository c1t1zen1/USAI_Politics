#!/usr/bin/env bash
# USAIPOLITICS.COM — Autonomous Hourly Runner
# Place in crontab: 0 * * * * /path/to/USAIPOLITICS/cronjob/run_hourly.sh >> /var/log/usaipolitics-cron.log 2>&1

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

export PYTHONPATH="${ROOT_DIR}"
export USAIPOLITICS_PORTAL_DIR="${ROOT_DIR}"

# Single-instance lock: never allow overlapping cycles (manifest is engine-owned state)
LOCK_FILE="${ROOT_DIR}/data/engine.lock"
if command -v flock >/dev/null 2>&1; then
    exec 9>"${LOCK_FILE}"
    if ! flock -n 9; then
        echo "[$(date -u +"%Y-%m-%dT%H:%M:%SZ")] Another cycle is still running; skipping this run."
        exit 0
    fi
fi

# Load secrets from server config or repo-local .env (the engine also loads these itself)
if [ -f /etc/usaipolitics/.env ]; then
    set -a; . /etc/usaipolitics/.env; set +a
elif [ -f "${ROOT_DIR}/.env" ]; then
    set -a; . "${ROOT_DIR}/.env"; set +a
fi

# Resolve a Python 3 interpreter (cron PATH is minimal; cPanel hosts use /opt/alt)
if [ -z "${PYTHON_BIN:-}" ]; then
    for cand in /usr/bin/python3 /usr/local/bin/python3 \
                /opt/alt/python313/bin/python3 /opt/alt/python312/bin/python3 \
                /opt/alt/python311/bin/python3 /opt/alt/python310/bin/python3 \
                /opt/alt/python39/bin/python3; do
        if [ -x "$cand" ]; then PYTHON_BIN="$cand"; break; fi
    done
fi
PYTHON_BIN="${PYTHON_BIN:-python3}"

# Run cycle
echo "[$(date -u +"%Y-%m-%dT%H:%M:%SZ")] Executing USAIPOLITICS.COM autonomous cycle..."
"$PYTHON_BIN" "${SCRIPT_DIR}/usaipolitics_engine.py" --run-once

# Optional least-covered state sweep after each cycle (set USAIPOLITICS_SWEEP_MAX=0 to disable)
SWEEP_MAX="${USAIPOLITICS_SWEEP_MAX:-2}"
if [ "${SWEEP_MAX}" -gt 0 ]; then
  echo "[$(date -u +"%Y-%m-%dT%H:%M:%SZ")] State sweep: up to ${SWEEP_MAX} least-covered states..."
  "$PYTHON_BIN" "${SCRIPT_DIR}/usaipolitics_engine.py" --states-sweep --max-states "${SWEEP_MAX}" || true
fi

echo "[$(date -u +"%Y-%m-%dT%H:%M:%SZ")] Cycle complete."
