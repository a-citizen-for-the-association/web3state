"""Story 04: Kobayashi's case month by month, his wallet's view of the notices, and what a stranger sees.

  case_kobayashi.md       - income (public), the office's actions and the payments, by month
  kobayashi_wallet.json   - notices to Kobayashi's address: sender is the municipality, text matches
  public_view_kobayashi.md - what anyone who knows only the address can see

Usage: python3 report.py <out_dir>
"""

import json
import os
import subprocess
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "story02"))
sys.path.insert(0, os.path.join(HERE, "..", "story01"))
from chain import JST, RPC, block_ts, get_logs, jst, keccak  # noqa: E402
from logs import notices_to  # noqa: E402
from welfare_office import MIN_LIVING, Office  # noqa: E402

T_PAID = keccak("Paid(address,uint256,bytes32,uint8)")


def cast(*args):
    return subprocess.run(["cast", *args], capture_output=True, text=True, check=True).stdout.strip()


def main(out):
    dep = json.load(open(os.path.join(out, "deployment.json")))
    d, actors = dep["contracts"], dep["actors"]
    me = actors["kobayashi"].lower()
    office = Office(d)
    paid = {}
    for lg in get_logs(d["welfareTreasury"], T_PAID):
        if "0x" + lg["topics"][1][-40:] == me:
            dt = datetime.fromtimestamp(block_ts(lg["blockNumber"]), JST)
            code = bytes.fromhex(lg["topics"][2][2:]).rstrip(b"\0").decode()
            paid[dt.month] = (int(lg["data"][2:66], 16), code)
    log = [json.loads(x) for x in open(os.path.join(out, "office_log.jsonl"))]
    mine = [e for e in log if e["address"].lower() == me]

    rows = ["| Month | Pay received (public) | Assistance paid on the 15th (for last month) | Pay + assistance |", "|---|---|---|---|"]
    total_assist = 0
    for m in range(1, 13):
        inc = office.income(me, 2027, m)
        assist = paid.get(m, (0, ""))[0]
        total_assist += assist
        rows.append(f"| 2027-{m:02d} | {inc:,} | {assist:,} | {inc + assist:,} |")
    lines = ["# Kobayashi's case, from public data and the office's log", "",
             f"Minimum cost of living used: {MIN_LIVING:,} yen a month (single person; illustrative). Assistance = minimum − last month's pay.", "",
             "## The office's actions", ""]
    lines += [f"- {e['date']}: **{e['action']}**" + (f", last month's pay {e['incomeLastMonth']:,} yen" if "incomeLastMonth" in e else "") + (f", {e['amount']:,} yen" if "amount" in e else "") + (f" ({e['reason']})" if "reason" in e else "") for e in mine]
    check = json.load(open(os.path.join(out, "consent_check_kobayashi.json")))
    lines += ["", "## The consent check (2027-05-15)", "",
              f"- Signature valid: **{check['signatureValid']}**; household size {check['householdSize']}.",
              f"- Transfers from his address to unregistered addresses since 2026: {', '.join(f'`{k[:6]}…{k[-4:]}` {v:,} yen' for k, v in check['outflowsToUnregisteredAddresses'].items())}; all declared: **{check['allOutflowsDeclared']}**.",
              f"- Savings on declared addresses: {check['declaredSavings']:,} yen; within the allowance: **{check['savingsWithinAllowance']}**.",
              "", "## Month by month", ""] + rows + ["", f"Assistance paid in 2027: {total_assist:,} yen."]
    others = [e for e in log if e["address"].lower() != me]
    lines += ["", "## Other residents", ""] + [f"- {e['date']}: `{e['address'][:6]}…{e['address'][-4:]}` **{e['action']}**" + (f" ({e['reason']})" if "reason" in e else "") for e in others]
    lines += ["- The resident notified in February did not answer; nothing was paid, and the office did not notify again.", "- The resident earning 300,000 yen a month was never notified."]
    open(os.path.join(out, "case_kobayashi.md"), "w").write("\n".join(lines) + "\n")

    role = keccak("MUNICIPALITY_ROLE")
    shown = []
    for n in notices_to(d["noticeBoard"], me):
        text = open(os.path.join(out, n["uri"])).read()
        shown.append({**n, "subject": json.loads(text)["subject"],
                      "senderIsTheMunicipality": cast("call", "--rpc-url", RPC, d["residentLink"], "hasRole(bytes32,address)(bool)", role, n["from"]) == "true",
                      "contentMatchesHash": cast("keccak", text) == n["contentHash"]})
    json.dump(shown, open(os.path.join(out, "kobayashi_wallet.json"), "w"), indent=2)

    pub = ["# What anyone who knows only the address sees", "", f"Address `{me}`. No name is on the chain.", "",
           "| Month | From a registered corporation (pay) | From the city's welfare treasury, code `public-assistance` |", "|---|---|---|"]
    for m in range(1, 13):
        pub.append(f"| 2027-{m:02d} | {office.income(me, 2027, m):,} | {paid.get(m, (0, ''))[0]:,} |")
    pub += ["", "The treasury's payments carry a budget code, so receiving public assistance is visible at the address level (ADR 0039). Two notices from the city were posted to the address; their texts stay off-chain."]
    open(os.path.join(out, "public_view_kobayashi.md"), "w").write("\n".join(pub) + "\n")
    print("assistance", total_assist, "notices", len(shown))


if __name__ == "__main__":
    main(sys.argv[1])
