"""Story 03: a researcher (or a journalist, or Sato) reads political money from public data only.

Inputs: the public chain and the election board's public register of political organizations
(political_register.json: name, type and fund address; in the final design this is the board's
on-chain registration). The researcher does not read actions.jsonl.

Outputs:
  reports_realtime.md - each organization's income and spending as they happened, rebuilt from
                        the chain: today's annual report, available at once
  watch.json / .md    - the researcher's checks: transfers between political organizations,
                        political money paid to Diet members' personal addresses, money passed
                        on to a Diet member through another person, inflows to Diet members'
                        personal addresses, unaccounted money and forfeits. Flags, not verdicts.
  sato_view.md        - what Sato, a 10,000-yen donor, can see

Usage: python3 researcher.py <out_dir>
"""

import json
import os
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import RPC, TRANSFER_TOPIC, addr_from_topic, block_ts, get_logs, jst, keccak  # noqa: E402

T_CONTRIB = keccak("Contribution(address,address,uint8,uint256,uint256)")
T_SPENT = keccak("Spent(address,uint256,bytes32)")
T_FORFEIT = keccak("Forfeited(uint256)")
CATEGORY = {0: "Donation", 1: "PartyTicket", 2: "MembershipFee", 3: "Other", 4: "PublicGrant", 5: "FromPoliticalOrg"}
FORWARD_DAYS = 7
ZERO = "0x" + "0" * 40  # the issuer's mint: an exchange into digital yen, not a payment
TODAY_PUBLISHED = "autumn 2028 (the 2027 report is filed by 2028-03-31 and published later in 2028)"


def words(data):
    h = data[2:]
    return [h[i:i + 64] for i in range(0, len(h), 64)]


def call(to, sig, *args):
    return subprocess.run(["cast", "call", "--rpc-url", RPC, to, sig, *args], capture_output=True, text=True, check=True).stdout.strip()


class Public:
    def __init__(self, out):
        dep = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
        self.registry, self.diet, self.jpy = dep["registry"], dep["diet"], dep["jpy"]
        self.treasury = dep["treasury"].lower()
        self.orgs = {o["fund"].lower(): o for o in json.load(open(os.path.join(out, "political_register.json")))}
        self._kind = {}

    def kind(self, address):
        a = address.lower()
        if a in self.orgs:
            return "political organization: " + self.orgs[a]["name"]
        if a == self.treasury:
            return "treasury"
        if a not in self._kind:
            if call(self.diet, "isMember(address)(bool)", a) == "true":
                k = "Diet member (personal address)"
            elif call(self.registry, "isRegisteredAs(address,bytes32)(bool)", a, keccak("Corporation")) == "true":
                k = "corporation"
            elif call(self.registry, "isRegisteredAs(address,bytes32)(bool)", a, keccak("Resident")) == "true":
                k = "resident"
            else:
                k = "unregistered"
            self._kind[a] = k
        return self._kind[a]

    def is_member(self, address):
        return self.kind(address).startswith("Diet member")


def fund_events(fund):
    inc, out, forfeits = [], [], []
    for lg in get_logs(fund, T_CONTRIB):
        w = words(lg["data"])
        inc.append({"ts": block_ts(lg["blockNumber"]), "from": addr_from_topic(lg["topics"][1]).lower(), "category": CATEGORY[int(w[1], 16)], "amount": int(w[2], 16), "tx": lg["transactionHash"]})
    for lg in get_logs(fund, T_SPENT):
        w = words(lg["data"])
        out.append({"ts": block_ts(lg["blockNumber"]), "to": addr_from_topic(lg["topics"][1]).lower(), "amount": int(w[0], 16),
                    "purpose": bytes.fromhex(w[1]).rstrip(b"\0").decode(), "tx": lg["transactionHash"]})
    for lg in get_logs(fund, T_FORFEIT):
        forfeits.append({"ts": block_ts(lg["blockNumber"]), "amount": int(words(lg["data"])[0], 16), "tx": lg["transactionHash"]})
    return inc, out, forfeits


def transfers(jpy):
    return [{"ts": block_ts(lg["blockNumber"]), "from": addr_from_topic(lg["topics"][1]).lower(), "to": addr_from_topic(lg["topics"][2]).lower(),
             "amount": int(lg["data"], 16), "tx": lg["transactionHash"]} for lg in get_logs(jpy, TRANSFER_TOPIC)]


def short(a):
    return f"`{a[:6]}…{a[-4:]}`"


def report(p, books):
    lines = ["# Political organizations' accounts, rebuilt from public data", "",
             f"Every line was public the moment it happened. Today the same information for 2027 would be published in {TODAY_PUBLISHED}.", ""]
    for fund, o in p.orgs.items():
        inc, out, forfeits = books[fund]
        lines += [f"## {o['name']}", "", f"Fund `{fund}` (type {o['orgType']}).", "", "| Date (JST) | Income from | Who | Category | Yen |", "|---|---|---|---|---|"]
        lines += [f"| {jst(e['ts'])} | {short(e['from'])} | {p.kind(e['from'])} | {e['category']} | {e['amount']:,} |" for e in inc]
        lines += ["", "| Date (JST) | Paid to | Who | Purpose | Yen |", "|---|---|---|---|---|"]
        lines += [f"| {jst(e['ts'])} | {short(e['to'])} | {p.kind(e['to'])} | {e['purpose']} | {e['amount']:,} |" for e in out]
        ti, to = sum(e["amount"] for e in inc), sum(e["amount"] for e in out)
        lines += ["", f"Income {ti:,} yen; spending {to:,} yen; accounted balance {ti - to:,} yen." + (f" Unaccounted money forfeited to the treasury: {sum(f['amount'] for f in forfeits):,} yen." if forfeits else ""), ""]
    return "\n".join(lines) + "\n"


def watch(p, books, xfers):
    w = {"betweenOrganizations": [], "paidToDietMembers": [], "passedOnToDietMembers": [], "inflowsToDietMembers": [], "unaccounted": []}
    gave_to = defaultdict(set)
    for fund, (inc, _, _) in books.items():
        for e in inc:
            gave_to[e["from"]].add(p.orgs[fund]["name"])
    for fund, (_, out, forfeits) in books.items():
        name = p.orgs[fund]["name"]
        for e in out:
            if e["to"] in p.orgs:
                w["betweenOrganizations"].append({"date": jst(e["ts"]), "from": name, "to": p.orgs[e["to"]]["name"], "purpose": e["purpose"], "amount": e["amount"], "tx": e["tx"]})
            elif p.is_member(e["to"]):
                w["paidToDietMembers"].append({"date": jst(e["ts"]), "from": name, "to": e["to"], "purpose": e["purpose"], "amount": e["amount"], "tx": e["tx"]})
            elif p.kind(e["to"]) == "resident":
                for t in xfers:
                    if t["from"] == e["to"] and p.is_member(t["to"]) and 0 <= t["ts"] - e["ts"] <= FORWARD_DAYS * 86400:
                        w["passedOnToDietMembers"].append({"paid": jst(e["ts"]), "from": name, "via": e["to"], "purpose": e["purpose"], "amount": e["amount"],
                                                           "forwarded": jst(t["ts"]), "to": t["to"], "forwardedAmount": t["amount"], "txs": [e["tx"], t["tx"]]})
        for f in forfeits:
            w["unaccounted"].append({"date": jst(f["ts"]), "fund": name, "amount": f["amount"], "tx": f["tx"]})
    for t in xfers:
        if p.is_member(t["to"]) and t["from"] not in p.orgs and t["from"] != ZERO:
            w["inflowsToDietMembers"].append({"date": jst(t["ts"]), "from": t["from"], "who": p.kind(t["from"]), "alsoGaveTo": sorted(gave_to.get(t["from"], [])),
                                              "amount": t["amount"], "tx": t["tx"]})
    return w


def watch_md(w):
    L = ["# The researcher's checks (public data only)", "", "Flags for a closer look, not verdicts: whether a recorded payment is lawful is for the law to judge.", ""]
    L += ["## 1. Transfers between political organizations (always recorded on both sides, ADR 0040)", "", "| Date | From | To | Purpose | Yen |", "|---|---|---|---|---|"]
    L += [f"| {x['date']} | {x['from']} | {x['to']} | {x['purpose']} | {x['amount']:,} |" for x in w["betweenOrganizations"]]
    L += ["", "## 2. Political money paid to a Diet member's personal address", "", "| Date | From | To | Purpose | Yen |", "|---|---|---|---|---|"]
    L += [f"| {x['date']} | {x['from']} | {short(x['to'])} | {x['purpose']} | {x['amount']:,} |" for x in w["paidToDietMembers"]]
    L += ["", f"## 3. Political money paid to a person and passed on to a Diet member within {FORWARD_DAYS} days", "", "| Paid | From | Via | Purpose | Yen | Forwarded | To | Yen |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {x['paid']} | {x['from']} | {short(x['via'])} | {x['purpose']} | {x['amount']:,} | {x['forwarded']} | {short(x['to'])} | {x['forwardedAmount']:,} |" for x in w["passedOnToDietMembers"]]
    L += ["", "## 4. Money into Diet members' personal addresses from people", "", "| Date | From | Who | Also gave to (political organizations) | Yen |", "|---|---|---|---|---|"]
    L += [f"| {x['date']} | {short(x['from'])} | {x['who']} | {', '.join(x['alsoGaveTo'])} | {x['amount']:,} |" for x in w["inflowsToDietMembers"]]
    L += ["", "## 5. Money that bypassed a fund's entry point (unaccounted, forfeited to the treasury)", "", "| Date | Fund | Yen |", "|---|---|---|"]
    L += [f"| {x['date']} | {x['fund']} | {x['amount']:,} |" for x in w["unaccounted"]]
    return "\n".join(L) + "\n"


def sato_view(p, books, sato):
    body = next(f for f, o in p.orgs.items() if o["orgType"] == 2)
    inc, out, _ = books[body]
    mine = [e for e in inc if e["from"] == sato]
    by_purpose = defaultdict(int)
    for e in out:
        by_purpose[e["purpose"]] += e["amount"]
    L = ["# What Sato can see as a 10,000-yen donor", "", f"Sato's address {short(sato)} appears in the body's income; Sato's name does not.", ""]
    L += [f"- {jst(e['ts'])}: {e['category']} {e['amount']:,} yen (tx `{e['tx'][:10]}…`)" for e in mine]
    L += ["", f"Where {p.orgs[body]['name']}'s money went in 2027, by purpose, at any moment of the year:", "", "| Purpose | Yen |", "|---|---|"]
    L += [f"| {k} | {v:,} |" for k, v in sorted(by_purpose.items(), key=lambda kv: -kv[1])]
    return "\n".join(L) + "\n"


def main(out):
    p = Public(out)
    books = {fund: fund_events(fund) for fund in p.orgs}
    xfers = transfers(p.jpy)
    open(os.path.join(out, "reports_realtime.md"), "w").write(report(p, books))
    w = watch(p, books, xfers)
    json.dump(w, open(os.path.join(out, "watch.json"), "w"), indent=2)
    open(os.path.join(out, "watch.md"), "w").write(watch_md(w))
    sato = json.load(open(os.path.join(out, "deployment.json")))["actors"]["residentA"].lower()  # Sato knows their own address
    open(os.path.join(out, "sato_view.md"), "w").write(sato_view(p, books, sato))
    print({k: len(v) for k, v in w.items()})


if __name__ == "__main__":
    main(sys.argv[1])
