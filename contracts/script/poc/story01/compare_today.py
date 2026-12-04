"""Compare A's year in web3state (the run) with the same year in today's Japan.

Today's world is computed, not run: the same employer cost, gross pay 300,000 a month, the
employee's half of the premiums deducted from pay, income tax withheld and settled by the
year-end adjustment, resident tax on 2027 income deducted from pay from June 2028 to May 2029.
Same tax rules (tax_rules.json) in both worlds.

Usage: python3 compare_today.py <out_dir>  -> comparison.json, comparison.md
"""

import json
import os
import sys

from tax_office import RULES, compute

out = sys.argv[1]
si = RULES["socialInsurance"]
base = si["standardMonthlyRemuneration"]
pension, health = base * si["pensionPermyriad"] // 10000, base * si["healthPermyriad"] // 10000
employee_half = pension // 2 + health // 2

today = compute(base * 12, employee_half * 12)
a = next(v for v in json.load(open(os.path.join(out, "assessment.json")))["assessments"].values() if v["presumed"]["presumedEmploymentReceipts"])
web3 = a["final"]


def row(world, gross, premiums, c, when_it, when_rt):
    it, rt = c["incomeTax"]["total"], c["residentTax"]["total"]
    return {"world": world, "employerAnnualCost": (base + employee_half) * 12, "grossPayToA": gross, "premiumsPaidByA": premiums,
            "employmentIncomeDeduction": c["employmentIncomeDeduction"], "employmentIncome": c["employmentIncome"],
            "incomeTaxableBase": c["incomeTax"]["taxableIncome"], "incomeTax": it, "residentTax": rt,
            "takeHomeAfterPremiumsAndTaxes": gross - premiums - it - rt, "incomeTaxPaid": when_it, "residentTaxPaid": when_rt}


rows = [
    row("today", base * 12, employee_half * 12, today, "withheld monthly 2027; settled by the year-end adjustment (Dec 2027)", "deducted from pay Jun 2028 - May 2029"),
    row("web3state (run)", web3["presumedEmploymentReceipts"], web3["socialInsurancePaidOnChain"], web3, "paid 2028-01-15", "paid 2028-01-15"),
]
json.dump(rows, open(os.path.join(out, "comparison.json"), "w"), indent=2, ensure_ascii=False)

keys = [("employerAnnualCost", "Employer's annual cost"), ("grossPayToA", "Gross pay to A"), ("premiumsPaidByA", "Premiums paid by A"),
        ("employmentIncomeDeduction", "Employment income deduction"), ("employmentIncome", "Employment income"),
        ("incomeTaxableBase", "Taxable income (income tax)"), ("incomeTax", "Income tax"), ("residentTax", "Resident tax"),
        ("takeHomeAfterPremiumsAndTaxes", "A's take-home after premiums and taxes")]
lines = ["# A's 2027: today vs web3state", "", "| | Today | web3state (run) | Difference |", "|---|---|---|---|"]
for k, label in keys:
    lines.append(f"| {label} | {rows[0][k]:,} | {rows[1][k]:,} | {rows[1][k] - rows[0][k]:+,} |")
lines += [f"| Income tax paid | {rows[0]['incomeTaxPaid']} | {rows[1]['incomeTaxPaid']} | |",
          f"| Resident tax paid | {rows[0]['residentTaxPaid']} | {rows[1]['residentTaxPaid']} | |", ""]
open(os.path.join(out, "comparison.md"), "w").write("\n".join(lines))
