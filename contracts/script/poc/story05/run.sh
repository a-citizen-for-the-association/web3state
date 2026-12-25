#!/usr/bin/env bash
# Story 05 PoC: Fujiwara, a wealthy founder: a land sale, money moved abroad, death and inheritance;
# the tax office computes inheritance tax from public data.
# Usage (from anywhere): contracts/script/poc/story05/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-05-wealthy"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 20 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";      python3 run_wealth.py setup "$OUT" "$OUT/.anvil.json"
echo "== year";       python3 run_wealth.py year  "$OUT" "$OUT/.anvil.json"
echo "== tax office"; python3 tax_office.py "$OUT"
echo "== heirs pay";  python3 run_wealth.py pay   "$OUT" "$OUT/.anvil.json"
echo "Evidence written to $OUT"
