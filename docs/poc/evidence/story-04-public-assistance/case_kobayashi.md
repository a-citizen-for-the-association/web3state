# Kobayashi's case, from public data and the office's log

Minimum cost of living used: 130,000 yen a month (single person; illustrative). Assistance = minimum − last month's pay.

## The office's actions

- 2027-05-10 09:00 JST: **notify**, last month's pay 0 yen (income 0 below the minimum cost of living 130,000)
- 2027-05-15 10:00 JST: **consent checked**
- 2027-05-15 10:00 JST: **pay**, last month's pay 0 yen, 130,000 yen
- 2027-06-15 10:00 JST: **pay**, last month's pay 0 yen, 130,000 yen
- 2027-07-15 10:00 JST: **pay**, last month's pay 0 yen, 130,000 yen
- 2027-08-15 10:00 JST: **pay**, last month's pay 60,000 yen, 70,000 yen
- 2027-09-15 10:00 JST: **pay**, last month's pay 90,000 yen, 40,000 yen
- 2027-10-15 10:00 JST: **pay**, last month's pay 120,000 yen, 10,000 yen
- 2027-11-15 10:00 JST: **end**, last month's pay 200,000 yen (income reached the minimum cost of living)

## The consent check (2027-05-15)

- Signature valid: **True**; household size 1.
- Transfers from his address to unregistered addresses since 2026: `0xa0ee…9720` 60,000 yen; all declared: **True**.
- Savings on declared addresses: 60,000 yen; within the allowance: **True**.

## Month by month

| Month | Pay received (public) | Assistance paid on the 15th (for last month) | Pay + assistance |
|---|---|---|---|
| 2027-01 | 200,000 | 0 | 200,000 |
| 2027-02 | 200,000 | 0 | 200,000 |
| 2027-03 | 200,000 | 0 | 200,000 |
| 2027-04 | 0 | 0 | 0 |
| 2027-05 | 0 | 130,000 | 130,000 |
| 2027-06 | 0 | 130,000 | 130,000 |
| 2027-07 | 60,000 | 130,000 | 190,000 |
| 2027-08 | 90,000 | 70,000 | 160,000 |
| 2027-09 | 120,000 | 40,000 | 160,000 |
| 2027-10 | 200,000 | 10,000 | 210,000 |
| 2027-11 | 200,000 | 0 | 200,000 |
| 2027-12 | 200,000 | 0 | 200,000 |

Assistance paid in 2027: 510,000 yen.

## Other residents

- 2027-02-10 09:00 JST: `0x14dc…9955` **notify** (income 80,000 below the minimum cost of living 130,000)
- The resident notified in February did not answer; nothing was paid, and the office did not notify again.
- The resident earning 300,000 yen a month was never notified.
