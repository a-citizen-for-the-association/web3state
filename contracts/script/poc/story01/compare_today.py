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

keys = [("employerAnnualCost", "Employer's annual cost"), ("grossPayToA", "Gross pay to A"), ("premiumsPaidByA", "Premiums paid by A"),
        ("employmentIncomeDeduction", "Employment income deduction"), ("employmentIncome", "Employment income"),
        ("incomeTaxableBase", "Taxable income (income tax)"), ("incomeTax", "Income tax"), ("residentTax", "Resident tax"),
        ("takeHomeAfterPremiumsAndTaxes", "A's take-home after premiums and taxes")]
lines = ["# A's 2027: today vs web3state", "", "| | Today | web3state (run) | Difference |", "|---|---|---|---|"]
for k, label in keys:
    lines.append(f"| {label} | {rows[0][k]:,} | {rows[1][k]:,} | {rows[1][k] - rows[0][k]:+,} |")
lines += [f"| Income tax paid | {rows[0]['incomeTaxPaid']} | {rows[1]['incomeTaxPaid']} | |",
          f"| Resident tax paid | {rows[0]['residentTaxPaid']} | {rows[1]['residentTaxPaid']} | |", ""]
# Decomposition (user decision P34 = (a), 2026-12-05): split the difference into the mechanism
# effect and the rule effect. "Mechanism only" applies the web3state mechanism but excludes the
# employer's former half from employment income (half of the premiums paid on chain), which is
# what today's rules effectively do; the rest is the effect of rule (a).
employer_half_on_chain = web3["socialInsurancePaidOnChain"] // 2
mech = compute(web3["presumedEmploymentReceipts"] - employer_half_on_chain, web3["socialInsurancePaidOnChain"] - employer_half_on_chain)
tax = lambda c: c["incomeTax"]["total"] + c["residentTax"]["total"]
decomp = {"employerHalfFromChain": employer_half_on_chain, "taxToday": tax(today), "taxMechanismOnly": tax(mech), "taxWeb3stateRuleA": tax(web3),
          "mechanismEffect": tax(mech) - tax(today), "ruleEffect": tax(web3) - tax(mech),
          "mechanismDifferencesNotInYen": ["resident tax paid about 1 year earlier (2028-01 instead of 2028-06 to 2029-05)",
                                           "no withholding, year-end adjustment or social-insurance paperwork at the employer",
                                           "premium and tax records are the on-chain transfers; deductions computed from chain data"]}
json.dump({"rows": rows, "decomposition": decomp}, open(os.path.join(out, "comparison.json"), "w"), indent=2, ensure_ascii=False)
lines += ["## Decomposition of the difference in tax (income tax + resident tax)", "",
          f"The employer's former half, read from the chain as half of the premiums paid: {employer_half_on_chain:,}.", "",
          "| Step | Tax | Effect |", "|---|---|---|",
          f"| Today | {tax(today):,} | |",
          f"| web3state mechanism only (employer's half excluded from income, as today) | {tax(mech):,} | mechanism effect {tax(mech) - tax(today):+,} |",
          f"| web3state with rule (a) (all pay is pay; all premiums deducted) | {tax(web3):,} | rule effect {tax(web3) - tax(mech):+,} |", "",
          "Mechanism differences that are not in yen:", ""] + [f"- {d}" for d in decomp["mechanismDifferencesNotInYen"]] + [""]
open(os.path.join(out, "comparison.md"), "w").write("\n".join(lines))
