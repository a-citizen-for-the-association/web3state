#!/usr/bin/env bash
# Story 04 PoC: Kobayashi loses a job; the city notices from public data, offers public assistance,
# and pays on his consent until his pay recovers.
# Usage (from anywhere): contracts/script/poc/story04/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-04-public-assistance"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 10 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";  python3 run_welfare.py setup "$OUT" "$OUT/.anvil.json"
echo "== year";   python3 run_welfare.py year  "$OUT" "$OUT/.anvil.json"
echo "== report"; python3 report.py "$OUT"
echo "Evidence written to $OUT"
