# A's 2027: today vs web3state

| | Today | web3state (run) | Difference |
|---|---|---|---|
| Employer's annual cost | 4,107,780 | 4,107,780 | +0 |
| Gross pay to A | 3,600,000 | 4,107,780 | +507,780 |
| Premiums paid by A | 507,780 | 1,015,560 | +507,780 |
| Employment income deduction | 1,160,000 | 1,260,800 | +100,800 |
| Employment income | 2,440,000 | 2,843,200 | +403,200 |
| Taxable income (income tax) | 1,052,000 | 947,000 | -105,000 |
| Income tax | 53,700 | 48,300 | -5,400 |
| Resident tax | 152,700 | 142,200 | -10,500 |
| A's take-home after premiums and taxes | 2,885,820 | 2,901,720 | +15,900 |
| Income tax paid | withheld monthly 2027; settled by the year-end adjustment (Dec 2027) | paid 2028-01-15 | |
| Resident tax paid | deducted from pay Jun 2028 - May 2029 | paid 2028-01-15 | |

## Decomposition of the difference in tax (income tax + resident tax)

The employer's former half, read from the chain as half of the premiums paid: 507,780.

| Step | Tax | Effect |
|---|---|---|
| Today | 206,400 | |
| web3state mechanism only (employer's half excluded from income, as today) | 206,400 | mechanism effect +0 |
| web3state with rule (a) (all pay is pay; all premiums deducted) | 190,500 | rule effect -15,900 |

Mechanism differences that are not in yen:

- resident tax paid about 1 year earlier (2028-01 instead of 2028-06 to 2029-05)
- no withholding, year-end adjustment or social-insurance paperwork at the employer
- premium and tax records are the on-chain transfers; deductions computed from chain data
