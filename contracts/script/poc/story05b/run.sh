#!/usr/bin/env bash
# Story 05b PoC: the cases story 05 left open: a stolen key, and heirs who disagree
# (a division by asset decided by the family court, ADR 0041).
# Usage (from anywhere): contracts/script/poc/story05b/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-05b-key-and-dispute"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 24 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";  python3 run_05b.py setup "$OUT" "$OUT/.anvil.json"
echo "== year";   python3 run_05b.py year  "$OUT" "$OUT/.anvil.json"
echo "== report"; python3 report_05b.py "$OUT"
echo "Evidence written to $OUT"
