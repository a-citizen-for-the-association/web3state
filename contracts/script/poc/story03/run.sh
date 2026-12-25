#!/usr/bin/env bash
# Story 03 PoC: a politician's money for a year, and the 2023-24 kickback scheme tried again;
# a researcher rebuilds every account from public data.
# Usage (from anywhere): contracts/script/poc/story03/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-03-politician"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 30 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";      python3 run_politics.py setup "$OUT" "$OUT/.anvil.json"
echo "== year";       python3 run_politics.py year  "$OUT" "$OUT/.anvil.json"
echo "== researcher"; python3 researcher.py "$OUT"
echo "Evidence written to $OUT"
