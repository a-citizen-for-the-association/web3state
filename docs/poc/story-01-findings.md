# Story 01 findings: an employee's year, tax computed from public data

**Status:** run 2 done, with social insurance; deepened with today's intermediaries (2026-12-05). The figures below are from run 2. Evidence: [`evidence/story-01-salary-year/`](evidence/story-01-salary-year/README.md). Direction: [`story-direction.md`](story-direction.md), step 1.

**Premise corrected (2026-12-12, [ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)):** the money is the **digital yen**, a Bank of Japan retail CBDC distributed in two tiers (the Bank of Japan issues to banks; banks and licensed exchangers hand it out), not a private stablecoin. No holding cap in the main runs. Private yen stablecoins and bank deposit tokens may not be used for domestic payments. The run's figures do not change; P4, P10, P11, P25, P26, P31 and P40 were rewritten.

**Re-run (2026-12-19)** with the current contracts (the digital yen without admin or roles, ADR 0037; registry with Court and Diet slots, ADR 0038): every amount, tax and balance is identical. Only transaction hashes and gas changed (the year's 99 transfers: 4,911,120 gas, previously 4,904,289; one salary transfer: 48,580, previously 48,511).

**Refund contract (2026-12-19, user):** in the latest run, Y's refund is paid through Y's refund contract, not as a plain transfer. The tax office recognised it from public data, so the presumed and final taxes are the same (income tax 48,300, resident tax 142,200) and A made no statement. Items 16, 34, 35 and 39 describe the earlier runs; see P49.

User decisions for this run: **no withholding** (the employer pays gross); **(a)**: receipts from registered corporations are presumed income, and the resident explains exceptions; the state computes and notifies, and the resident checks and objects; and **social insurance works the same way** (pension spec, Issue 3(a)): the employer's former half of the premiums is part of pay, and A pays the whole premium monthly from A's own address; and **P34 (a)**: all pay, including that half, is employment income, and all premiums are deducted. The run was kept simple on purpose (one employer, rent, shopping, one refund). This list does not draw conclusions. It collects every difference and insight found, for the dialogue that builds the story.

Each item is marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration: inferred from the run, not tested).

**How to read:** part A shows today's version of the same year with every intermediary; section 0 lists the paradigm shifts that follow from it (P1–P50, by area); sections 1–11 are the procedural findings of the first version (items 1–59). Part A and section 0 were added after the user pointed out that the first version missed the most important one: **banks drop out of ordinary people's money flows** (see "Why this was missed" in [`story-direction.md`](story-direction.md)).

## A. Today's version of the same year: every intermediary

Before comparing, this is how A's year works in today's Japan. The run removed all of the middle column silently; this table is where the paradigm shifts come from.

| Flow in the run | Today: who stands in between | Rough cost today, and who pays | In the run |
|---|---|---|---|
| Salary ×12 | Employer's bank → interbank clearing (全銀システム, settled through BOJ-NET) → A's bank; payroll software or outsourcer; the employer's withholding work | Transfer fees of about 0–600 yen each (≈ up to 7,000 a year); payroll processing of several hundred to over 1,000 yen per employee per month (≈ 5,000–15,000 a year). Paid by the employer | 12 direct transfers |
| Withholding, year-end adjustment, salary report, withholding slip | Employer's payroll staff, tax accountant (税理士) or labour-and-social-security consultant (社労士), payroll vendor; eLTAX/e-Tax filing | Staff time and outsourcing fees. Paid by the employer | None |
| Rent ×12 | A's bank → landlord's or management company's bank (or direct debit); rent-guarantee company; income proof (withholding slip) at signing | Transfer or debit fees of about 100–400 yen each; guarantee fees (often around half a month's rent at signing plus an annual fee). Mostly paid by the tenant | 12 direct transfers |
| Shopping ×48 | Card, QR or e-money: card issuer, acquirer, international brand, payment processor | Merchant fees of about 2–3.5% (≈ 24,000–42,000 a year on A's 1.2 million). Paid by the shop, built into prices | 48 direct transfers |
| Refund ×1 | Card network reversal (chargeback rules) | Included in the above | 1 refund through the shop's refund contract (A's request, Y's acceptance) |
| Opening cash | ATM network, cash transport, printing and minting of cash | Social cost of cash, spread across banks and shops | 1 exchange (mint) |
| Income tax and resident tax | Tax-payment slips printed and mailed; banks, convenience stores or Pay-easy collect; the city's designated bank (指定金融機関); matching | Collection fees paid by the tax body per slip, plus printing, mailing and matching staff. Paid by the public | 2 direct transfers to treasuries |
| Social insurance ×12 | The employer deducts the employee's half, adds its own half and remits monthly to the pension service and the health insurer; annual remuneration and change reports; enrolment and leaving notices | Staff time or outsourcing. Paid by the employer | 24 direct transfers from A |
| Statistics and certificates | Wage surveys; income or tax certificates issued at city counters | Survey and counter costs. Paid by the public | Readable from the chain |

On chain, the year's 98 transfers plus the refund (request and acceptance) used 5,082,206 gas in total. On today's low-cost chains that is roughly a yen or less per transfer, so on the order of 100 yen for the whole year, depending on the chain. All cost figures in this table are rough orders of magnitude from general knowledge, to be sourced before the paper (see "Sources to verify").

## 0. Paradigm shifts

### 0.1 Banks drop out of each payment (they stay at the gate: see 0.13)

P1. [O] No bank took part in any of the year's 99 transfers: salary, premiums, rent, shopping, refund or tax. Each salary transfer cost 48,580 gas, paid to the chain (its validators or operator), not to a bank (`gasUsed` in `actions.jsonl`). *Note (2026-12-12): the run simplified two exchanges as mints: A's opening 300,000 in cash (with no yen cash, read it as an initial balance, [ADR 0036](../decisions/0036-no-yen-cash.md)) and employer X's 5,000,000 of customer receipts. In the two-tier model both pass through a bank or a licensed exchanger (0.13). "No bank took part" holds for the 99 payments, not for money entering the chain.*
P2. [C] **Fee revenue moves from banks to the chain.** Today companies pay banks for every payroll and supplier transfer (often a few hundred yen per transfer to another bank). Municipalities also pay banks for collecting taxes and for acting as their designated bank (指定金融機関); banks have been raising these fees and some have withdrawn from the role. Here the employer paid salary and the treasury received tax directly. The cost per transfer becomes the chain fee: roughly a yen or less on today's low-cost chains, depending on the chain chosen.
P3. [C] **Bigger than fees: deposits.** The salary account is the base of a bank's cheap, stable retail deposits, which fund its loans, and net interest income is the main revenue of Japanese banks. If salaries land in wallets instead, retail deposits leave banks, their funding shrinks, and so does the credit they can create. Central-bank digital currency debates raise the same concern; holding limits have been proposed for a digital euro for this reason.
P4. [C] **Where the money ends up: on the central bank's balance sheet.** The digital yen is the Bank of Japan's liability. When people turn deposits into digital yen, their bank pays the Bank of Japan out of its reserve account, so banks lose the funds as well as the customer, one for one. They must replace that funding: borrow from the Bank of Japan, raise money from investors, or pay interest to win deposits back. The digital yen pays no interest, so the margin on it is the Bank of Japan's seigniorage, which flows to the national treasury (国庫納付金), not to banks or private issuers. *(The first version assumed private stablecoins, where the outcome depended on their reserves; that question no longer arises.)*
P5. [C] **The main bank's information monopoly ends.** Today the bank that receives the salary sees the person's cash flow and uses it for lending (housing loans) and cross-selling (cards, funds, insurance). Here anyone shown the address can see the income (items 18, 48). Any lender can compete, and credit assessment can use public data.
P6. [C] **Identity checks move from banks to the state.** Banks today carry the cost of identity checks and anti-money-laundering on account opening. Here identity is the municipality's `ResidentLink`. Banks' compliance cost falls, and so does their role as gatekeeper. What banks must still check is open (P43).
P7. [C] **Once the money is legal tender, the choice of chain becomes a question about the currency.** Paying chain fees is inherent in using a chain; compared with today's bank fees they are far lower (P2). What matters is who sets the chain's rules and how fees behave: on a global chain used directly, Japan cannot set its rules and fees can spike with worldwide congestion. A national L1 would fix both but let the state control the record it is meant to be watched by. The premise is therefore a globally shared security layer with a national rule layer on top: an L2 on Ethereum or a Polkadot parachain ([ADR 0034](../decisions/0034-layered-chain-premise.md)). *(Rewritten 2026-12-12; the first version said fee revenue "flows abroad", which overstated a cost inherent in the premise.)*
P8. [C] **Payday can disappear.** When a transfer costs almost nothing, wages can be paid daily or continuously; monthly pay is partly a product of batch bank transfers. Combined with the running tax figure (item 7), tax could be settled per payment.
P9. [C] **Industries around bank payments shrink:** the interbank clearing network (全銀システム), payroll outsourcing, ATMs and cash logistics (there is no yen cash, [ADR 0036](../decisions/0036-no-yen-cash.md)), branch networks, salary-advance services, and bank jobs. Companies' accounting work of matching bank statements to invoices is automated by the chain.
P10. [C] **New risks:** the digital yen cannot fail the way a private issuer can, so issuer risk and deposit insurance stop mattering for it. The new risk is a **digital bank run**: with no holding cap, deposits can move into digital yen instantly, so a run on a bank is faster than today. Monetary policy that works through bank lending may weaken, and the Bank of Japan must supply base money more directly (P40).
P11. [C] **Today's precursors:** Japan has allowed salary payment to licensed fund-transfer accounts since April 2023 (給与のデジタル払い), yen stablecoins began to be issued in 2025, and the Bank of Japan has run a CBDC pilot since April 2023. web3state skips the private options and makes the central bank's own digital money the default.

### 0.2 Card and QR payment networks drop out of shopping

P12. [O] A's 48 purchases went from A's wallet straight to Y, and Y received the full 25,000 each time. [C] Today about four in ten purchases in Japan are cashless (cards, QR, e-money), and the shop pays about 2–3.5% to the networks, built into prices. On A's 1.2 million that is roughly 24,000–42,000 a year. Removing it changes retail margins and prices.
P13. [C] **A card does four things besides moving money.** In web3state each must disappear or be rebuilt:
- short credit (pay next month): the digital yen is debit;
- points and rewards, which are paid for by the merchant fees;
- chargeback and fraud protection;
- purchase data held by the card company, which today feeds marketing. Here it becomes public at the address level, which links to step 2 (shopping).
P14. [C] Part of today's card fees goes to international brands abroad. Direct payment can keep that money in the country, or send it abroad if the chain is run from abroad (P7).

### 0.3 The employer stops being the state's administrative arm

P15. [O] Employer X did no administrative work on the state's behalf all year. [C] Japan routes tax through employers: withholding, resident tax deducted from pay (特別徴収), year-end adjustment. Social insurance and employment data follow the same route. Most employees therefore never file a tax return. Ending withholding ends this model, and **the state deals with each person directly**.
P16. [C] **Tax becomes visible.** A paid 190,500 in tax at once and 84,630 in premiums every month (1,206,060 a year, about 29% of gross pay), all out of their own wallet, instead of losing it silently from each payslip. This is likely to raise taxpayers' scrutiny of public spending and their political engagement, and also resentment and resistance to tax. It is a political shift, not only an administrative one.
  - **Decided (2026-12-12): (c).** Visibility depends on payment design, not on the chain: auto-pay that resembles withholding would hide tax again. Tax and premiums are paid automatically, but every payment must show a statement of what is paid and what it funds. This keeps the claim testable against the fiscal-illusion literature (Puviani 1903; Buchanan; Finkelstein 2009; Chetty, Looney & Kroft 2009). The employer's former half of premiums, invisible even on today's payslip, also becomes visible.
P17. [C] **Privacy turns around: from a few institutions to every counterparty.** Today a few institutions each see one slice deeply: the bank sees the account, the card company purchases, the employer salary and family details (collected for withholding and year-end adjustment), the city income. In web3state the employer no longer collects family details, and no public ledger names anyone. But **every counterparty learns the other party's address, and with it the whole history**: employer X, A's landlord and every shop A pays can see A's rent, shopping, medical payments, donations and transfers to family, and can infer family details. With no yen cash, only the cash-like zone (ADR 0031) stays unrecorded. **Decided (user, 2026-12-13, [ADR 0039](../decisions/0039-public-transactions-premise.md)): (a).** Public addresses and transactions are a premise of using a blockchain as the base of society, a matter of choice that this project makes. A party that knows the link between an address and a person and misuses it (beyond the transaction, e.g. for hiring, tenancy or pricing, or by selling the link) is punished severely by law. Known limits of deterrence: misuse is hard to detect and prove, disclosure is irreversible, and firms abroad are hard to reach. *(The first version said "salary is visible at the address level, but family details stay hidden from the employer", which understated the change.)*

### 0.4 Professions and services built on today's flow

P18. [C] **Payroll software and outsourcing lose their core.** Their core is withholding tables, year-end adjustment, statutory reports and resident-tax updates, and it disappears. What remains is computing gross pay (hours, allowances) and sending it.
P19. [C] **Tax accountants and social-insurance consultants move toward individuals.** Corporate year-end work shrinks. New demand comes from deduction statements, disputes over the presumption, and people with several incomes. "Personal tax assistant" apps working on public data become possible.
P20. [C] **Credit bureaus lose their moat.** Their value today is repayment histories reported by members, plus income that applicants declare without proof. Income becomes provable from the chain, and so does repayment if loans are on the chain. Credit scoring becomes open competition on public data, and anyone can do it: lenders, and also landlords and employers.
P21. [C] **Rental housing changes.** Today's rental market runs on rent-guarantee companies (used in roughly 80% of new leases), management companies collecting rent, and income proof at signing. In the run, A's 12 rent payments on the due date are visible to anyone, which is a verifiable rent history. Guarantee risk can be judged from it, and the landlord's collection cost falls. B's rent income also becomes visible (item 30).

### 0.5 The public sector's back office

P22. [C] **The tax-collection back office disappears.** This covers printing and mailing payment slips, collection agents (banks, convenience stores, Pay-easy), designated banks, receiving salary reports (eLTAX) and statutory reports, and matching payments. Public costs and jobs move to handling disputes and maintaining the rules.
P23. [C] **Income certificates are replaced, and the year's delay ends far beyond tax.** Today income and tax certificates are issued at city counters for loans, daycare and housing. Many public charges and benefits are set from last year's resident-tax income: daycare fees, scholarships, public-housing rent, medical co-payment tiers. All of them inherit the one-year delay. With income on the chain, they can follow current income.
P24. [C] **Statistics become full counts.** Wage statistics today come from surveys. The improper surveying of the monthly labour survey (毎月勤労統計調査), uncovered in 2019, led to benefits being underpaid. Chain data gives monthly figures for everyone, with no sampling.

### 0.6 New intermediaries replace the old ones

P25. [C] **Intermediaries are replaced, not removed:** banks and licensed exchangers that hand out the digital yen and take it back (the second tier), exchangers for foreign currency in and out, wallet providers, key custody and recovery services, chain operators (P7), chain-analytics firms and indexers (the tax office's script is itself an indexer), and tax apps.
P26. [C] **The "main bank" becomes the "main wallet".** Whoever provides the wallet A uses every day sees A's behaviour first and can sell services on it. That could be banks, telecom or platform companies, or the state. The money in every wallet is the same digital yen (deposit tokens and private stablecoins are not used for domestic payments), so wallet providers compete on service, not on whose money they hold. The risk of concentration moves; it does not disappear.
P27. [C] **Key management becomes a basic life risk.** Losing the key is like losing the salary account. The design has successor and suspension paths (ADR 0032), but everyday recovery services will become an industry.
P28. [O] The tax office's assessment used only public logs. [C] Anyone can run the same analysis, so private firms can profile addresses at scale. This is a new industry and a new risk, and **the state loses its monopoly over its own tax data**.

### 0.7 Information

P29. [C] **The slices of information merge.** Today each party holds one slice: the bank (salary), the card company (purchases), the employer (family), the city (income), the credit bureau (loans). On the chain, money flows form one public layer and the slices merge. Power from information moves from those who hold data to those who analyse it.
P30. [O] Anyone can reproduce the assessment from public data. [C] The state's computation becomes auditable by citizens, which is a new form of accountability.

### 0.8 Sovereignty

P31. [C] **Where the payment economy's money goes is decided in three places:**
- card brands abroad and foreign clouds, today;
- chain operators, in web3state (P7);
- the money that is accepted. Foreign, for example US-dollar, stablecoins could compete with the yen. Only the digital yen may be used for domestic payments ([ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)); enforcing that off-chain is the policy lever.

### 0.9 Consumer protection

P32. [O] Y's refund was accepted voluntarily by Y (through its refund contract in the latest run); there is no chargeback. [C] Payments cannot be reversed, so protection moves from the payment networks to the shop's goodwill, the law and the courts. A fraud victim cannot reverse a payment. Suspension (ADR 0032) helps against key theft, but not against being cheated.

### 0.10 Social insurance leaves the employer too (run 2)

P33. [O] A made 24 premium transfers (pension 658,800, health insurance 356,760). Each transfer is the contribution record (pension spec), so records cannot be lost. The tax office deducted the premiums automatically (1,015,560). For employees the largest deduction needs no paperwork, which revises item 11.
P34. [O] **The design interacts with today's tax rules in a way only the run showed.** The employer's cost is the same in both worlds (4,107,780), but A's taxes are 15,900 lower (`comparison.md`). The employer's former half is now pay, so the employment income deduction also applies to it (+100,800). [C] Across all employees this lowers tax revenue.
  **Decision (user, 2026-12-05): (a), accept it.** All pay is pay, and all premiums are deducted. web3state is built from zero, so keeping today's figures has no design value, and no hidden "employer's half" category is left in the tax rules. To keep the comparison honest, `comparison.md` now splits the difference: the mechanism effect is 0 and the rule effect is −15,900. The other mechanism differences are not in yen: the timing of resident tax, the employer's paperwork, and the on-chain records. **Open design point:** the thresholds keyed to total income (basic-deduction tiers, spouse and dependant limits, the resident-tax exemption line, daycare fees and other income-based charges) are to be recalibrated for rule (a), because the same life now shows about 400,000 more total income.
P35. [O] A now sees the full cost of their employment (4,107,780) and the full premium (1,015,560). Today the employer's half is invisible to the employee. [C] The true cost of labour becomes visible. Premiums of about a quarter of gross pay, paid from A's own wallet, strengthen P16.
P36. [C] **The premium base is an open design point.** Once the employer's half is folded into pay, computing premiums on the new pay would raise them, a circular effect. This run kept the base at 300,000 to compare like for like.
P37. [C] **The employer's social-insurance paperwork disappears:** monthly deduction and remittance, the annual remuneration report (算定基礎届), change reports (月額変更届), and enrolment and leaving notices. The last can be read from the mint and burn of the employee ID (`EmployeeID`). Whether someone is covered, which depends on working hours, stays off the chain.
P38. [C] **Unpaid premiums are more dangerous than unpaid tax.** Premiums fall due every month, and missing them can leave a gap in health cover and in access to medical care. Withholding guarantees payment today. Without it, reminders or automatic payment are needed.

P39. [C] **Actual expenses instead of an estimate (candidate, raised by the user).** The employment income deduction exists because employees' expenses cannot be seen (the 1985 Ōshima case rested on this). In web3state, every payment A makes is on the chain, so who was paid, when and how much is exact. Whether a payment is a work expense or a living cost is not visible; rent and food are living costs. Payments whose purpose follows from the payee's registered kind (a training provider, for example) could be deducted as actual expenses. Going further could reopen the estimated deduction itself.

### 0.12 Credit creation (thesis agreed with the user, 2026-12-05)

P40. **Thesis.** In web3state, the mechanism that automatically gathers deposits in banks through salaries disappears. The money is the digital yen, the Bank of Japan's own liability, and banks' deposit tokens are not used for payments; with no holding cap, bank credit creation leaves the domain of ordinary people's transactions. Credit, meaning the allocation of money, then moves to two places: investment, where those raising money explain what they will invest in, in detail and correctly, and collect money from people who are convinced; and direct money supply by the state (the central bank). In the domain of large-value transactions, supervised bank credit creation may remain.
- **How the thesis was reached.** The user expected credit creation to change: today whoever has authority over banks uses the credit that gathered deposits give, and in web3state that structure disappears, so credit would be raised by explaining investments to society. Claude added three conditions:
  - Banks create deposits by lending; they do not lend out deposits (Bank of England, 2014). So the real question is whose liabilities circulate as money.
  - Credit creation leaves only if three things all hold: full 1:1 backing; reserves that are not bank deposits; and no bank deposit tokens on the registry's list of accepted stablecoins (ADR 0015, 0031). That is a policy choice, related to full-reserve or narrow banking (the 1933 Chicago Plan; the Swiss sovereign-money referendum, rejected in 2018).
  - Bank credit also made the money supply elastic. Someone, the state or the central bank, must supply base money instead.
- **Premise corrected (2026-12-12, [ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)).** The money is the digital yen, not a stablecoin. The first two conditions now hold by construction (a central bank liability needs no backing), and the third holds because deposit tokens may not be used for domestic payments. What remains is a choice: **no holding cap** (the main runs). The capped case, which the ECB and the Bank of Japan assume to protect bank funding, is the comparison and the main counter-argument.
- **To verify before the paper:** the money-creation literature (Bank of England 2014 and related), the Chicago Plan, the Swiss Vollgeld referendum, and the narrow-banking and CBDC literature on bank disintermediation.

### 0.11 People, group by group

| Group | Gains | Losses or new burdens |
|---|---|---|
| Employee (A) | Invisible costs disappear; tax computed and checkable at any time; family details stay hidden from the employer | Tax paid as one visible bill; saving for tax and keeping keys safe are A's own job; salary visible at the address level |
| Small employers | The largest administrative relief | Payroll visible to employees and competitors |
| Large employers | Payroll departments shrink | The employer no longer holds employees' tax and family information |
| Shops | About 2–3.5% in fees saved | Card credit that boosted sales is gone; refunds and fraud must be handled by the shop itself |
| Landlords | Verifiable rent history, cheaper collection | Rent income visible |
| Banks and their staff | Possible new roles: handing out the digital yen (second tier), wallets, lenders using public data | Fees, deposits and the information monopoly lost |
| Card companies, payroll vendors, tax and social-insurance professionals, credit bureaus, guarantee companies, collection agents | Pivots toward individuals and public-data services | Core value shrinks |
| Public back-office staff | Work moves to disputes and rule maintenance | Collection and matching work disappears |
| People not on the chain | Not in this run | Today's elderly learning wallets is out of scope (a transition problem, [ADR 0036](../decisions/0036-no-yen-cash.md)). People who cannot operate a wallet in any generation (dementia, some disabilities, children): in scope later as delegation (guardianship credential, public actions) and allowance (capped sub-wallet, tap card) |

### 0.13 Banks in the two-tier digital yen (2026-12-12)

In the two-tier model, **banks drop out of each payment but stay at the gate where money enters and leaves.** This section gathers what was spread over P1–P11, P25, P26 and P40.

P41. [C] **What banks lose:**
- fees on each transfer (P2);
- cheap retail deposits from salary accounts, and with them funding and lending capacity (P3, P4);
- the main bank's view of customers' cash flow (P5);
- interbank clearing, much branch work, and payroll and collection services (P9).

P42. [C] **What banks keep or gain:**
- **the gate between the tiers:** only banks obtain digital yen from the Bank of Japan and return it, against their reserve accounts. Every yen in a wallet came through a bank, directly or through a licensed exchanger that a bank supplies;
- **foreign currency in and out:** exchanging foreign currency, including visitors' foreign cash, and digital yen. *(The first version said ATMs may survive as yen cash exchange points; there is no yen cash, [ADR 0036](../decisions/0036-no-yen-cash.md).)*
- **interest-bearing deposits:** the digital yen pays no interest, so people who want interest deposit it in a bank, and banks compete on the rate;
- **lending,** including the large-value domain where supervised credit creation may remain (P40), with credit assessment that can use public chain data (P5);
- **wallets and services** (P26), in competition with non-bank providers.

P43. [C] **Open points:**
- **Identity checks and anti-money-laundering.** Real two-tier CBDC designs put these on the intermediaries. In web3state, identity is `ResidentLink` and flows are public (P6). What banks must still check, for example the source of a large foreign-currency exchange, is not decided.
- **Funding when deposits leave.** Banks can borrow from the Bank of Japan (against what collateral, at what rate?), raise money from investors, or pay interest. This is the base of P40 and is not designed yet.
- **A digital bank run** (P10). With no holding cap, what stops a run on one bank, and can the Bank of Japan lend as the last resort fast enough?
- **Who pays for the second tier.** Today banks bear the cost of distributing banknotes and recover it through deposit income. Without that income, who pays for exchange and wallets? (With no yen cash, [ADR 0036](../decisions/0036-no-yen-cash.md), banknote distribution itself disappears.)

### 0.14 Other mechanisms the digital yen changes (2026-12-13)

Beyond banks, making the money a Bank of Japan liability changes several mechanisms. Three items on Claude's list were decided separately: the critique of programmable legal tender ([ADR 0037](../decisions/0037-programmable-money-limits.md), with the Court and Diet contracts of [ADR 0038](../decisions/0038-court-and-diet-contracts.md)), whether to keep cash ([ADR 0036](../decisions/0036-no-yen-cash.md): no yen cash), and offline and disaster payment (out of scope, ADR 0036). The rest are recorded here. Each is stated against today's baseline. Magnitudes are hypotheses to test, not results.

P44. [C] **The Bank of Japan's balance sheet becomes the allocator of credit.** When people move deposits into digital yen, their bank pays out of its reserve account at the Bank of Japan. The Bank of Japan's liabilities shift from reserves to digital yen. Its balance sheet grows only if it then lends to banks or buys assets.
- **Today's baseline:** after quantitative easing, Japanese banks hold very large excess reserves (several hundred trillion yen), and the Bank of Japan holds about half of all government bonds. So banks can pay a first wave of deposit outflow out of excess reserves, without selling bonds or borrowing. The pressure starts only beyond that.
- **Beyond that,** banks must borrow from the Bank of Japan, sell government bonds, or raise funds elsewhere. If the Bank of Japan fills the gap by lending or buying assets, **its choice of collateral and assets becomes the allocation of credit**: it decides which banks, loans and bonds are funded. This is the other face of P40's "direct supply by the state", and the standard critique of the Chicago Plan. It also ties the government bond market more closely to the Bank of Japan. That raises the question of monetary financing and of the Bank of Japan's independence (backlog).

P45. [C] **The floor on interest rates is fixed at zero.** The digital yen pays no interest and has no holding cap. So a bank cannot pay depositors much below zero: they would move to digital yen.
- **Today's baseline:** cash already sets such a floor. From 2016 to 2024 the policy rate was −0.1%, but ordinary deposit rates stayed at or above zero, because people could hold cash instead. Holding cash has costs (storage, theft), so the floor is slightly below zero.
- **In web3state** there is no yen cash, and holding digital yen costs nothing, so the floor is exactly zero and firmer. In principle, abolishing cash would have allowed negative rates on the money itself, but the closed list ([ADR 0037](../decisions/0037-programmable-money-limits.md)) excludes negative interest on holdings. **The zero floor is therefore a deliberate choice of this state.** The price is a weaker monetary-policy tool in deep recessions.

P46. [C] **The price of credit starts to reflect its real cost.** *(Rewritten 2026-12-19 after the user's correction; the first version called small firms "the main weak point by group", repeating a standard central-bank and banking-industry argument without examining its premise.)*
- **Today**, salary deposits gather in banks at almost no interest. That cheap funding lowers the cost of lending out of sight: it is a hidden subsidy from depositors to borrowers.
- **In web3state**, banks must win deposits with interest and with the strength of what they lend to. A bank that finds good borrowers can pay savers more and attract more deposits. Nothing in the design prevents this.
- **What changes** is that loans become priced at the real cost of funding. Loans that work at that cost continue; loans that worked only because deposits were nearly free become visible as such. That is the surfacing of how today's deposits are used, not a defect of the new system.
- **Small firms and mortgages:** both are mostly bank-funded in Japan. Small firms also gain: their cash flow is visible on the chain, so credit assessment is faster and cheaper (P5), and lenders other than banks can assess them on the same data. Public lenders and credit guarantees remain available.
- **Open magnitude:** how far deposit rates and loan rates settle is a hypothesis for the paper (central bank studies give a wide range), not a result.

P47. [C] **Payment companies become wallet providers.** Fund-transfer businesses (e.g. PayPay), prepaid e-money (e.g. Suica, under the prepaid payment instruments rules) and yen stablecoin issuers (e.g. JPYC) can no longer hold domestic-payment balances as their own liability ([ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)). This extends P26.
- **What they lose:** the float (income on customers' balances) and part of merchant fees (0.2).
- **What they keep:** the interface. They compete as wallet providers on service. A Suica-like tap card becomes the way to use a digital yen wallet, including the capped allowance wallets of [ADR 0036](../decisions/0036-no-yen-cash.md).
- **Open:** loyalty points. Points are not yen, but large point systems work like a private currency. It is not decided whether they count as "other money tokens" banned for domestic payments.

P48. [C] **Seigniorage grows; deposit insurance shrinks.**
- **Seigniorage:** the Bank of Japan pays nothing on the digital yen and earns on the assets behind it. The margin goes to the treasury (P4).
  - Today the base is banknotes (around 120 trillion yen). With digital yen, the base is whatever people hold, which can be larger.
  - The base includes **digital yen held abroad** ([ADR 0035](../decisions/0035-digital-yen-held-abroad.md)), as US dollar cash held abroad earns seigniorage for the United States.
  - One design option: fund the second tier (exchange and wallets, the open point in P43) from this seigniorage.
- **Deposit insurance:** digital yen carries no credit risk, so it needs no insurance. Deposits left in banks stay insured, but the insured base shrinks with them. The risk shifts to how fast deposits can run into digital yen (P10, P43).

### 0.15 A payment's type shown by the contract that pays it (2026-12-19)

P49. [O] **Refunds through a refund contract need no statement.** At the user's suggestion, Y opened a refund contract (deployed and registered by a public refund-contract factory). A requested the refund citing the 7/12 purchase; Y accepted; the 5,000 came from the refund contract. The tax office labelled it "Refund contract" from public registry data and left it out of income, so the presumed tax was already final and A made no statement (`assessment.md`). [C] The same idea generalises: **the contract that pays shows what kind of payment it is**: salary from a payroll contract, refunds from a refund contract, expense reimbursements from an expense contract. Shops and employers adopt these as standards; nothing is prohibited. Presumption errors shrink, and residents' statements become rare exceptions (items 16, 34–36, 39). The refund contract can also carry a dispute procedure, a partial answer to the lack of chargebacks (P32).

### 0.16 Purchase data opens to makers and consumers (raised by the user, 2026-12-19)

P50. [C] **Purchase data stops being the retailer's monopoly, and makers and consumers meet directly.** Today the supermarket holds purchase data; makers see it only indirectly, for example by buying ID-POS data. Suppose a payment app records which products were bought, through a contract at checkout. Then anyone can see, by address, who buys which products, without knowing who the person is.
- **Makers** find their loyal customers on the chain at once, and can send thanks, coupons or benefits straight to those addresses without collecting names or postal addresses. Small makers see the same data as large ones.
- **Consumers** can prove with a signature that "this address is a loyal customer of this maker" and claim recognition. Today a consumer cannot even take their own purchase history away from a retailer.
- Today's point programmes link item-level purchases to names; here the link is to an address only.
This is a state that did not exist before: makers and consumers become more equal, and new relationships can grow from it. **New challenges** (to be settled in story step 2):
- who decides whether items are recorded: let the consumer choose per purchase or category, since some items reveal health (medicines);
- competitors can see a maker's loyal customers too: the competition moves onto shared data;
- price discrimination by address history is possible without knowing the person, which the misuse law of [ADR 0039](../decisions/0039-public-transactions-premise.md) (aimed at parties who know the link) does not yet cover.
Step 2 (shopping) will run this as a PoC: an item-recording checkout contract, a maker finding loyal addresses, and a benefit sent to them.

## Sources to verify (before the paper)

- Interbank transfer fees and the 2021 change to the interbank fee system (全銀ネット; the internal fee of 62 yen).
- Fees paid by local governments to designated banks and collection agents, their recent rises, and banks withdrawing from the designated-bank role.
- Japan's cashless payment ratio (about 4 in 10 in 2024, Ministry of Economy, Trade and Industry) and merchant fee levels.
- Share of new leases using rent-guarantee companies (about 80%).
- Net interest income as the share of Japanese banks' revenue; holding limits proposed for the digital euro.
- Japan's rules on stablecoin reserves (amended Payment Services Act, 2023), digital salary payment (from April 2023), first yen stablecoin issuance (2025), and the Bank of Japan's CBDC pilot (from April 2023) and its design papers on two tiers and holding limits.
- The 2019 improper surveying of the monthly labour survey and its effect on benefits.
- Chain fee levels on low-cost chains, for the chain finally chosen.
- For 0.14: the Bank of Japan's current-account balances and excess reserves, its share of government bonds, and banknotes in circulation; retail deposit rates during the 2016–2024 negative policy rate; central bank studies of deposit outflow to a CBDC and its effect on lending (BIS, ECB, Bank of England); small firms' dependence on bank loans and the floating-rate share of housing loans; the legal categories of fund-transfer businesses and prepaid payment instruments.
- For the narrative (scene 3): the 2007 pension-record problem (about 50 million unmatched records).
- For the paper summary: the speed of the 2023 Silicon Valley Bank run; remedies for bank-transfer fraud in Japan (the 2007 victim-relief act, 振り込め詐欺救済法, freezing recipient accounts).

## 1. How the year ran

1. [O] One ordinary year needed no tax-specific contract. The registry, resident and corporate registrations, the digital yen and two treasuries were enough.
2. [O] The tax office computed the tax from public logs only: `Registered` events (which addresses are corporations or residents) and `Transfer` events. It did not read the actors' own action log.
3. [O] Paying tax was two plain transfers. The sender address identifies the taxpayer and the treasury address identifies the tax, so no payment slip (納付書) number is needed.
4. [O] The run is deterministic, so anyone, including A, can recompute the assessment from the chain and the published rules file.
5. [O] Ordinary life never touched the transfer cap of ADR 0031, because everyone involved was registered.

## 2. Resident tax and year-end adjustment

6. [O] The resident tax was fixed right after the year ended. The city did not have to wait for employers' salary reports (給与支払報告書, due 31 January today). A paid on 2028-01-15, about half a month after the year. Today resident tax is assessed in June of the following year and paid from June onwards, 6–17 months after the income was earned.
7. [O] The month-by-month view shows, at any month end, the tax on the income earned so far. For example, at the end of June 2027 the figures are income tax 0 and resident tax 44,300. Someone leaving their job in June would know exactly what they owe.
8. [C] This removes the root cause of the familiar problem of a heavy resident-tax bill in the year after leaving a job or losing income, as long as payment follows soon after. It also makes monthly pay-as-you-go possible.
9. [C] Income tax and resident tax came from the same data at the same moment. Today they run through separate channels: the tax office (withholding slips, tax returns) and the city (employers' salary reports). The duplicated reporting disappears.
10. [O] The employer did nothing tax-related all year. No withholding calculation, no monthly remittance of withheld tax, no year-end adjustment, no withholding slip (源泉徴収票), no salary report to each city.
11. [C] The real job of today's year-end adjustment is applying deductions (life insurance, dependants, housing loans). (Run 2: social-insurance premiums, the largest deduction for employees, are on the chain and were deducted automatically; see P33.) The run had no other deductions. That data is not on the chain, so deductions still need statements to the tax office, or tokenized insurance and loans (BACKLOG). The paperwork moves from the employer to the resident and the tax office. It does not disappear until that data is on the chain.
12. [C] For a simple employee, the tax return (確定申告) disappears. The tax office sends the result and the resident objects only if it is wrong, so filing becomes "assessed by default".

## 3. Employee A

13. [O] A received the full 342,315 every month, so A had more money to spend during the year than with withholding.
14. [O] A paid 190,500 in tax at once in January, about 0.56 months of gross pay. A could afford it here because A's spending was modest (1,237,220 balance before paying).
15. [C] Without withholding, saving for tax becomes A's own responsibility. Today withholding works as forced saving. People with little savings risk being unable to pay.
16. [O] *(Earlier runs; in the latest run the refund came through Y's refund contract and no statement was needed, P49.)* A made one statement (the refund). It is a small new burden, but it pointed at a real transaction, so the tax office could check it on the chain without paper receipts.
17. [C] A can check their own tax at any time, and can prove that the employer actually paid the salary. Evidence in unpaid-wage disputes is on the chain.
18. [C] A can prove income to a landlord or lender by showing their address, instead of a withholding slip or tax certificate. In the other direction, anyone who knows A's address can see A's salary (address exposure, noted briefly).

## 4. Employer X

19. [O] X's whole payroll job for the year was 12 transfers.
20. [C] This is a large cut in administrative cost, especially for small businesses.
21. [C] Payroll becomes visible. X's total payroll and each address's salary can be seen. This may push pay transparency forward, and it may also cause friction among employees and with competitors.
22. [C] Employers stop being tax collectors. The state loses one of today's most reliable collection channels: a few dependable withholding agents instead of many individuals.
23. [O] X's and Y's own income (sales) was not assessed. Corporate tax is outside this run.

## 5. Tax office and city

24. [O] Every resident was assessed in one pass. Both A and B appeared automatically, so assessing the whole population in one batch is feasible.
25. [O] Matching payments to taxpayers was automatic, by sender address and treasury.
26. [C] The cost of collecting and matching statutory reports disappears. New work appears: handling residents' statements and maintaining the presumption rule.
27. [C] The assessment can be addressed to the resident's address. The name is needed only for notices and for collecting from someone who does not pay.
28. [C] Wage statistics for the whole population become available monthly, without surveys.
29. [C] The risk of unpaid tax moves from a few employers to many individuals. The balance is visible, so the collectible amount is known, but seizing digital yen requires a mechanism that has not been designed.

## 6. Other people

30. [O] Landlord B's 960,000 of rent is visible on the chain, but rule (a) did not count it, so B's assessment was 0. The data exists; the rule does not capture it. Today rent income also depends on B filing a return.
31. [C] Regular payments from residents to residents (the same 80,000 every month) are easy to spot afterwards. The tax office could flag them for review, in line with "check afterwards".
32. [O] Anyone can see that A's address pays Y every week. Y's sales from residents can also be seen.
33. [C] From one known address, the addresses of A's employer, landlord and supermarket follow. A person's economic network becomes visible from a single address (address exposure, noted briefly).

## 7. The presumption rule (a)

34. [O] *(Earlier runs; see P49.)* It handled the refund with a one-line statement and a transaction hash.
35. [O] *(Earlier runs; a payment's type can be shown by the contract that pays it, P49.)* The chain shows that money came from a corporation. It does not show whether it was salary, a fee, a refund, an insurance payout or a loan.
36. [C] Corporate receipts that are not income: refunds, insurance payouts, loans, sales of used goods to a company, expense reimbursements, and cash exchange through a licensed exchanger that is a registered corporation. The exchanger case would make every cash exchange look like income. The registry's existing exempt mark (ADR 0031) would let the tax office exclude those senders.
37. [C] The type of income (salary, business, miscellaneous) cannot be told from the transfer. It matters because the employment income deduction (給与所得控除) applies only to salary. A freelancer paid by companies would wrongly get it.
38. [C] Income not from corporations is not captured: rent or fees from individuals, income from abroad, and cash. *(There is no yen cash, [ADR 0036](../decisions/0036-no-yen-cash.md); what remains is individuals, abroad, foreign currency and barter.)*
39. [O] *(Earlier runs.)* The effect was tiny. The 5,000 refund changed income tax by 400 yen and resident tax by 700 yen. [C] A de minimis threshold could save both sides the trouble of a statement.

## 8. The implementation

40. [O] No new contract was needed. The tax office is an off-chain application, consistent with ADR 0004 and "off-chain if possible".
41. [O] The kind of each account was rebuilt from registry events. This was enough.
42. [O] 120 transactions for a whole year ran in about 30 seconds on a local chain.
43. [C] The tax rules are data (`tax_rules.json`). Publishing the rules and the code would make "tax computation as public code": anyone could verify any assessment.

## 9. New good mechanisms that become possible (candidates, not decisions)

44. A running tax figure shown in the wallet.
45. Automatic tax set-aside, or monthly pay-as-you-go.
46. Assessment right after the year ends, for resident tax too.
47. The assessment's hash anchored on the chain (`AnchorRegistry`), so A can verify it was not changed later.
48. Proof of income by address, for renting or borrowing.
49. Real-time wage statistics.
50. Benefits targeted using on-chain income (links to step 3: the poor).
51. Proof of wage payment for unpaid-wage disputes.
52. Review flags for regular resident-to-resident receipts.

## 10. New challenges

*(Renamed 2026-12-19 from "Bad points" at the user's request: these are challenges that arise when today's mechanisms are rebuilt on a chain, not defects.)*

53. Without withholding there is a cash shock in January and a risk of unpaid tax.
54. The burden of explaining exceptions moves to residents, and disputes over the presumption become possible.
55. Pay becomes visible, and a person's network becomes visible from one address (noted briefly).
56. Deductions are not on the chain, so paperwork remains.
57. Fairness. Income on the chain is fully visible, but income off the chain (cash, abroad, unregistered) is not. *(With no yen cash, [ADR 0036](../decisions/0036-no-yen-cash.md), the largest off-chain channel disappears.)* Ordinary employees become the most transparent taxpayers.
58. Tax depends on the registry being correct. An unregistered or wrongly registered company changes the result.
59. The tax rules themselves are as complex as today. Only the data collection changed.

## 11. Not covered by this run (for the next steps)

- Employment insurance and long-term-care insurance; how the premium base is defined (P36); recalibrating the total-income thresholds for rule (a) (P34).
- Changing jobs, several employers, side jobs, bonuses.
- Moving to another city during the year (today the city of residence on 1 January taxes the year).
- Dependants and family.
- Refunds or corrections after the assessment.
- Corporate tax for X and Y, and consumption tax on Y's sales.
- Landlord B's tax.
- Handling of unpaid tax.

---

# ストーリー01の気づき: 会社員の1年と、公開データからの税額計算(日本語)

**状況:** 社会保険を含めた2回目の実行を完了し、今の仲介者を含めて掘り下げた(2026-12-05)。以下の数字は2回目の実行のもの。エビデンス: [`evidence/story-01-salary-year/`](evidence/story-01-salary-year/README.md)。方向性: [`story-direction.md`](story-direction.md)の第1段階。

**前提の訂正(2026-12-12、[ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)):** お金は民間のステーブルコインではなく**デジタル円**、つまり日本銀行が発行し、二層構造で流通させるリテールCBDCである(日本銀行は銀行に発行し、銀行と免許を受けた両替業者が配る)。主な実行では保有上限を設けない。民間の円建てステーブルコインと銀行の預金トークンは、国内の支払いに使えない。実行の数字は変わらない。P4、P10、P11、P25、P26、P31、P40を書き直した。

**再実行(2026-12-19):** 今のコントラクト(管理者も役割もないデジタル円、ADR 0037。裁判所と国会の枠を持つ登録簿、ADR 0038)で実行し直した。金額、税額、残高はすべて同じだった。変わったのは取引ハッシュとガスだけである(1年間の送金99件で4,911,120、以前は4,904,289。給与の送金1回で48,580、以前は48,511)。

**返品用のコントラクト(2026-12-19、ユーザー):** 最新の実行では、Yの返金は普通の送金ではなく、Yの返品用のコントラクトを通して払われた。税務署はそれを公開データから見分けたので、推定と確定の税額は同じになり(所得税48,300円、住民税142,200円)、Aは申出をしなかった。項目16、34、35、39は以前の実行についてのものである。P49を参照。

この実行でのユーザーの決定は次のとおりです。**源泉徴収なし**(会社は額面で払う)。**(a)**: 登録法人からの入金は所得と推定し、例外は本人が説明する。国が計算して通知し、本人が確認・異議を出す。そして、**社会保険も同じ仕組みにする**(年金の仕様、論点3(a)): これまで会社が負担していた保険料の半分は給与に含め、Aが毎月、保険料の全額を自分のアドレスから払う。**P34は(a)**: その半分も含め、払われたものはすべて給与収入とし、保険料はすべて控除する。実行内容は、あえて単純にしました(勤務先1社、家賃、買い物、返金1回)。この一覧では結論を出しません。ストーリーを対話で組み立てるために、見つかった違いと気づきをすべて集めています。

各項目には、**[観察]**(実行で確認でき、エビデンスで裏付けられるもの)か、**[考察]**(実行から推し量ったもので、試してはいないもの)の印を付けています。

**読み方:** A部は、今の社会で同じ1年を過ごした場合を、すべての仲介者を含めて示します。第0節は、そこから生まれるパラダイムシフトを分野ごとに挙げます(P1〜P50)。第1〜11節は、最初の版の手続き面の気づきです(項目1〜59)。A部と第0節は、最初の版では最も重要な点が漏れていたと、ユーザーから指摘を受けて追加しました。その点とは、**普通の人のお金の流れから銀行が外れる**ことです(漏れた原因は[`story-direction.md`](story-direction.md)の「見落としの原因」を参照)。

## A. 今の社会で同じ1年を過ごすと: 間に入るすべての仲介者

比べる前に、Aの1年が今の日本でどう行われているかを示します。実行では、表の中央の列がすべて黙って取り除かれていました。パラダイムシフトは、この表から生まれます。

| 実行での流れ | 今: 間に入っているもの | 今のおおよその費用と負担者 | 実行では |
|---|---|---|---|
| 給与 ×12 | 会社の銀行 → 銀行間の決済(全銀システム、日銀ネットで決済) → Aの銀行。給与計算ソフトや代行業者。会社の源泉徴収の事務 | 振込手数料が1件0〜600円程度(年に最大7,000円程度)。給与計算が従業員1人あたり月数百〜1,000円超(年5,000〜15,000円程度)。会社が負担 | 直接の送金12回 |
| 源泉徴収、年末調整、給与支払報告書、源泉徴収票 | 会社の給与担当、税理士や社労士、給与計算の業者。eLTAX・e-Taxでの提出 | 担当者の時間と外注費。会社が負担 | なし |
| 家賃 ×12 | Aの銀行 → 大家または管理会社の銀行(または口座振替)。家賃保証会社。契約時の収入証明(源泉徴収票) | 振込や口座振替の手数料が1件100〜400円程度。保証料(契約時に家賃の半月分程度と、毎年の更新料が多い)。主に借り手が負担 | 直接の送金12回 |
| 買い物 ×48 | カード・QR・電子マネー: カード発行会社、加盟店管理会社、国際ブランド、決済代行 | 加盟店手数料が2〜3.5%程度(Aの120万円なら年24,000〜42,000円程度)。店が負担し、価格に含まれる | 直接の送金48回 |
| 返金 ×1 | カード会社の取り消し(チャージバックのルール) | 上に含まれる | 店の返品用のコントラクトを通した返金1回(Aの依頼、Yの受理) |
| 手持ちの現金 | ATM網、現金の輸送、紙幣の印刷と硬貨の製造 | 現金の社会的コスト(銀行と店が分担) | 交換(発行)1回 |
| 所得税と住民税 | 納付書の印刷と郵送。銀行・コンビニ・Pay-easyでの収納。市の指定金融機関。照合 | 収納1件ごとに税を集める側が払う手数料、印刷、郵送、照合の人員。公費で負担 | 公金口座への直接の送金2回 |
| 社会保険 ×12 | 会社が本人負担分を天引きし、会社負担分を足して、毎月、年金機構と健康保険の保険者に納付。算定基礎届と月額変更届。資格の取得・喪失の届出 | 担当者の時間か外注費。会社が負担 | Aからの直接の送金24回 |
| 統計と証明書 | 賃金の調査。市の窓口での所得証明書・課税証明書の発行 | 調査と窓口の費用。公費で負担 | チェーンから読める |

チェーン上では、1年間の送金98件と返金(依頼と受理)で使ったガスは合計5,082,206でした。今の低コストなチェーンなら1件あたり1円程度かそれ以下なので、選ぶチェーンにもよりますが、1年分で100円程度の規模です。この表の費用はすべて一般的な知識に基づくおおよその桁で、論文の前に出典を確かめる必要があります(「確認すべき出典」を参照)。

## 0. パラダイムシフト

### 0.1 個々の支払いから銀行が外れる(入口には残る: 0.13を参照)

P1. [観察] 1年間の送金99件(給与、保険料、家賃、買い物、返金、納税)のどれにも、銀行は関わりませんでした。給与の送金1回にかかったガスは48,580で、手数料は銀行ではなくチェーン(バリデーターや運営者)に払われました(`actions.jsonl` の `gasUsed`)。*注記(2026-12-12): 実行では、2つの両替を発行(mint)として簡略化した。Aの最初の現金30万円(円の現金はないので、最初の残高と読む、[ADR 0036](../decisions/0036-no-yen-cash.md))と、勤務先Xの売上500万円である。二層構造では、どちらも銀行か免許を受けた両替業者を通る(0.13)。「銀行は関わらなかった」が当てはまるのは99件の支払いであり、チェーンへのお金の入口ではない。*
P2. [考察] **手数料収入が、銀行からチェーンへ移ります。** 今、企業は給与や取引先への振込のたびに銀行へ手数料を払っています(他行宛てでは1件数百円のことが多い)。市区町村も、税の収納や指定金融機関の業務に対して銀行へ手数料を払っています。この手数料は引き上げが続き、指定金融機関から撤退する銀行も出ています。今回は、会社は給与を直接払い、公金口座は税を直接受け取りました。1件あたりのコストはチェーンの手数料になり、選ぶチェーンにもよりますが、今の低コストなチェーンなら1円程度かそれ以下です。
P3. [考察] **手数料より大きいのは預金です。** 給与口座は、銀行にとって安くて安定した個人預金の基盤です。その預金で貸出をまかない、日本の銀行の主な収益は預金と貸出の利ざやです。給与が銀行ではなくウォレットに入れば、個人預金が銀行から出ていき、資金の調達が細り、銀行が生み出せる信用も縮みます。中央銀行デジタル通貨の議論でも同じ懸念があり、デジタルユーロではこの理由から保有上限が提案されています。
P4. [考察] **お金の行き先は、中央銀行のバランスシートです。** デジタル円は日本銀行の負債です。人が預金をデジタル円に替えると、その銀行は日本銀行の当座預金から支払うので、銀行は顧客だけでなく資金も同じ額だけ失います。銀行はその資金を埋める必要があります。日本銀行から借りる、投資家から集める、利子を払って預金を取り戻す、のいずれかです。デジタル円には利子が付かないので、その利ざやは日本銀行の通貨発行益になり、銀行や民間の発行体ではなく国庫に入ります(国庫納付金)。*(最初の版は民間のステーブルコインを前提にしており、結果は裏付け資産次第だった。その問いはもう生じない。)*
P5. [考察] **メインバンクの情報の独占が終わります。** 今は、給与を受け取る銀行がその人のお金の流れを見て、貸出(住宅ローン)や他の商品(カード、投資信託、保険)の販売に使っています。ここでは、アドレスを示された人なら誰でも収入が分かります(項目18、48)。どの貸し手でも競争に加われ、審査に公開データを使えます。
P6. [考察] **本人確認が、銀行から国へ移ります。** 今は、口座開設時の本人確認とマネーロンダリング対策の費用を銀行が負っています。ここでは、本人確認は市区町村の `ResidentLink` です。銀行の管理コストは下がりますが、門番としての役割もなくなります。それでも銀行が確かめるべきことは未決です(P43)。
P7. [考察] **お金が法定通貨になると、チェーンの選択は通貨の問題になります。** チェーンを使う以上、手数料を払うのは前提で、今の銀行の手数料と比べればずっと安くなります(P2)。問題は、誰がチェーンのルールを決め、手数料がどう振る舞うかです。世界規模のチェーンを直接使うと、日本はルールを決められず、世界のどこかの混雑で手数料が跳ね上がりえます。国独自のL1なら両方を解決できますが、見張られるはずの国家が記録を握ることになります。そこで前提は、世界で共有する安全性の層の上に国のルールの層を置く構造とします。実装はEthereumのL2か、Polkadotのパラチェーンです([ADR 0034](../decisions/0034-layered-chain-premise.md))。*(2026-12-12に書き直した。最初の版は手数料の収入が「海外へ流れる」と書いており、前提に含まれる費用を大きく見せていた。)*
P8. [考察] **給料日がなくなりえます。** 送金にほとんど費用がかからなければ、給与を毎日、あるいは連続的に払えます。月1回の給与は、銀行の一括振込の産物という面もあります。その時点の税額の表示(項目7)と組み合わせれば、支払いのたびに税を精算することもできます。
P9. [考察] **銀行の決済まわりの産業が縮みます。** 全銀システム、給与計算の代行、ATMと現金の輸送(円の現金はない、[ADR 0036](../decisions/0036-no-yen-cash.md))、支店網、給与前払いサービス、銀行の雇用です。企業の経理での、入金と請求の照合作業(消込)も、チェーンで自動化されます。
P10. [考察] **新しいリスク:** デジタル円は民間の発行体のようには破綻しないので、発行体のリスクも預金保険も、デジタル円については問題になりません。新しいリスクは**デジタルな取り付け騒ぎ**です。保有上限がないので、預金は一瞬でデジタル円に移せ、銀行への取り付けは今より速く起こりえます。銀行の貸出を通じて効く金融政策が弱まるおそれがあり、日本銀行はより直接に元のお金を供給する必要があります(P40)。
P11. [考察] **今の世界での前触れ:** 日本では2023年4月から、資金移動業者の口座への給与の支払い(給与のデジタル払い)が認められ、2025年には円建てステーブルコインの発行が始まりました。日本銀行は2023年4月からCBDCのパイロット実験を行っています。web3stateは、民間の選択肢を飛ばして、中央銀行自身のデジタルなお金を標準にします。

### 0.2 買い物から、カードとQRの決済網が外れる

P12. [観察] Aの48回の買い物は、Aのウォレットから直接Yへ届き、Yは毎回2.5万円をそのまま受け取りました。[考察] 今の日本では買い物の約4割がキャッシュレス(カード、QR、電子マネー)で、店は決済網に2〜3.5%程度を払い、その分は価格に含まれています。Aの120万円なら年24,000〜42,000円程度です。これがなくなると、小売の利幅と価格が変わります。
P13. [考察] **カードには、お金を動かす以外に4つの役割があります。** web3stateでは、それぞれがなくなるか、作り直す必要があります。
- 短期の信用(翌月払い): デジタル円は即時払い
- ポイントや特典: 加盟店手数料でまかなわれている
- チャージバックと不正利用からの保護
- カード会社が持つ購買データ: 今はマーケティングに使われている。ここではアドレス単位で公開され、第2段階(買い物)につながる
P14. [考察] 今のカード手数料の一部は、海外の国際ブランドに払われています。直接の支払いならそのお金を国内に留められますが、チェーンが海外で運営されていれば、逆に海外へ流れます(P7)。

### 0.3 会社が国の事務の代行役でなくなる

P15. [観察] 勤務先Xは、1年間、国の代わりの事務を何もしませんでした。[考察] 日本は、源泉徴収、給与からの住民税の天引き(特別徴収)、年末調整と、税を会社経由で集めています。社会保険や雇用のデータも同じ経路です。そのため、ほとんどの会社員は確定申告をしたことがありません。源泉徴収をやめると、この仕組みが終わり、**国が一人ひとりと直接向き合う**ことになります。
P16. [考察] **税が目に見えるようになります。** Aは、給与明細から黙って引かれるのではなく、税190,500円を一度に、保険料84,630円を毎月(年1,206,060円、額面の約29%)、すべて自分のウォレットから払いました。これにより、納税者が公金の使い道を厳しく見るようになり、政治への関わりも強まると考えられます。一方で、税への反発や抵抗も生まれえます。これは事務の変化にとどまらない、政治の変化です。
  - **決定(2026-12-12): (c)。** 見えるかどうかはチェーンではなく支払いの設計で決まる。源泉徴収に似た自動払いでは、税はまた見えなくなる。税と保険料は自動で払うが、払うたびに、何をいくら払い、何に使われるかの明細を必ず示す。これにより、財政錯覚の研究(Puviani 1903、Buchanan、Finkelstein 2009、Chetty, Looney & Kroft 2009)と照らして検証できる形で主張を残せる。今は給与明細にも載らない会社負担分の保険料も見えるようになる。
P17. [考察] **プライバシーが反転します: 少数の機関から、取引の相手全員へ。** 今は、少数の機関がそれぞれ一部を深く見ています。銀行は口座、カード会社は購買、会社は給与と家族の情報(源泉徴収と年末調整のために集める)、市は所得です。web3stateでは、会社は家族の情報を集めず、名前と結びつく公開の台帳もありません。しかし、**取引の相手は相手のアドレスを必ず知り、それによって全履歴を見られます**。勤務先X、Aの家主、Aが払ったどの店も、Aの家賃、買い物、病院への支払い、寄付、家族への送金を見られ、家族の情報も推測できます。円の現金がないので、記録に残らないのは現金のように使える範囲(ADR 0031)だけです。**決定(ユーザー、2026-12-13、[ADR 0039](../decisions/0039-public-transactions-premise.md)): (a)。** アドレスと取引の公開は、ブロックチェーンを社会の基盤として使うための前提であり、このプロジェクトが選ぶ選択です。アドレスと個人の結びつきを知り、それを悪用した者(取引を超えて、例えば採用、入居、価格の決定に使う、結びつきを売る)は、法律で厳しく罰します。抑止の既知の限界: 悪用は発見も証明もしにくく、開示は取り消せず、国外の会社には手が届きにくいことです。*(最初の版は「給与はアドレス単位で見えるが、家族の情報は会社に知られない」と書いていた。これは変化を小さく見積もり過ぎていた。)*

### 0.4 今の流れの上に成り立つ専門職とサービス

P18. [考察] **給与計算ソフトと代行業者は、中心の価値を失います。** その中心とは、源泉徴収の税額表、年末調整、法定調書、住民税の更新で、これがなくなります。残るのは、総支給額の計算(勤務時間、手当)と送金だけです。
P19. [考察] **税理士と社労士の仕事は、個人の側へ移ります。** 会社の年末調整の仕事は減ります。新しい需要は、控除の申出、推定をめぐる争い、収入が複数ある人から生まれます。公開データを使う「個人向けの税のアシスタント」アプリも可能になります。
P20. [考察] **信用情報機関の強みがなくなります。** 今の価値は、会員から報告される返済の履歴と、申込者が証明なしに申告する収入です。収入はチェーンで証明でき、貸出がチェーン上にあれば返済も証明できます。信用の審査は公開データの上での自由な競争になり、誰でも行えます。貸し手だけでなく、大家や雇用主も行えます。
P21. [考察] **賃貸住宅が変わります。** 今の賃貸は、家賃保証会社(新しい賃貸契約の約8割で利用)、家賃を集める管理会社、契約時の収入証明で成り立っています。今回の実行では、Aが期日どおりに払った12回の家賃が誰にでも見え、確かめられる家賃の支払い履歴になっています。保証のリスクをそこから判断でき、大家の集金コストも下がります。Bの家賃収入も見えるようになります(項目30)。

### 0.5 公的部門の裏方の事務

P22. [考察] **税の収納の裏方の事務がなくなります。** 対象は、納付書の印刷と郵送、収納の代行(銀行、コンビニ、Pay-easy)、指定金融機関、給与支払報告書(eLTAX)や法定調書の受け取り、納付の照合です。公的なコストと仕事は、争いへの対応とルールの維持へ移ります。
P23. [考察] **所得証明書が要らなくなり、1年遅れの解消が税以外にも広がります。** 今は、ローン・保育園・住宅のために、市の窓口で所得証明書や課税証明書を発行しています。多くの公的な負担や給付は、前年の住民税の所得をもとに決まります。保育料、奨学金、公営住宅の家賃、医療費の自己負担の区分などで、どれも1年の遅れを引き継いでいます。所得がチェーン上にあれば、今の所得に合わせられます。
P24. [考察] **統計が全数になります。** 今の賃金統計は調査から作られています。2019年に発覚した毎月勤労統計調査の不適切な調査では、給付の過少支給が起きました。チェーンのデータなら、抽出なしで全員分を毎月得られます。

### 0.6 新しい仲介者が古い仲介者に代わる

P25. [考察] **仲介者はなくなるのではなく、入れ替わります。** 新しい仲介者は次のとおりです。デジタル円を配り、引き取る銀行と免許を受けた両替業者(二層目)、外貨の出し入れをする交換業者、ウォレットの提供者、鍵の保管と復旧のサービス、チェーンの運営者(P7)、チェーン分析の会社やインデクサー(税務署のスクリプト自体がインデクサー)、税のアプリ。
P26. [考察] **「メインバンク」が「メインウォレット」になります。** Aが毎日使うウォレットを提供する者が、Aの行動を最初に知り、それをもとにサービスを売れます。それは銀行かもしれず、通信会社やプラットフォーム企業かもしれず、国かもしれません。どのウォレットの中身も同じデジタル円なので(預金トークンと民間のステーブルコインは国内の支払いに使わない)、ウォレットの提供者は、誰のお金を持つかではなくサービスで競います。集中のリスクは移るだけで、なくなりません。
P27. [考察] **鍵の管理が、暮らしの基本的なリスクになります。** 鍵をなくすことは、給与口座をなくすことに近いです。設計には承継と停止の経路があります(ADR 0032)が、日常の復旧サービスが産業になります。
P28. [観察] 税務署の計算は公開ログだけを使いました。[考察] 誰でも同じ分析ができるので、民間の会社が大規模にアドレスの人物像を作れます。これは新しい産業であり、新しいリスクです。そして、**国は自分の税のデータの独占を失います**。

### 0.7 情報

P29. [考察] **ばらばらだった情報が一つになります。** 今は、それぞれが一部だけを持っています。銀行(給与)、カード会社(購買)、会社(家族)、市(所得)、信用情報機関(借入)です。チェーン上ではお金の流れが一つの公開された層になり、ばらばらだった情報が一つになります。情報から生まれる力は、データを持つ者から、分析する者へ移ります。
P30. [観察] 公開データから、誰でも税額を計算し直せます。[考察] 国の計算を市民が監査できるようになり、新しい形の説明責任が生まれます。

### 0.8 主権

P31. [考察] **決済のお金がどこへ行くかは、3か所で決まります。**
- 今は、海外のカードブランドと海外のクラウド
- web3stateでは、チェーンの運営者(P7)
- 受け入れるお金: 海外の(たとえば米ドル建ての)ステーブルコインが円と競争しうる。国内の支払いに使えるのはデジタル円だけであり([ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md))、それをオフチェーンで執行することが政策の手段になる

### 0.9 消費者保護

P32. [観察] Yの返金は、Yが任意に受理したもので(最新の実行では返品用のコントラクトを通した)、チャージバックはありません。[考察] 支払いを取り消せないので、保護の担い手は、決済網から、店の誠意、法律、裁判所へ移ります。詐欺の被害者は支払いを取り消せません。停止(ADR 0032)は鍵の盗難には役立ちますが、だまされた場合には役立ちません。

### 0.10 社会保険も会社から離れる(2回目の実行)

P33. [観察] Aは保険料を24回送金しました(厚生年金658,800円、健康保険356,760円)。送金そのものが納付記録なので(年金の仕様)、記録が消えることはありません。税務署は保険料を自動で控除しました(1,015,560円)。会社員にとって最大の控除が書類なしで済み、項目11が修正されます。
P34. [観察] **設計が今の税のルールとかみ合う点が、実行して初めて分かりました。** 会社の負担はどちらの世界でも同じ(4,107,780円)ですが、Aの税は15,900円少なくなりました(`comparison.md`)。会社負担分が給与に含まれるようになったので、そこにも給与所得控除が適用されるためです(+100,800円)。[考察] 会社員全体では税収が減ります。
  **決定(ユーザー、2026-12-05): (a) そのまま受け入れる。** 払われたものはすべて給与とし、払った保険料はすべて控除する。web3stateはゼロから作る国家なので、今と数字を揃えることに設計上の価値はなく、「会社負担分」という見えない区分も税のルールに残さない。比較を正しく保つため、`comparison.md` で差を分けて示す: 仕組みの差は0円、ルールの差は−15,900円。仕組みのそれ以外の差は円では表せない: 住民税を払う時期、会社の事務、チェーン上の記録。**未決の設計点:** 合計所得を基準にしたもの(基礎控除の段階、配偶者や扶養の上限、住民税の非課税ライン、保育料など所得で決まる負担)は、(a)を前提に作り直す。同じ暮らしでも、合計所得が約40万円多く出るためである。
P35. [観察] Aには、雇用にかかる費用の全体(4,107,780円)と、保険料の全額(1,015,560円)が見えるようになりました。今は、会社負担分は従業員に見えません。[考察] 労働の本当のコストが見えるようになります。額面の約4分の1にあたる保険料を自分のウォレットから払うことで、P16がさらに強まります。
P36. [考察] **保険料をどの額にかけるかは、未決の設計点です。** 会社負担分を給与に含めると、新しい給与に保険料をかければ保険料が上がり、堂々巡りになります。今回は、同じ条件で比べるために、基準を30万円のままにしました。
P37. [考察] **会社の社会保険の事務がなくなります。** 毎月の天引きと納付、算定基礎届、月額変更届、資格の取得・喪失の届出です。資格の取得・喪失は、社員証(`EmployeeID`)の発行と取り消しから読み取れます。加入するかどうかは勤務時間で決まるので、その判定はチェーンの外に残ります。
P38. [考察] **保険料の未納は、税の未納より危険です。** 保険料は毎月かかり、払い漏れると健康保険が途切れて、医療を受けられなくなるおそれがあります。今は源泉徴収で支払いが保証されていますが、それがなくなれば督促か自動の支払いが必要です。

P39. [考察] **概算ではなく実際の経費で(候補、ユーザーの問いから)。** 給与所得控除は、会社員の経費が見えないためにあります(1985年の大島訴訟もこの前提に立っていた)。web3stateでは、Aの支払いはすべてチェーン上にあるので、誰に・いつ・いくら払ったかは正確に分かります。その支払いが仕事の経費か生活費かは見えず、家賃や食費は生活費です。研修機関のように、支払先の登録の種類から目的が分かる支払いは、実際の経費として差し引けるかもしれません。これを進めれば、概算の控除そのものを見直す道が開けます。

### 0.12 信用創造(ユーザーと合意した命題、2026-12-05)

P40. **命題。** web3stateでは、給与を通じて銀行に預金が自動的に集まる仕組みがなくなる。お金は日本銀行自身の負債であるデジタル円で、銀行の預金トークンは支払いに使わない。保有上限がなければ、銀行の信用創造は普通の人の取引の領域から外れる。その結果、信用(お金の配分)は2つに移る。1つは、投資先を詳しく正しく説明し、納得した人からお金を集める仕組み。もう1つは、国(中央銀行)による直接のお金の供給である。巨額の取引の領域では、監督された銀行の信用創造が残りうる。
- **命題に至った経緯。** ユーザーの予測は次のとおり。今は、銀行に権限を持つ者が、集まった預金による信用を使ってきた。web3stateではその構造がなくなるので、信用は社会に投資先を説明して集める形に変わる。これにClaudeが3つの条件を加えた。
  - 銀行は預金を貸すのではなく、貸すことで預金を作る(イングランド銀行、2014年)。本当の分かれ目は、誰の負債がお金として通用するか。
  - 信用創造が外れるのは、3つがすべてそろったときだけ: 1対1の完全な裏付け、銀行預金ではない裏付け資産、登録簿の受け入れステーブルコインの一覧(ADR 0015、0031)に銀行の預金トークンを入れないこと。これは政策の選択であり、全額準備やナロー・バンキングの考え方に連なる(1933年のシカゴ・プラン、2018年に否決されたスイスのソブリンマネーの国民投票)。
  - 銀行の信用は、お金の量を伸び縮みさせる役割も果たしてきた。その代わりに、元のお金を国(中央銀行)が供給する必要がある。
- **前提の訂正(2026-12-12、[ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md))。** お金はステーブルコインではなくデジタル円である。最初の2つの条件は、仕組み上自動的に満たされる(中央銀行の負債には裏付けが要らない)。3つ目も、預金トークンを国内の支払いに使えないので満たされる。残るのは選択で、**保有上限を設けない**(主な実行)。欧州中央銀行や日本銀行が銀行の資金調達を守るために前提とする上限ありの場合が、比較対象であり、主な反論である。
- **論文の前に確かめること:** お金の創造に関する文献(イングランド銀行2014年など)、シカゴ・プラン、スイスのソブリンマネーの国民投票、ナロー・バンキングや中央銀行デジタル通貨による銀行離れに関する文献。

### 0.11 層ごとの人々

| 層 | 得るもの | 失うもの・新しい負担 |
|---|---|---|
| 会社員(A) | 見えない費用がなくなる。税額がいつでも計算され、確かめられる。家族の情報を会社に知られない | 税をまとめて目に見える形で払う。税の積み立てと鍵の管理が自分の責任になる。給与がアドレス単位で見える |
| 小さな会社 | 事務負担が最も大きく減る | 給与が従業員や競合に見える |
| 大きな会社 | 給与部門が小さくなる | 従業員の税と家族の情報を持たなくなる |
| 店 | 手数料2〜3.5%程度が浮く | 売上を後押ししていたカードの信用がなくなる。返金と不正への対応を自分で行う |
| 大家 | 確かめられる家賃の履歴。集金が安くなる | 家賃収入が見える |
| 銀行とその職員 | 新しい役割の可能性: デジタル円を配る役(二層目)、ウォレット、公開データを使う貸し手 | 手数料、預金、情報の独占を失う |
| カード会社、給与計算業者、税理士・社労士、信用情報機関、保証会社、収納代行 | 個人向けや公開データのサービスへの転換 | 中心の価値が縮む |
| 公的部門の裏方の職員 | 仕事が争いへの対応とルールの維持へ移る | 収納と照合の仕事がなくなる |
| チェーンを使えない人々 | 今回の実行には含まれない | 今の高齢者がウォレットを覚えることは対象外(移行の問題、[ADR 0036](../decisions/0036-no-yen-cash.md))。どの世代にもウォレットを操作できない人(認知症、一部の障害、子ども): 後の段階で、代理(後見のクレデンシャル、操作は公開)と小遣い(上限付きの子ウォレット、かざすカード)として扱う |

### 0.13 二層構造のデジタル円での銀行(2026-12-12)

二層構造では、**銀行は個々の支払いからは外れますが、お金が出入りする入口には残ります。** この節は、P1〜P11、P25、P26、P40に散らばっていた内容をまとめたものです。

P41. [考察] **銀行が失うもの:**
- 送金1件ごとの手数料(P2)
- 給与口座から集まる安い個人預金と、それに支えられた資金調達と貸出の力(P3、P4)
- メインバンクとして顧客のお金の流れを見る立場(P5)
- 銀行間の決済、支店の仕事の多く、給与振込や収納の業務(P9)

P42. [考察] **銀行に残るもの・得るもの:**
- **二層の間の入口:** 日本銀行からデジタル円を受け取り、返せるのは銀行だけで、当座預金と引き換えに行う。ウォレットの中のデジタル円は、直接にせよ、銀行から供給を受けた免許を受けた両替業者を通じてにせよ、すべて銀行を通ってきたもの
- **外貨の出し入れ:** 訪問者の外貨の現金を含め、外貨とデジタル円を交換する。*(最初の版は、ATMが円の現金の交換の場所として残りうると書いた。円の現金はない、[ADR 0036](../decisions/0036-no-yen-cash.md)。)*
- **利子の付く預金:** デジタル円には利子が付かないので、利子が欲しい人は銀行に預け、銀行は金利で競う
- **貸出:** 監督された信用創造が残りうる巨額の取引の領域を含む(P40)。審査には公開されたチェーンのデータを使える(P5)
- **ウォレットとサービス**(P26): 銀行以外の提供者と競う

P43. [考察] **未決の論点:**
- **本人確認とマネーロンダリング対策。** 現実の二層構造のCBDCの設計では、これは仲介機関が担う。web3stateでは本人確認は`ResidentLink`で、お金の流れは公開されている(P6)。それでも銀行が確かめるべきこと(例: 大口の外貨両替の出所)は決まっていない。
- **預金が出ていったときの資金調達。** 銀行は、日本銀行から借りる(担保は何か、金利はいくらか)、投資家から集める、利子を払う、のいずれかをとれる。これはP40の土台だが、まだ設計していない。
- **デジタルな取り付け騒ぎ**(P10)。保有上限がないとき、1つの銀行への取り付けを何が止めるのか。日本銀行は最後の貸し手として十分速く貸せるのか。
- **二層目の費用を誰が払うか。** 今は、銀行が日本銀行券を配る費用を負い、預金の収益で回収している。その収益がなくなったとき、両替とウォレットの費用は誰が払うのか(円の現金はないので、[ADR 0036](../decisions/0036-no-yen-cash.md)、銀行券を配る仕事そのものはなくなる)。

### 0.14 デジタル円で変わる、銀行以外の仕組み(2026-12-13)

お金を日本銀行の負債にすると、銀行のほかにもいくつかの仕組みが変わる。Claudeの一覧のうち3つは別に決めた: プログラムされた法定通貨への批判([ADR 0037](../decisions/0037-programmable-money-limits.md)、[ADR 0038](../decisions/0038-court-and-diet-contracts.md)の裁判所と国会のコントラクトとともに)、現金を残すかどうか([ADR 0036](../decisions/0036-no-yen-cash.md): 円の現金はない)、オフラインと災害時の支払い(対象外、ADR 0036)。残りをここに記録する。どれも今の仕組みと比べて書く。大きさは検証すべき仮説であり、結果ではない。

P44. [考察] **日本銀行のバランスシートが、信用の配分を決めるようになります。** 人が預金をデジタル円に移すと、その銀行は日本銀行の当座預金から支払います。日本銀行の負債は、当座預金からデジタル円に置き換わるだけです。バランスシートが膨らむのは、その後に銀行に貸すか資産を買う場合だけです。
- **今の状況:** 量的緩和の結果、日本の銀行は非常に大きな超過準備(数百兆円)を持ち、日本銀行は国債全体の約半分を持っています。そのため銀行は、預金の流出の最初の波を、国債を売ったり借りたりせずに超過準備から払えます。圧力がかかるのは、それを超えてからです。
- **それを超えると、** 銀行は日本銀行から借りるか、国債を売るか、ほかで資金を集める必要があります。日本銀行が貸出や資産の購入で穴を埋めるなら、**担保と資産の選び方が、そのまま信用の配分になります**。どの銀行、どの貸出、どの債券にお金が回るかを、日本銀行が決めることになるからです。これはP40の「国による直接の供給」の裏面であり、シカゴ・プランへの代表的な批判と同じです。国債市場と日本銀行の結びつきも強まり、財政ファイナンスの問題と、日本銀行の独立性の問題(BACKLOG)につながります。

P45. [考察] **金利の下限が0に固定されます。** デジタル円には利子が付かず、保有上限もありません。そのため銀行は、預金者に0を大きく下回る金利を払えません。払えば預金者はデジタル円に移ります。
- **今の状況:** 現金がすでにこの下限を作っています。2016年から2024年まで政策金利は−0.1%でしたが、普通の預金金利は0以上のままでした。現金を持つという逃げ道があったからです。現金を持つには費用(保管、盗難)がかかるので、下限は0よりわずかに下です。
- **web3stateでは**円の現金がなく、デジタル円を持つ費用もないので、下限はちょうど0で、より固くなります。現金を廃止すれば、理屈の上ではお金そのものにマイナス金利をかけられます。しかし閉じた一覧([ADR 0037](../decisions/0037-programmable-money-limits.md))は、保有額へのマイナス金利を除いています。**したがって0の下限は、この国家の意図的な選択です。** その代償は、深い不況のときの金融政策の手段が弱くなることです。

P46. [考察] **信用の値段が、本当の費用を映すようになります。** *(2026-12-19、ユーザーの指摘を受けて書き直した。最初の版は中小企業を「層ごとに見たときの最大の弱点」としていた。これは中央銀行や銀行業界の定番の主張を、前提を検討せずに繰り返したものだった。)*
- **今は、** 給与の預金がほとんど利子なしで銀行に集まります。その安い資金が、見えないところで貸出の費用を下げています。預金者から借り手への、見えない補助です。
- **web3stateでは、** 銀行は利子と、貸出先の魅力で預金を集めなければなりません。良い貸出先を見つけた銀行は、預金者により多く払え、より多くの預金を集められます。設計の中に、それを妨げるものはありません。
- **変わるのは、** 貸出が資金の本当の費用で値付けされるようになることです。その費用でも成り立つ貸出は続きます。預金がほぼただだったから成り立っていた貸出は、そのことが見えるようになります。これは今の預金の使われ方が表に出ることであり、新しい仕組みの欠陥ではありません。
- **中小企業と住宅ローン:** 日本ではどちらも主に銀行の資金に頼っています。中小企業には得るものもあります。お金の流れがチェーン上に見えるので、審査が速く安くなり(P5)、銀行以外の貸し手も同じデータで審査できます。公的な貸し手と信用保証も引き続き使えます。
- **未知の大きさ:** 預金金利と貸出金利がどこに落ち着くかは、論文では結果ではなく仮説として扱います(中央銀行の研究の推計は幅が広い)。

P47. [考察] **決済の事業者は、ウォレットの提供者になります。** 資金移動業者(例: PayPay)、前払式支払手段の電子マネー(例: Suica)、円建てステーブルコインの発行者(例: JPYC)は、国内の支払いに使う残高を自分の負債として持てなくなります([ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md))。これはP26の延長です。
- **失うもの:** 滞留資金(利用者の残高から得る収益)と、加盟店手数料の一部(0.2)。
- **残るもの:** 利用者との接点です。ウォレットの提供者としてサービスで競います。Suicaのようなかざすカードが、デジタル円のウォレットを使う手段になります。[ADR 0036](../decisions/0036-no-yen-cash.md)の、上限付きの小遣いのウォレットもその一つです。
- **未決:** ポイント。ポイントは円ではありませんが、大きなポイントの仕組みは民間の通貨のように働きます。国内の支払いに使えない「ほかのお金のトークン」に当たるかどうかは、決めていません。

P48. [考察] **通貨発行益は増え、預金保険は縮みます。**
- **通貨発行益:** 日本銀行はデジタル円に何も払わず、その見合いの資産から収益を得ます。その差は国庫に入ります(P4)。
  - 今の土台は銀行券(約120兆円)です。デジタル円では人が持つ量がそのまま土台になり、それはより大きくなりえます。
  - **国外で持たれるデジタル円**([ADR 0035](../decisions/0035-digital-yen-held-abroad.md))も土台に含まれます。国外のドルの現金が、米国の通貨発行益になるのと同じです。
  - 設計の選択肢の一つは、二層目の費用(両替とウォレット、P43の未決の論点)を、この通貨発行益でまかなうことです。
- **預金保険:** デジタル円には信用リスクがないので、保険は要りません。銀行に残る預金は引き続き保険の対象ですが、対象の額は預金とともに縮みます。リスクは、預金がどれだけ速くデジタル円へ逃げうるかに移ります(P10、P43)。

### 0.15 支払いの種類を、払うコントラクトで示す(2026-12-19)

P49. [観察] **返品用のコントラクトを通した返金には、申出が要りません。** ユーザーの提案で、Yは返品用のコントラクトを開きました(公開の返品用コントラクトの工場がデプロイし、登録する)。Aは7月12日の購入を示して返金を依頼し、Yが受理し、5,000円は返品用のコントラクトから届きました。税務署は公開された登録簿のデータから、これを「返品用のコントラクト」と見分けて所得から外したので、推定の税額がそのまま確定し、Aは申出をしませんでした(`assessment.md`)。[考察] 同じ考え方は広げられます。**払うコントラクトが、支払いの種類を示す**のです。給与は給与用のコントラクトから、返金は返品用のコントラクトから、経費の精算は精算用のコントラクトから払います。店や会社が標準として採用するもので、何も禁止しません。推定の誤りは減り、住民の申出はまれな例外になります(項目16、34〜36、39)。返品用のコントラクトには、争いのときの手続きも組み込めるので、チャージバックがないこと(P32)への部分的な答えにもなります。

### 0.16 購買データが、メーカーと消費者に開かれる(ユーザーの指摘、2026-12-19)

P50. [考察] **購買データがスーパーの独占でなくなり、メーカーと消費者が直接つながります。** 今、購買データを持つのはスーパーで、メーカーはID-POSデータを買うなどして間接的にしか見られません。支払いのアプリが、会計のときのコントラクトで、どの製品を買ったかまで記録するとします。すると誰でも、アドレスごとに、誰がどの製品を買っているかを、その人が誰かを知らないまま見られます。
- **メーカー**は、自社製品のロイヤルカスタマーをチェーン上ですぐに見つけ、名前も住所も集めずに、そのアドレスへお礼、クーポン、特典を直接送れます。小さなメーカーも、大企業と同じデータを見られます。
- **消費者**は、「このアドレスはこのメーカーのロイヤルカスタマーだ」と署名で証明し、それを主張できます。今は、消費者は自分の購買の履歴を店から持ち出すことさえできません。
- 今のポイントの仕組みは、品目ごとの購買を氏名と結びつけています。ここで結びつくのはアドレスだけです。
これは今までになかった状態で、企業と消費者がより対等になり、新しい関係が生まれる素地になります。**新たに発生する課題**(ストーリーの第2段階で詰める):
- 品目を記録するかを誰が決めるか: 品目から健康状態が分かる買い物(薬など)もあるので、消費者が購入ごと、または種類ごとに選べるようにする。
- メーカーのロイヤルカスタマーは競合にも見える: 競争が共有のデータの上で行われるようになる。
- 購買の履歴に基づくアドレスごとの価格差別が、相手が誰かを知らなくてもできる。[ADR 0039](../decisions/0039-public-transactions-premise.md)の悪用を罰する法律(結びつきを知る者が対象)は、まだこれを含んでいない。
第2段階(買い物)では、これをPoCで動かす: 品目を記録する会計のコントラクト、ロイヤルなアドレスを見つけるメーカー、そこへ送る特典。

## 確認すべき出典(論文の前に)

- 銀行間の振込手数料と、2021年の銀行間手数料の見直し(全銀ネット、内国為替制度運営費62円)。
- 自治体が指定金融機関や収納代行に払う手数料、最近の引き上げ、指定金融機関からの銀行の撤退。
- 日本のキャッシュレス決済比率(2024年に約4割、経済産業省)と、加盟店手数料の水準。
- 新しい賃貸契約で家賃保証会社を使う割合(約8割)。
- 日本の銀行の収益に占める資金利益(利ざや)の割合。デジタルユーロで提案された保有上限。
- 日本のステーブルコインの裏付け資産のルール(2023年の改正資金決済法)、給与のデジタル払い(2023年4月から)、円建てステーブルコインの初の発行(2025年)、日本銀行のCBDCのパイロット実験(2023年4月から)と、二層構造や保有上限に関する設計の資料。
- 2019年の毎月勤労統計調査の不適切な調査と、給付への影響。
- 最終的に選ぶチェーンの手数料の水準。
- 0.14のために: 日本銀行の当座預金残高と超過準備、国債の保有割合、銀行券の発行残高。2016〜2024年のマイナスの政策金利の間の、個人の預金金利。CBDCへの預金流出と、その貸出への影響についての中央銀行の研究(BIS、ECB、イングランド銀行)。中小企業の銀行借入への依存と、住宅ローンの変動金利の割合。資金移動業と前払式支払手段の法的な区分。
- 物語(場面3)のために: 2007年の年金記録の問題(約5,000万件の持ち主の分からない記録)。
- 論文向けの要約のために: 2023年のシリコンバレー銀行の取り付けの速さ。日本の振込詐欺への救済(2007年の振り込め詐欺救済法による、振込先の口座の凍結)。

## 1. 1年の流れ

1. [観察] 普通の1年に、税専用のコントラクトは要りませんでした。登録簿、住民登録、法人登録、デジタル円、2つの公金口座で足りました。
2. [観察] 税務署は公開ログだけで税額を計算しました。使ったのは `Registered` イベント(どのアドレスが法人か住民か)と `Transfer` イベントです。登場人物自身の行動記録は読んでいません。
3. [観察] 納税は、普通の送金2回でした。送金元のアドレスで納税者が分かり、送金先の公金口座で税目が分かるので、納付書の番号は要りません。
4. [観察] 実行は決定的です。そのため、Aを含め誰でも、チェーンと公開された税率表から税額を計算し直せます。
5. [観察] 関係者が全員登録済みなので、普通の暮らしでADR 0031の送金上限に一度も触れませんでした。

## 2. 住民税と年末調整

6. [観察] 住民税は、年が明けた時点で確定しました。市は、会社からの給与支払報告書(今は1月31日が期限)を待つ必要がありません。Aは2028-01-15、年の終わりから約半月後に払いました。今は、住民税は翌年6月に決まって6月から払うので、所得を得てから6〜17か月後になります。
7. [観察] 月ごとの表で、どの月末でも「その時点までの所得にかかる税額」が分かります。たとえば2027年6月末の時点では、所得税0円、住民税44,300円です。6月に退職する人は、いくら払えばよいかが正確に分かります。
8. [考察] これで「退職した翌年や収入が減った年に、重い住民税が来る」という問題の根本原因がなくなります。ただし、納付がすぐ後に続くことが条件です。月ごとに払う方式も可能になります。
9. [考察] 所得税と住民税が、同じデータから同じ時点で計算されました。今は、税務署(源泉徴収票・確定申告)と市(給与支払報告書)の別々の経路です。この二重の報告がなくなります。
10. [観察] 会社は1年間、税に関することを何もしませんでした。源泉徴収の計算、毎月の納付、年末調整、源泉徴収票の作成、各市への給与支払報告書の提出が、どれも要りません。
11. [考察] 今の年末調整の本当の役割は、控除(生命保険料、扶養、住宅ローン)を反映することです。(2回目の実行: 会社員にとって最大の控除である社会保険料はチェーン上にあり、自動で控除されました。P33を参照。)今回の実行には、ほかの控除はありませんでした。そうした情報はチェーン上にないので、控除には税務署への申出か、保険やローンのトークン化(BACKLOG)が必要です。書類の手間は、会社から「本人と税務署の間」へ移るだけです。情報がチェーンに載るまでは、なくなりません。
12. [考察] 単純な会社員なら、確定申告がなくなります。税務署が結果を送り、本人は間違っているときだけ異議を出す。つまり「初めから決まっている申告」になります。

## 3. 会社員A

13. [観察] Aは毎月342,315円をそのまま受け取ったので、源泉徴収がある場合より、年の途中で使えるお金が多くなりました。
14. [観察] Aは1月に税190,500円を一度に払いました。額面の約0.56か月分です。今回は支出が控えめだったので払えました(納税前の残高は1,237,220円)。
15. [考察] 源泉徴収がないと、税のために貯めておくのはA自身の責任になります。今は源泉徴収が強制的な貯金の役割を果たしています。貯金が少ない人は払えないおそれがあります。
16. [観察] *(以前の実行。最新の実行では返金はYの返品用のコントラクトから届き、申出は不要だった。P49。)* Aは1回だけ申出(返金)をしました。小さな新しい負担ですが、実在する取引を指しているので、税務署は紙の領収書なしでチェーン上で確認できました。
17. [考察] Aはいつでも自分の税額を確かめられ、会社が本当に給与を払ったことも証明できます。未払い賃金の争いでも、証拠はチェーン上にあります。
18. [考察] Aは、源泉徴収票や課税証明書の代わりに、アドレスを示して大家や貸し手に収入を証明できます。逆に、Aのアドレスを知る人には給与が見えます(アドレスが知られる点として、簡単に触れるにとどめます)。

## 4. 勤務先X

19. [観察] Xの1年間の給与事務は、送金12回だけでした。
20. [考察] 事務コストが大きく減ります。特に小さな会社で効果が大きいです。
21. [考察] 給与が見えるようになります。Xの給与総額も、アドレスごとの給与も分かります。給与の透明化が進むかもしれませんし、従業員どうしや競合との間であつれきを生むかもしれません。
22. [考察] 会社が税の徴収役でなくなります。国は、今いちばん確実な徴収の経路(少数の信頼できる源泉徴収義務者)を失い、多数の個人から集めることになります。
23. [観察] XとY自身の所得(売上)には課税していません。法人税は今回の範囲外です。

## 5. 税務署と市

24. [観察] 全住民を1回の処理で計算しました。AもBも自動的に対象になったので、全人口を一括で計算することもできます。
25. [観察] 納付と納税者の照合は、送金元のアドレスと公金口座で自動的にできました。
26. [考察] 法定調書を集めて照合するコストがなくなります。代わりに、住民からの申出への対応と、推定ルールの維持という新しい仕事が生まれます。
27. [考察] 税額の通知は、住民のアドレス宛てにできます。名前が必要なのは、通知の送付と、払わない人からの徴収のときだけです。
28. [考察] 調査をしなくても、全人口の賃金統計が毎月得られます。
29. [考察] 未納のリスクが、少数の会社から多数の個人へ移ります。残高は見えるので徴収できる額は分かりますが、デジタル円を差し押さえる仕組みはまだ設計していません。

## 6. ほかの人々

30. [観察] 大家Bの家賃収入96万円はチェーン上で見えますが、ルール(a)では数えないので、Bの税額は0円でした。データはあるのに、ルールが拾っていません。今も、家賃収入はBの確定申告頼みです。
31. [考察] 住民から住民への定期的な入金(毎月同じ8万円)は、あとから簡単に見つかります。「あとから確認する」の方針に沿って、税務署が確認の対象にできます。
32. [観察] Aのアドレスが毎週Yに払っていることは、誰にでも見えます。住民からのYの売上も見えます。
33. [考察] アドレスを1つ知ると、勤務先・大家・スーパーのアドレスまでたどれます。1つのアドレスから、その人の経済的なつながりが見えます(アドレスが知られる点として、簡単に触れるにとどめます)。

## 7. 推定ルール(a)

34. [観察] *(以前の実行。P49を参照。)* 返金は、1行の申出と取引ハッシュで処理できました。
35. [観察] *(以前の実行。支払いの種類は、それを払うコントラクトで示せる。P49。)* チェーンから分かるのは「法人からの入金」ということだけです。給与・報酬・返金・保険金・借入金のどれかは分かりません。
36. [考察] 法人からの入金でも所得でないものには、返金、保険金、借入金、会社への中古品の売却、経費の立替精算、そして登録法人である交換業者を通じた現金の交換があります。交換業者の場合は、現金を交換するたびに所得に見えてしまいます。登録簿にすでにある免除の印(ADR 0031)を使えば、税務署はその送金元を除外できます。
37. [考察] 所得の種類(給与・事業・雑)は、送金からは分かりません。給与所得控除は給与にしか使えないので、この違いは重要です。会社から報酬を受けるフリーランスに、誤って給与所得控除が適用されてしまいます。
38. [考察] 法人以外からの所得は拾えません。個人からの家賃や報酬、海外からの所得、現金がこれに当たります。*(円の現金はない、[ADR 0036](../decisions/0036-no-yen-cash.md)。残るのは、個人、海外、外貨、物々交換。)*
39. [観察] *(以前の実行。)* 影響はごく小さく、5,000円の返金で変わったのは所得税400円、住民税700円でした。[考察] 少額なら申出を不要にする基準を設ければ、双方の手間が省けます。

## 8. 実装について

40. [観察] 新しいコントラクトは要りませんでした。税務署はチェーン外のアプリで、ADR 0004と「できるだけオフチェーン」の方針に合っています。
41. [観察] 各アドレスの種類は、登録簿のイベントから組み立て直せました。これで足ります。
42. [観察] 1年分の120件の取引は、ローカルのチェーンで約30秒で実行できました。
43. [考察] 税率表はデータ(`tax_rules.json`)です。税率表と計算コードを公開すれば「税額計算を公開コードにする」ことができ、誰でもどの税額でも検証できます。

## 9. 新しく作れる良い仕組み(候補であり、決定ではない)

44. ウォレットに、その時点の税額を常に表示する。
45. 税の自動積立、または毎月の納付。
46. 年が明けたらすぐ税額を確定する。住民税も同じ。
47. 税額通知のハッシュをチェーンに記録し(`AnchorRegistry`)、あとで書き換えられていないことをAが確かめられるようにする。
48. 賃貸や借入のときに、アドレスで収入を証明する。
49. 賃金統計をリアルタイムで得る。
50. チェーン上の所得をもとに、給付を的確に届ける(第3段階の貧困層につながる)。
51. 未払い賃金の争いで、給与を払った証明に使う。
52. 住民から住民への定期的な入金に、確認の印を付ける。

## 10. 新たに発生する課題

*(2026-12-19、ユーザーの求めで「ダメな点」から名前を変えた。これらは、今の仕組みをチェーンの上に作り直したときに生じる課題であり、欠陥ではない。)*

53. 源泉徴収がないので、1月にまとまった支払いが来て、未納のリスクがある。
54. 例外を説明する負担が住民に移り、推定をめぐる争いが起こりうる。
55. 給与が見え、1つのアドレスからその人のつながりが見える(簡単に触れるにとどめます)。
56. 控除の情報はチェーン上にないので、書類の手間が残る。
57. 公平性。チェーン上の所得はすべて見えるが、チェーン外の所得(現金、海外、未登録)は見えない。*(円の現金はないので、[ADR 0036](../decisions/0036-no-yen-cash.md)、チェーン外の最大の経路はなくなる。)*普通の会社員が、いちばん透明な納税者になってしまう。
58. 税額が登録簿の正しさに左右される。未登録の会社や誤って登録された会社があると、結果が変わる。
59. 税のルール自体は今と同じくらい複雑なまま。変わったのはデータの集め方だけ。

## 11. 今回の範囲外(次の段階のために)

- 雇用保険と介護保険。保険料をどの額にかけるか(P36)。(a)を前提にした合計所得の基準の作り直し(P34)。
- 転職、複数の勤務先、副業、賞与。
- 年の途中での転居(今は1月1日に住んでいる市がその年の分を課税する)。
- 扶養家族。
- 税額が決まった後の返金や訂正。
- XとYの法人税、Yの売上にかかる消費税。
- 大家Bの税。
- 未納への対応。
