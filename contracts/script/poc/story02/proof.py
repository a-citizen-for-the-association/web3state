"""Story 02: what anyone can check from public data.

1. The loyalty claim: verify Sato's signature, then recompute the address's Kogane purchases from
   the public till records. Anyone (the maker, another shop, a reviewer) can do this.
2. The public view of Sato's address: purchases at the till that records items (by product) and at
   the till that does not (amounts only).

Usage: python3 proof.py <out_dir>
"""

import json
import os
import subprocess
import sys
from collections import Counter, defaultdict

from catalog import KOGANE_PREFIX, PRODUCTS
from logs import maker_stats, purchases
from run_shopping import ts_of


def verify(address, message, signature):
    r = subprocess.run(["cast", "wallet", "verify", "--address", address, message, signature], capture_output=True, text=True)
    return r.returncode == 0


def main(out):
    d = json.load(open(os.path.join(out, "deployment.json")))
    w = json.load(open(os.path.join(out, "sato_wallet.json")))
    claim, reply = w["claim"], w["reply"]
    addr = claim["address"]
    factory = d["contracts"]["checkoutFactory"]
    s = maker_stats(factory, KOGANE_PREFIX, ts_of(2027, 1, 1), ts_of(2028, 1, 1)).get(addr.lower(), {"months": set(), "items": 0, "spend": 0})
    forged = verify(addr, claim["message"].replace("2027", "2026"), claim["signature"])
    result = {"address": addr, "claimSignatureValid": verify(addr, claim["message"], claim["signature"]),
              "replySignatureValid": verify(addr, reply["message"], reply["signature"]),
              "alteredMessageAccepted": forged,
              "fromChain": {"monthsWithKogane": len(s["months"]), "koganeItems": s["items"], "koganeSpend": s["spend"]}}
    json.dump(result, open(os.path.join(out, "loyalty_proof.json"), "w"), indent=2)

    mine = [p for p in purchases(factory) if p["customer"] == addr.lower()]
    by_product = defaultdict(lambda: [0, 0])
    plain = Counter()
    for p in mine:
        if p["recordsItems"]:
            for jan, qty, price in p["items"]:
                by_product[jan][0] += qty
                by_product[jan][1] += qty * price
        else:
            plain[p["amount"]] += 1
    rec = [p for p in mine if p["recordsItems"]]
    lines = ["# What anyone can see about one address (Sato's), from public data", "",
             f"Address `{addr}`. No name is on the chain.", "",
             "## Loyalty claim", "",
             f"- Claim signature valid: **{result['claimSignatureValid']}**; reply signature valid: **{result['replySignatureValid']}**; the same signature on an altered message accepted: {forged}.",
             f"- Recomputed from public till records: Kogane products in **{len(s['months'])} of 12 months**, {s['items']} items, {s['spend']:,} yen.", "",
             f"## At the till that records items (Himawari): {len(rec)} payments, {sum(p['amount'] for p in rec):,} yen", "",
             "| JAN | Product | Quantity | Yen |", "|---|---|---|---|"]
    for jan, (q, y) in sorted(by_product.items(), key=lambda kv: -kv[1][1]):
        lines.append(f"| `{jan}` | {PRODUCTS.get(jan, ('?',))[0]} | {q} | {y:,} |")
    lines += ["", f"## At the till that does not record items (the drugstore): {sum(plain.values())} payments", "",
              "Only the amounts are visible: " + ", ".join(f"{n} × {amt:,} yen" for amt, n in sorted(plain.items())) + ". What was bought is not on the chain."]
    open(os.path.join(out, "public_view_sato.md"), "w").write("\n".join(lines) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main(sys.argv[1])
