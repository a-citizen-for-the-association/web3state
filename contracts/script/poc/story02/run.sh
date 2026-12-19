#!/usr/bin/env bash
# Story 02 PoC: a year of shopping with item records; a maker finds its loyal customers from public
# data and invites them; Sato proves loyalty by signature.
# Usage (from anywhere): contracts/script/poc/story02/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-02-shopping"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 24 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";  python3 run_shopping.py setup "$OUT" "$OUT/.anvil.json"
echo "== year";   python3 run_shopping.py year  "$OUT" "$OUT/.anvil.json"
echo "== maker finds loyal customers"; python3 maker.py find "$OUT"
echo "== maker invites them";          python3 maker.py invite "$OUT" "$OUT/.anvil.json"
echo "== Sato's wallet";               python3 wallet.py "$OUT" "$OUT/.anvil.json"
echo "== anyone checks";               python3 proof.py "$OUT"
echo "Evidence written to $OUT"
