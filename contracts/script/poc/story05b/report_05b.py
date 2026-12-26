"""Story 05b: what the public data shows for the stolen key and the disputed estate.

  key_theft.md         - what the thief got, what was refused, how long Sato waited for his money
  disputed_estate.md   - the two proposals, the division executed, what each heir holds, the tax
                         split by what each acquired

Usage: python3 report_05b.py <out_dir>
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story05"))
import tax_office as t05  # noqa: E402


def main(out):
    dep = json.load(open(os.path.join(out, "deployment.json")))
    d, actors = dep["contracts"], dep["actors"]
    acts = [json.loads(x) for x in open(os.path.join(out, "actions.jsonl"))]

    theft = [x for x in acts if x["time"] >= "2027-06" and x["time"] < "2027-08"]
    lines = ["# Sato's stolen key, from the run", "", "| Time (JST) | What happened | Result |", "|---|---|---|"]
    for x in theft:
        if x.get("call") in ("approve(uint256)",) or "Judge 2" in x.get("note", ""):
            continue
        lines.append(f"| {x['time']} | {x['note']} | {'refused: ' + x['refused'] if 'refused' in x else 'done'} |")
    new_bal = int(t05.call(d["jpy"], "balanceOf(address)(uint256)", json.load(open(os.path.join(out, "sato_new.json")))["address"]))
    lines += ["", f"Sato's new address holds {new_bal:,} yen after the heavy path (2,000,000 before the theft, less what the thief moved before the report: 100,000 to an unregistered address, the most the cap allowed, and 1,000,000 to his own registered address, which identifies him).",
              "From the report (2027-06-01 11:00) to the money at the new address (2027-07-09): 38 days without access to his money."]
    open(os.path.join(out, "key_theft.md"), "w").write("\n".join(lines) + "\n")

    f = actors["fujiwara"]
    blk = t05.death_block(d, f)
    estate = t05.holdings(d, f, blk)
    vals = {t05.keccak(f"{lot}:{salt}"): v for (lot, salt), v in t05.LAND_VALUES.items()}
    land_value = sum(vals[p["parcelHash"]] for p in estate["parcels"])
    total = estate["jpy"] + land_value + estate["shares"]["amount"] * t05.PER_SHARE
    heirs = [("elder child", actors["child1"]), ("younger child", actors["child2"])]
    deduction = t05.BASIC + t05.PER_HEIR * len(heirs)
    taxable = max(0, total - deduction) // 1000 * 1000
    total_tax = sum(t05.bracket_tax(taxable // len(heirs)) for _ in heirs) // 100 * 100
    rows, got = [], {}
    for name, a in heirs:
        h = t05.holdings(d, a, None)
        lv = sum(vals[p["parcelHash"]] for p in h["parcels"] if p["share"] == "1/1")
        own_before = 1_000_000
        value = (h["jpy"] - own_before) + lv + h["shares"]["amount"] * t05.PER_SHARE
        got[a] = value
        rows.append((name, h, value))
    L = ["# Fujiwara's disputed estate, from the run", "",
         "1. 2027-10-05: the city proposed the statutory shares (half of everything each). The younger child objected (`objection.json`); the Court never approved it, so nothing moved.",
         "2. 2028-04-14: the family court decided a division by asset (`division_decision.json`, its hash is the judgment hash on the chain).",
         "3. 2028-04-15: the city proposed that division (ADR 0041); 2028-04-20: the Court approved it by judgment; 2028-05-22: executed after the waiting period.", "",
         f"Estate at the block of death: {estate['jpy']:,} yen, {len(estate['parcels'])} parcels, {estate['shares']['amount']} shares; valued at {total:,} yen.", "",
         "| Heir | Digital yen received | Land | Shares | Value received |", "|---|---|---|---|---|"]
    for name, h, value in rows:
        L.append(f"| {name} | {h['jpy'] - 1_000_000:,} | " + (", ".join(f"token {p['tokenId']} ({p['share']})" for p in h["parcels"]) or "none") + f" | {h['shares']['amount']} | {value:,} |")
    L += ["", f"Taxable {taxable:,} yen; total inheritance tax {total_tax:,} yen, split by what each acquired: "
          + ", ".join(f"{name} {total_tax * got[a] // total:,}" for name, a in heirs) + ".",
          "The estate stayed frozen from 2027-10-01 to 2028-05-22 (about 7.5 months) while the heirs disagreed; the tax deadline today would be 2028-08-01."]
    open(os.path.join(out, "disputed_estate.md"), "w").write("\n".join(L) + "\n")
    print("ok", new_bal, total, total_tax)


if __name__ == "__main__":
    main(sys.argv[1])
