"""Story 02: Kogane Foods finds its loyal customers from public data and invites them.

Phases:
  find   - read every till's public records, count Kogane products (JAN prefix) per address in
           2027, and pick the addresses that bought them in at least 10 of the 12 months
           (the maker's own rule; nothing in the state's design sets it)
  invite - post a notice to those addresses on the public notice board (2028-01-10 JST):
           an offer of a free sample of a new product. The offer text stays off-chain; the chain
           keeps its hash.

Usage: python3 maker.py <find|invite> <out_dir> [anvil_config.json]
"""

import json
import os
import subprocess
import sys

from catalog import KOGANE_PREFIX, NEW_PRODUCT
from logs import maker_stats
from run_shopping import Actors, Runner, ts_of

MIN_MONTHS = 10
OFFER_FILE = "offer.json"


def find(out):
    d = json.load(open(os.path.join(out, "deployment.json")))
    stats = maker_stats(d["contracts"]["checkoutFactory"], KOGANE_PREFIX, ts_of(2027, 1, 1), ts_of(2028, 1, 1))
    rows = sorted(({"address": a, "months": len(s["months"]), "items": s["items"], "spend": s["spend"]} for a, s in stats.items()),
                  key=lambda r: (-r["months"], -r["items"], r["address"]))
    loyal = [r["address"] for r in rows if r["months"] >= MIN_MONTHS]
    json.dump({"rule": f"bought Kogane products (JAN prefix {KOGANE_PREFIX}) in at least {MIN_MONTHS} of the 12 months of 2027",
               "source": "public till records only (BillOpened and BillPaid events of tills deployed by the checkout factory)",
               "buyers": rows, "loyal": loyal}, open(os.path.join(out, "loyal_customers.json"), "w"), indent=2)
    names = {v.lower(): k for k, v in d["actors"].items()}  # for the evidence reader only; the maker does not have this map
    lines = ["# Kogane Foods: loyal customers found from public data (2027)", "",
             f"Rule (the maker's own choice): Kogane products (JAN prefix `{KOGANE_PREFIX}`) bought in at least {MIN_MONTHS} of the 12 months.",
             "Source: public till records only. The maker sees addresses, not names; the right-hand column is added for the reader of this evidence.", "",
             "| Address | Months with Kogane products | Items | Spend (yen) | Loyal | (who, for the reader) |", "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| `{r['address']}` | {r['months']} | {r['items']} | {r['spend']:,} | {'yes' if r['address'] in loyal else ''} | {names.get(r['address'], '')} |")
    lines += ["", f"Addresses that bought Kogane products: {len(rows)}. Loyal by the rule: {len(loyal)}."]
    open(os.path.join(out, "loyal_customers.md"), "w").write("\n".join(lines) + "\n")
    print(f"buyers {len(rows)}, loyal {len(loyal)}")


def invite(out, cfg):
    d = json.load(open(os.path.join(out, "deployment.json")))
    loyal = json.load(open(os.path.join(out, "loyal_customers.json")))["loyal"]
    offer = {"from": "Kogane Foods Co., Ltd.", "to": "addresses that bought our products in at least 10 months of 2027",
             "offer": f"A free sample of our new product, {NEW_PRODUCT[0]} (JAN {NEW_PRODUCT[1]}), before it goes on sale.",
             "howToReply": "Sign this notice's content hash with your wallet and send us the signature. Give your delivery address only to the carrier, off-chain.",
             "validUntil": "2028-02-29"}
    text = json.dumps(offer, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(out, OFFER_FILE), "w").write(text)
    content_hash = subprocess.run(["cast", "keccak", text], capture_output=True, text=True, check=True).stdout.strip()
    run = Runner(out, Actors(cfg))
    run.send(ts_of(2028, 1, 10, 10), "kogane", d["contracts"]["noticeBoard"], "post(address[],bytes32,string)",
             "[" + ",".join(loyal) + "]", content_hash, OFFER_FILE, note="Kogane Foods invites its loyal customers' addresses to receive a sample")
    print("notice posted to", len(loyal), "addresses")


if __name__ == "__main__":
    phase, out_dir = sys.argv[1], sys.argv[2]
    if phase == "find":
        find(out_dir)
    elif phase == "invite":
        invite(out_dir, sys.argv[3])
    else:
        raise SystemExit(f"unknown phase {phase}")
