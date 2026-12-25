"""Story 05: the tax office computes inheritance tax from public data, and anyone reads the estate.

Inputs: the public chain (state at the block of death, the heavy-path proposal), the exchanger's
report (exchanger_declaration.json, which today's law already requires and which reaches the
authorities), and the tax office's own valuations (valuation.json, off-chain: land by the road-price
method, unlisted shares by the valuation rules).

Outputs:
  inheritance_tax.json / .md - the estate, the flagged outflows, the tax by heir
  public_view_fujiwara.md     - what anyone who knows Fujiwara's address saw before he died
  unregistered_total.md       - the public indicator of digital yen at unregistered addresses (ADR 0035)

Usage: python3 tax_office.py <out_dir>
"""

import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import RPC, TRANSFER_TOPIC, addr_from_topic, block_ts, get_logs, jst, keccak  # noqa: E402

BASIC = 30_000_000
PER_HEIR = 6_000_000
BRACKETS = [(10_000_000, 0.10, 0), (30_000_000, 0.15, 500_000), (50_000_000, 0.20, 2_000_000), (100_000_000, 0.30, 7_000_000),
            (200_000_000, 0.40, 17_000_000), (300_000_000, 0.45, 27_000_000), (600_000_000, 0.50, 42_000_000), (None, 0.55, 72_000_000)]
LOOKBACK = 3 * 365 * 86400
# The tax office's own valuations (off-chain). The bureau gives it the lot numbers behind the hashes
# as a party with a legitimate interest (ADR 0029).
LAND_VALUES = {("Sample City 1-2-3", "salt-home"): 60_000_000, ("Sample City 1-2-4", "salt-lot"): 80_000_000}
COMPANY, PER_SHARE = "Fujiwara Shoji Co., Ltd.", 200_000


def call(to, sig, *args, block=None):
    cmd = ["cast", "call", "--rpc-url", RPC, to, sig, *args] + (["--block", str(block)] if block else [])
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip().split()[0]


def bracket_tax(x):
    for top, rate, minus in BRACKETS:
        if top is None or x <= top:
            return int(x * rate) - minus


def death_block(d, who):
    for lg in get_logs(d["residentLink"], TRANSFER_TOPIC):
        if len(lg["topics"]) == 4 and addr_from_topic(lg["topics"][1]).lower() == who.lower() and int(lg["topics"][2], 16) == 0:
            return int(lg["blockNumber"], 16)
    raise SystemExit("no death record")


def holdings(d, who, block):
    jpy = int(call(d["jpy"], "balanceOf(address)(uint256)", who, block=block))
    n = int(call(d["land"], "balanceOf(address)(uint256)", who, block=block))
    parcels = []
    for i in range(n):
        tid = int(call(d["land"], "tokenOfOwnerByIndex(address,uint256)(uint256)", who, str(i), block=block))
        out = subprocess.run(["cast", "call", "--rpc-url", RPC, d["land"], "parcels(uint256)(bytes32,uint32,uint32,bool,address,bytes32)", str(tid)] + (["--block", str(block)] if block else []), capture_output=True, text=True, check=True).stdout.split()
        out = [x for x in out if not x.startswith("[")]  # drop cast's scientific-notation hints
        num, den = int(out[1]), int(out[2])
        g = math.gcd(num, den)
        parcels.append({"tokenId": tid, "parcelHash": out[0], "share": f"{num // g}/{den // g}"})
    shares = int(call(d["shares"], "balanceOf(address,uint256)(uint256)", who, "1", block=block))
    return {"jpy": jpy, "parcels": parcels, "shares": {"class": 1, "corporation": call(d["shares"], "classes(uint256)(address,bool)", "1"), "amount": shares}}


def outflows(d, who, since, until):
    flagged = []
    for lg in get_logs(d["jpy"], TRANSFER_TOPIC):
        ts = block_ts(lg["blockNumber"])
        frm, to = addr_from_topic(lg["topics"][1]).lower(), addr_from_topic(lg["topics"][2]).lower()
        if frm != who.lower() or not (since <= ts <= until):
            continue
        amount = int(lg["data"], 16)
        if call(d["registry"], "isExempt(address)(bool)", to) == "true":
            flagged.append({"date": jst(ts), "to": to, "kind": "licensed exchanger (foreign currency abroad)", "amount": amount})
        elif call(d["registry"], "isRegistered(address)(bool)", to) == "false":
            flagged.append({"date": jst(ts), "to": to, "kind": "unregistered address", "amount": amount})
    return flagged


def main(out):
    dep = json.load(open(os.path.join(out, "deployment.json")))
    d, who = dep["contracts"], dep["actors"]["fujiwara"]
    val = {"parcels": {keccak(f"{lot}:{salt}"): v for (lot, salt), v in LAND_VALUES.items()}, "companyName": COMPANY, "perShare": PER_SHARE,
           "method": "land by the road-price method; unlisted shares by the valuation rules (illustrative values)"}
    json.dump(val, open(os.path.join(out, "valuation.json"), "w"), indent=2)
    blk = death_block(d, who)
    died = block_ts(hex(blk))
    h = holdings(d, who, blk)
    p = subprocess.run(["cast", "call", "--rpc-url", RPC, d["migration"], "getProposal(uint256)((address,address,uint64,bool,bool,address[],uint16[],bytes))", "1"], capture_output=True, text=True, check=True).stdout
    heirs = re.findall(r"\b0x[0-9a-fA-F]{40}\b", p)[2:]  # (oldAddress, proposer, successors...)
    flagged = outflows(d, who, died - LOOKBACK, died)
    decl = json.load(open(os.path.join(out, "exchanger_declaration.json")))

    items = [{"asset": "digital yen at his address", "source": "chain, block of death", "value": h["jpy"]}]
    for pc in h["parcels"]:
        items.append({"asset": f"land, token {pc['tokenId']} ({pc['share']})", "source": "chain (token) + tax office valuation (road price)", "value": val["parcels"][pc["parcelHash"]]})
    items.append({"asset": f"{h['shares']['amount']} shares of {val['companyName']}", "source": "chain (shares) + tax office valuation", "value": h["shares"]["amount"] * val["perShare"]})
    for f in flagged:
        src = f"chain outflow {f['date']}" + (f"; exchanger's report: {decl['purpose']}" if f["kind"].startswith("licensed") else "; heirs asked to confirm it is his")
        items.append({"asset": f"sent to {f['kind']}", "source": src, "value": f["amount"]})
    total = sum(i["value"] for i in items)
    deduction = BASIC + PER_HEIR * len(heirs)
    taxable = max(0, total - deduction) // 1000 * 1000
    per_share = taxable // len(heirs)
    total_tax = sum(bracket_tax(per_share) for _ in heirs) // 100 * 100
    result = {"died": jst(died), "block": blk, "estate": items, "total": total, "basicDeduction": deduction, "taxable": taxable,
              "totalTax": total_tax, "heirs": [{"address": a, "share": "1/2", "tax": total_tax // len(heirs)} for a in heirs]}
    json.dump(result, open(os.path.join(out, "inheritance_tax.json"), "w"), indent=2)
    L = ["# Inheritance tax computed from public data", "", f"Fujiwara died on {jst(died)} (block {blk}). Heirs and shares are those of the heavy-path proposal approved by the Court.", "",
         "| Asset | Source | Yen |", "|---|---|---|"] + [f"| {i['asset']} | {i['source']} | {i['value']:,} |" for i in items]
    L += ["", f"Estate {total:,} yen − basic deduction {deduction:,} = taxable {taxable:,} yen; each heir's statutory share {per_share:,} yen.",
          f"Total inheritance tax {total_tax:,} yen: " + ", ".join(f"`{x['address'][:6]}…{x['address'][-4:]}` {x['tax']:,}" for x in result["heirs"]) + "."]
    open(os.path.join(out, "inheritance_tax.md"), "w").write("\n".join(L) + "\n")

    before = blk - 1
    hb = holdings(d, who, before)
    pub = ["# What anyone who knows Fujiwara's address saw the day before he died", "", f"Address `{who}`. No name is on the chain.", "",
           f"- Digital yen: **{hb['jpy']:,} yen**.",
           f"- Land: {len(hb['parcels'])} token(s); only salted hashes, no lot number (ADR 0029): " + ", ".join(f"`{x['parcelHash'][:12]}…`" for x in hb["parcels"]) + ".",
           f"- Shares: **{hb['shares']['amount']} of class 1**, issued by the registered corporation `{hb['shares']['corporation']}` (its name is public in the corporate register).",
           "- His history: a land sale for 80,000,000 yen, a dividend, 100,000 yen to an unregistered address, 30,000,000 yen to a licensed exchanger."]
    open(os.path.join(out, "public_view_fujiwara.md"), "w").write("\n".join(pub) + "\n")

    after = ["# What each heir holds after the heavy path (before paying the tax)", "", "| Heir | Digital yen | Land | Shares of class 1 |", "|---|---|---|---|"]
    for a in heirs:
        ha = holdings(d, a, None)
        after.append(f"| `{a[:6]}…{a[-4:]}` | {ha['jpy']:,} | " + ", ".join(f"token {x['tokenId']} ({x['share']})" for x in ha["parcels"]) + f" | {ha['shares']['amount']} |")
    after += ["", "The home became two co-ownership tokens of one half each (ADR 0029, R3.9); the money and the shares were split in the same step."]
    open(os.path.join(out, "heirs_after.md"), "w").write("\n".join(after) + "\n")

    bal = {}
    for lg in get_logs(d["jpy"], TRANSFER_TOPIC):
        frm, to, amt = addr_from_topic(lg["topics"][1]).lower(), addr_from_topic(lg["topics"][2]).lower(), int(lg["data"], 16)
        bal[frm] = bal.get(frm, 0) - amt
        bal[to] = bal.get(to, 0) + amt
    unreg = {a: v for a, v in bal.items() if v > 0 and a != "0x" + "0" * 40 and call(d["registry"], "isRegistered(address)(bool)", a) == "false"}
    open(os.path.join(out, "unregistered_total.md"), "w").write(
        "# Digital yen at unregistered addresses (public indicator, ADR 0035)\n\n" + f"Total at the end of 2027: **{sum(unreg.values()):,} yen** at {len(unreg)} address(es). Anyone can compute this from public data.\n")
    print(json.dumps({"total": total, "tax": total_tax}))


if __name__ == "__main__":
    main(sys.argv[1])
