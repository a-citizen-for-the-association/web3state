#!/usr/bin/env bash
# Story 01 PoC: one ordinary employee's year on a local chain, then tax computed from public data.
# Usage (from anywhere): contracts/script/poc/story01/run.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-01-salary-year"
GENESIS=1798729200 # 2027-01-01 00:00 JST

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 12 --timestamp "$GENESIS" --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup";  python3 run_year.py setup  "$OUT" "$OUT/.anvil.json"
echo "== year";   python3 run_year.py year   "$OUT" "$OUT/.anvil.json"
echo "== assess"; python3 tax_office.py assess "$OUT"
echo "== pay";    python3 run_year.py pay    "$OUT" "$OUT/.anvil.json"
echo "== verify"; python3 tax_office.py verify "$OUT"
python3 snapshot.py "$OUT"
echo "== compare with today"; python3 compare_today.py "$OUT"
echo "Evidence written to $OUT"
