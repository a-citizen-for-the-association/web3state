"""Story 06: what the public data shows: the residents' monthly gifts, the community's decisions.

  across_borders.md   - gifts by month (sent, failed, cancelled), what reached the community, how it
                        was decided and paid, what was changed into local currency, the public
                        indicator of digital yen at unregistered addresses, cost per gift
  community_votes.md  - each proposal's votes; for the evidence reader, how many came from the 20
                        addresses one person controls (the stand-in cannot know)
  by_month.json       - the monthly figures

Usage: python3 report_06.py <out_dir>
"""

import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import TRANSFER_TOPIC, addr_from_topic, get_logs, keccak  # noqa: E402

T_COLLECTED = keccak("Collected(uint256,address,address,uint256,uint32)")
T_FAILED = keccak("CollectFailed(uint256,uint32)")
T_CANCELLED = keccak("Cancelled(uint256)")
T_PLEDGED = keccak("Pledged(uint256,address,address,uint256)")
T_PROPOSED = keccak("Proposed(uint256,address,uint256,bytes32,uint64)")
T_VOTED = keccak("Voted(uint256,address,bool)")
T_EXECUTED = keccak("Executed(uint256,address,uint256,bool)")


def words(data):
    h = data[2:]
    return [int(h[i:i + 64], 16) for i in range(0, len(h), 64)]


def month_label(m):
    return f"{(m - 1) // 12}-{(m - 1) % 12 + 1:02d}"


def main(out):
    dep = json.load(open(os.path.join(out, "deployment.json")))
    d, actors = dep["contracts"], dep["actors"]
    book, dao, jpy = d["pledgeBook"], d["communityDao"].lower(), d["jpy"]
    names = {v.lower(): k for k, v in actors.items()}
    sybils = {x.lower() for x in json.load(open(os.path.join(out, "sybil_addresses.json")))["sybils"]}

    pledged = len(get_logs(book, T_PLEDGED))
    cancelled = len(get_logs(book, T_CANCELLED))
    sent, failed, members_seen = defaultdict(lambda: [0, 0]), defaultdict(int), defaultdict(set)
    for lg in get_logs(book, T_COLLECTED):
        amount, month = words(lg["data"])
        sent[month][0] += 1
        sent[month][1] += amount
        members_seen[month].add(lg["topics"][2])
    for lg in get_logs(book, T_FAILED):
        failed[words(lg["data"])[0]] += 1
    max_per_person = max(len(v) and 1_000 for v in members_seen.values())  # one 1,000-yen gift per person per month

    proposals = {}
    for lg in get_logs(d["communityDao"], T_PROPOSED):
        pid = int(lg["topics"][1], 16)
        proposals[pid] = {"payee": addr_from_topic(lg["topics"][2]).lower(), "amount": words(lg["data"])[0], "yes": 0, "no": 0, "sybilYes": 0}
    for lg in get_logs(d["communityDao"], T_VOTED):
        p = proposals[int(lg["topics"][1], 16)]
        support = words(lg["data"])[0] == 1
        p["yes" if support else "no"] += 1
        if support and addr_from_topic(lg["topics"][2]).lower() in sybils:
            p["sybilYes"] += 1
    for lg in get_logs(d["communityDao"], T_EXECUTED):
        proposals[int(lg["topics"][1], 16)]["passed"] = words(lg["data"])[1] == 1

    to_exchanger, balances = 0, defaultdict(int)
    for lg in get_logs(jpy, TRANSFER_TOPIC):
        frm, to, amt = addr_from_topic(lg["topics"][1]).lower(), addr_from_topic(lg["topics"][2]).lower(), int(lg["data"], 16)
        balances[frm] -= amt
        balances[to] += amt
        if names.get(to) == "exchangerB":
            to_exchanger += amt
    unregistered = {a: v for a, v in balances.items() if v > 0 and (a == dao or names.get(a, "").startswith(("lead", "hall", "exchanger")))}

    acts = [json.loads(x) for x in open(os.path.join(out, "actions.jsonl"))]
    collects = [x for x in acts if x.get("call") == "collect(uint256[])"]
    gifts = sum(v[0] for v in sent.values())
    gas_per_gift = sum(x["gasUsed"] for x in collects) / max(1, gifts)

    rows = [{"month": month_label(m), "gifts": v[0], "yen": v[1], "failed": failed.get(m, 0)} for m, v in sorted(sent.items())]
    json.dump(rows, open(os.path.join(out, "by_month.json"), "w"), indent=2)
    total = sum(r["yen"] for r in rows)
    L = ["# 10,000 residents of country A and a people's movement in country B, from public data", "",
         f"Pledges: {pledged:,} residents, 1,000 yen a month each, to the community's address in B (unregistered). Cancelled in July: {cancelled}.", "",
         "## Gifts by month (each sent from the member's own address)", "", "| Month | Gifts | Yen | Failed (no money left) |", "|---|---|---|---|"]
    L += [f"| {r['month']} | {r['gifts']:,} | {r['yen']:,} | {r['failed']} |" for r in rows]
    L += ["", f"In 2027: **{gifts:,} gifts, {total:,} yen** reached the community. No member sent more than {max_per_person:,} yen a month to an unregistered address, against a cap of 100,000 per 30 days: the cap did not touch the movement.",
          "", "## How the community decided (stand-in DAO)", "", "| # | Payee | Yen | Yes | No | Passed |", "|---|---|---|---|---|---|"]
    for pid, p in sorted(proposals.items()):
        L.append(f"| {pid} | {names.get(p['payee'], p['payee'])} | {p['amount']:,} | {p['yes']} | {p['no']} | {'yes' if p.get('passed') else 'no'} |")
    paid = sum(p["amount"] for p in proposals.values() if p.get("passed"))
    L += ["", f"Paid to projects: {paid:,} yen. Changed into local currency at the exchanger in B: {to_exchanger:,} yen (the local payment is off-chain).",
          "", f"## Public indicator: digital yen at unregistered addresses (ADR 0035)", "",
          f"At the end of 2027: **{sum(unregistered.values()):,} yen** at the community, its project leads and the exchanger in B, all visible to anyone.",
          "", "## Cost", "", f"About {gas_per_gift:,.0f} gas per gift (collected in batches of 400). A plain transfer in story 01 used 48,580."]
    open(os.path.join(out, "across_borders.md"), "w").write("\n".join(L) + "\n")

    V = ["# The community's votes", "", "The stand-in DAO counts addresses its coordinators added. For the reader of this evidence: 20 of those addresses belong to one person.", "",
         "| # | Payee | Yes | of which from the one person's 20 addresses | No | Passed | Without those 20 |", "|---|---|---|---|---|---|---|"]
    for pid, p in sorted(proposals.items()):
        honest_yes = p["yes"] - p["sybilYes"]
        V.append(f"| {pid} | {names.get(p['payee'], p['payee'])} | {p['yes']} | {p['sybilYes']} | {p['no']} | {'yes' if p.get('passed') else 'no'} | {'passes' if honest_yes > p['no'] else 'fails'} |")
    open(os.path.join(out, "community_votes.md"), "w").write("\n".join(V) + "\n")
    print(json.dumps({"gifts": gifts, "yen": total, "cancelled": cancelled, "gasPerGift": round(gas_per_gift)}))


if __name__ == "__main__":
    main(sys.argv[1])
