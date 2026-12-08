#!/usr/bin/env bash
# Track 2 Exercise (Day 10): Network Diagnostic Script
# Usage: bash exercises/02_net_check.sh [host] [port]
set -euo pipefail

HOST="${1:-127.0.0.1}"
PORT="${2:-11434}"

echo "=== Network Check: ${HOST}:${PORT} ==="

# Worked example: check TCP port with nc
if nc -z -G 2 "$HOST" "$PORT" >/dev/null 2>&1; then
  echo "[OK] TCP port ${PORT} is open on ${HOST}"
else
  echo "[INFO] TCP port ${PORT} is closed/unreachable on ${HOST}"
fi

# TODO: Add a DNS lookup check for a domain (e.g. `dig +short example.com A`)
# TODO: Add an HTTP status check with `curl -s -o /dev/null -w "%{http_code}\n" https://example.com`
