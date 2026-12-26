#!/usr/bin/env bash
# Story 06 PoC: 10,000 residents of a country with web3state's mechanisms each send 1,000 yen a
# month to a people's movement in a country without them, which runs a stand-in DAO.
# Usage (from anywhere): contracts/script/poc/story06/run.sh [members]
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
OUT="$ROOT/docs/poc/evidence/story-06-across-borders"
GENESIS=1798729200 # 2027-01-01 00:00 JST
N="${1:-10000}"

mkdir -p "$OUT" && find "$OUT" -type f ! -name README.md -delete
(cd "$ROOT/contracts" && forge build -q)

anvil --port 8545 --accounts 12 --timestamp "$GENESIS" --gas-limit 60000000 --block-base-fee-per-gas 0 --config-out "$OUT/.anvil.json" > "$OUT/.anvil.log" 2>&1 &
ANVIL=$!
trap 'kill $ANVIL 2>/dev/null || true; rm -f "$OUT/.anvil.json" "$OUT/.anvil.log"' EXIT
sleep 2

cd "$HERE"
echo "== setup ($N members)"; python3 run_06.py setup "$OUT" "$OUT/.anvil.json" "$N"
echo "== year";               python3 run_06.py year  "$OUT" "$OUT/.anvil.json"
echo "== report";             python3 report_06.py "$OUT"
echo "Evidence written to $OUT"
