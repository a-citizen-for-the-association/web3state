#!/usr/bin/env bash
# Story 02b PoC: a maker and its long-time users build a relationship from public data
# (evaluation of a new-product sample, advice, and the maker's answer).
# Usage (from anywhere): contracts/script/poc/story02b/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-02b-customer-relationship"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 24 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";   python3 run_2b.py setup "$OUT" "$OUT/.anvil.json"
echo "== year";    python3 run_2b.py year  "$OUT" "$OUT/.anvil.json"
for p in find request replies review respond proof; do
  echo "== $p"; python3 relationship.py "$p" "$OUT" "$OUT/.anvil.json"
done
echo "Evidence written to $OUT"
