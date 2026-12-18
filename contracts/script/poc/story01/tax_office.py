"""Story 01: the tax office and the city, working only from public chain data.

Inputs it is allowed to use:
  - the public chain (JSON-RPC logs of the registry and the digital yen),
  - the published addresses of the registry, the digital yen and the tax treasuries
    (deployment.json "contracts"; in the design these come from the well-known URIs),
  - residents' own off-chain statements (claim_*.json), if any, under decision (a):
    receipts from registered corporations are presumed income; the resident explains exceptions.
    Refunds paid through a refund contract (registered by the published refund factory) are
    recognised from public data and need no statement.
It does NOT read actions.jsonl or the actors' names.

Usage:
  python3 tax_office.py assess <out_dir>   -> assessment.json, assessment.md
  python3 tax_office.py verify <out_dir>   -> payment_check.json
"""

import json
import os
import sys
from collections import defaultdict

from chain import REGISTERED_TOPIC, TRANSFER_TOPIC, addr_from_topic, block_ts, get_logs, jst, keccak, ts_of

RULES = json.load(open(os.path.join(os.path.dirname(__file__), "tax_rules.json")))
YEAR_START, YEAR_END = ts_of(2027, 1, 1), ts_of(2028, 1, 1)
ZERO = "0x" + "0" * 40


def kinds_from_chain(registry, refund_factory=None):
    """Account -> set of kinds, rebuilt from Registered events (public). Contracts registered by
    the published refund factory are labelled "Refund contract"."""
    names = {keccak(k): k for k in ("Resident", "Corporation", "PublicContract", "NationalAbroad", "ForeignInvestor", "FinancialVehicle")}
    kinds = defaultdict(set)
    for lg in get_logs(registry, REGISTERED_TOPIC):
        registrar = addr_from_topic(lg["topics"][2])
        label = "Refund contract" if refund_factory and registrar == refund_factory.lower() else names.get(lg["data"][:66], "Other")
        kinds[addr_from_topic(lg["topics"][1])].add(label)
    return kinds


def transfers(jpy):
    out = []
    for lg in get_logs(jpy, TRANSFER_TOPIC):
        out.append({"from": addr_from_topic(lg["topics"][1]), "to": addr_from_topic(lg["topics"][2]), "amount": int(lg["data"], 16), "ts": block_ts(lg["blockNumber"]), "tx": lg["transactionHash"]})
    return out


# ---------------- tax rules (parameters in tax_rules.json) ----------------

def salary_income(gross):
    """給与所得 = 収入 − 給与所得控除 (with the 4,000-yen table rounding between the bounds)."""
    r = RULES["employmentIncomeDeduction"]
    base = gross
    if r["tableFrom"] <= gross < r["tableTo"]:
        base = gross // 4000 * 4000
    for b in r["brackets"]:
        if b["upTo"] is None or base <= b["upTo"]:
            ded = b["flat"] if "flat" in b else base * b["rate"] // 100 + b["add"]
            return max(base - ded, 0), ded


def basic_deduction(table, total_income):
    for b in table:
        if b["upTo"] is None or total_income <= b["upTo"]:
            return b["amount"]


def income_tax(salary_inc, social_insurance=0):
    it = RULES["incomeTax"]
    basic = basic_deduction(it["basicDeduction"], salary_inc)
    taxable = max(salary_inc - basic - social_insurance, 0) // 1000 * 1000
    for b in it["brackets"]:
        if b["upTo"] is None or taxable <= b["upTo"]:
            base_tax = taxable * b["rate"] // 100 - b["sub"]
            break
    reconstruction = base_tax * it["reconstructionPermille"] // 1000
    total = (base_tax + reconstruction) // 100 * 100
    return {"basicDeduction": basic, "socialInsuranceDeduction": social_insurance, "taxableIncome": taxable, "baseTax": base_tax, "reconstructionTax": reconstruction, "total": total}


def resident_tax(salary_inc, social_insurance=0):
    rt = RULES["residentTax"]
    basic = basic_deduction(rt["basicDeduction"], salary_inc)
    taxable = max(salary_inc - basic - social_insurance, 0) // 1000 * 1000
    diff = rt["personalDeductionDifference"]
    if taxable <= 2_000_000:
        adj = min(diff, taxable) * 5 // 100
    else:
        adj = max((diff - (taxable - 2_000_000)) * 5 // 100, rt["adjustmentMinimum"])
    income_levy = max(taxable * rt["incomeLevyPercent"] // 100 - adj, 0) // 100 * 100
    per_capita = rt["perCapita"] if salary_inc > rt["nonTaxableIncomeUpTo"] else 0
    return {"basicDeduction": basic, "socialInsuranceDeduction": social_insurance, "taxableIncome": taxable, "adjustmentDeduction": adj, "incomeLevy": income_levy, "perCapita": per_capita, "total": income_levy + per_capita}


def compute(gross, social_insurance=0):
    inc, ded = salary_income(gross)
    return {"presumedEmploymentReceipts": gross, "employmentIncomeDeduction": ded, "employmentIncome": inc,
            "socialInsurancePaidOnChain": social_insurance,
            "incomeTax": income_tax(inc, social_insurance), "residentTax": resident_tax(inc, social_insurance)}


def monthly_view(receipts, excluded, premiums):
    """What anyone could know at each month end: receipts so far and the tax on them if the
    year ended then (a lower bound of the year's tax)."""
    skip = {e["tx"] for e in excluded}
    rows = []
    for m in range(1, 13):
        end = ts_of(2027 + m // 12, m % 12 + 1, 1)
        so_far = sum(t["amount"] for t in receipts if t["ts"] < end and t["tx"] not in skip)
        si = sum(t["amount"] for t in premiums if t["ts"] < end)
        c = compute(so_far, si)
        rows.append({"monthEnd": f"2027-{m:02d}", "receiptsSoFar": so_far, "premiumsSoFar": si, "incomeTaxIfYearEndedNow": c["incomeTax"]["total"], "residentTaxIfYearEndedNow": c["residentTax"]["total"]})
    return rows


# ---------------- phases ----------------

def assess(out):
    pub = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
    kinds = kinds_from_chain(pub["registry"], pub.get("refundFactory"))
    year_tx = [t for t in transfers(pub["jpy"]) if YEAR_START <= t["ts"] < YEAR_END]

    def kind(a):
        if a == ZERO:
            return "Mint (exchange of cash)"
        return "/".join(sorted(kinds.get(a, {"Unregistered"})))

    residents = [a for a, k in kinds.items() if "Resident" in k]
    si_treasuries = {pub["treasuryPension"].lower(), pub["treasuryHealthInsurance"].lower()}
    premiums = {r: [t for t in year_tx if t["from"] == r and t["to"] in si_treasuries] for r in residents}
    inflows = {r: defaultdict(lambda: {"count": 0, "amount": 0}) for r in residents}
    corp_receipts = {r: [] for r in residents}
    refunds = {r: [] for r in residents}
    for t in year_tx:
        if t["to"] in inflows:
            cat = inflows[t["to"]][kind(t["from"])]
            cat["count"] += 1
            cat["amount"] += t["amount"]
            if "Corporation" in kinds.get(t["from"], ()):
                corp_receipts[t["to"]].append(t)
            elif "Refund contract" in kinds.get(t["from"], ()):
                refunds[t["to"]].append(t)

    claims = {}
    for f in os.listdir(out):
        if f.startswith("claim_"):
            c = json.load(open(os.path.join(out, f)))
            claims[c["resident"].lower()] = c

    result = {"year": 2027, "basis": "public chain data + residents' statements", "rulesNote": RULES["note"], "assessments": {}}
    for r in residents:
        gross = sum(t["amount"] for t in corp_receipts[r])
        excluded = []
        for item in claims.get(r, {}).get("notIncome", []):
            match = [t for t in corp_receipts[r] if t["tx"] == item["tx"] and t["amount"] == item["amount"]]
            if match:  # the statement must point at a real corporate receipt on the chain
                excluded.append({**item, "verifiedOnChain": True, "time": jst(match[0]["ts"])})
        final_gross = gross - sum(e["amount"] for e in excluded)
        result["assessments"][r] = {
            "inflowsByCounterpartyKind": {k: v for k, v in inflows[r].items()},
            "corporateReceipts": [{"time": jst(t["ts"]), "from": t["from"], "amount": t["amount"], "tx": t["tx"]} for t in corp_receipts[r]],
            "socialInsurancePayments": {"count": len(premiums[r]), "amount": sum(t["amount"] for t in premiums[r])},
            "presumed": compute(gross, sum(t["amount"] for t in premiums[r])),
            "refundsRecognisedFromChain": [{"time": jst(t["ts"]), "from": t["from"], "amount": t["amount"], "tx": t["tx"]} for t in refunds[r]],
            "excludedByStatement": excluded,
            "final": compute(final_gross, sum(t["amount"] for t in premiums[r])),
            "monthlyRunningView": monthly_view(corp_receipts[r], excluded, premiums[r]),
        }
    json.dump(result, open(os.path.join(out, "assessment.json"), "w"), indent=2, ensure_ascii=False)
    write_md(out, result)


def write_md(out, res):
    lines = ["# Assessment from public chain data (2027)", "", f"Rules: {res['rulesNote']}", ""]
    for r, a in res["assessments"].items():
        lines += [f"## Resident address {r}", "", "| Counterparty kind | Receipts | Amount (yen) |", "|---|---|---|"]
        for k, v in a["inflowsByCounterpartyKind"].items():
            lines.append(f"| {k} | {v['count']} | {v['amount']:,} |")
        for label in ("presumed", "final"):
            c = a[label]
            lines += ["", f"**{label}:** receipts {c['presumedEmploymentReceipts']:,} → employment income {c['employmentIncome']:,}; "
                      f"social insurance paid on chain {c['socialInsurancePaidOnChain']:,} (deducted); "
                      f"income tax {c['incomeTax']['total']:,}; resident tax {c['residentTax']['total']:,}"]
        for t in a["refundsRecognisedFromChain"]:
            lines.append(f"- refund recognised from public data (paid by refund contract {t['from']}): {t['amount']:,}; not income, no statement needed")
        for e in a["excludedByStatement"]:
            lines.append(f"- excluded by the resident's statement: {e['amount']:,} ({e['reason']}; tx {e['tx']}, verified on chain)")
        if a["presumed"]["presumedEmploymentReceipts"]:
            lines += ["", "| Month end | Receipts so far | Premiums so far | Income tax if the year ended now | Resident tax if the year ended now |", "|---|---|---|---|---|"]
            for m in a["monthlyRunningView"]:
                lines.append(f"| {m['monthEnd']} | {m['receiptsSoFar']:,} | {m['premiumsSoFar']:,} | {m['incomeTaxIfYearEndedNow']:,} | {m['residentTaxIfYearEndedNow']:,} |")
        lines.append("")
    open(os.path.join(out, "assessment.md"), "w").write("\n".join(lines))


def verify(out):
    pub = json.load(open(os.path.join(out, "deployment.json")))["contracts"]
    res = json.load(open(os.path.join(out, "assessment.json")))
    paid = [t for t in transfers(pub["jpy"]) if t["ts"] >= YEAR_END]
    check = {}
    for r, a in res["assessments"].items():
        due_it, due_rt = a["final"]["incomeTax"]["total"], a["final"]["residentTax"]["total"]
        got_it = sum(t["amount"] for t in paid if t["from"] == r and t["to"] == pub["treasuryIncomeTax"].lower())
        got_rt = sum(t["amount"] for t in paid if t["from"] == r and t["to"] == pub["treasuryResidentTax"].lower())
        check[r] = {"incomeTax": {"due": due_it, "paid": got_it, "settled": got_it >= due_it},
                    "residentTax": {"due": due_rt, "paid": got_rt, "settled": got_rt >= due_rt},
                    "payments": [{"time": jst(t["ts"]), "to": t["to"], "amount": t["amount"], "tx": t["tx"]} for t in paid if t["from"] == r]}
    json.dump(check, open(os.path.join(out, "payment_check.json"), "w"), indent=2, ensure_ascii=False)


if __name__ == "__main__":
    {"assess": assess, "verify": verify}[sys.argv[1]](sys.argv[2])
