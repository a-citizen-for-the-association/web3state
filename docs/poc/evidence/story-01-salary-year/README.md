# Evidence: Story 01 — an employee's year, tax from public data

**Run:** `contracts/script/poc/story01/run.sh` (local anvil chain, provisional contracts from `contracts/src`). The run is deterministic: re-running produces the same addresses and transaction hashes. Last run 2026-12-19 with the contracts after ADRs 0037 and 0038; the refund now goes through Y's refund contract, which the tax office recognises from public data, so the presumed tax is already final (in earlier runs A's statement lowered it from 48,700 / 142,900). Findings: [`../../story-01-findings.md`](../../story-01-findings.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST) |
| Employee A | Single, in their 30s, one employer. Gross pay 342,315 yen on the 25th of each month: a salary of 300,000 plus the employer's former half of the social-insurance premiums (42,315). **No withholding** |
| Social insurance | Each month A pays the whole premium from A's own address: Employees' Pension 54,900 and health insurance 29,730 (pension spec, Issue 3(a)) |
| A's spending | Rent 80,000 to individual landlord B on the 27th; shopping 25,000 at Y Supermarket on the 5th/12th/19th/26th |
| One irregular event | 2027-07-13: A returns an item; A requests a 5,000 refund from Y's refund contract, citing the purchase, and Y accepts (user, 2026-12-19) |
| Before the year | A exchanges 300,000 cash for the digital yen (mint); employer X's customer receipts are simplified as one mint of 5,000,000 |
| Tax computation | After the year, from public chain data only, under decision (a): receipts from registered corporations are presumed income; the resident explains exceptions |
| Payment | 2028-01-15: A pays income tax and resident tax to the two tax `PublicTreasury` addresses |
| Comparison | The same year in today's Japan (300,000 salary, the employee's half of premiums deducted, withholding, year-end adjustment, resident tax deducted a year later) is computed with the same rules |
| Rules | 2025 (令和7年分) income-tax and resident-tax rules and 2025 premium rates (pension 18.3%, health 9.91%, combined), applied to 2027 for illustration; employment and long-term-care insurance not modelled ([`tax_rules.json`](../../../../contracts/script/poc/story01/tax_rules.json)) |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract addresses (public in the design via well-known URIs) and the test actors' addresses |
| `actions.jsonl` | Driver | Every transaction each actor sent (125: 98 transfers, the refund request and acceptance, and setup), with time, hash and gas used. **The tax office does not read this file.** |
| `assessment.json` / `.md` | Tax office / city | Receipts by counterparty kind, presumed and final tax, the verified exclusion, and a month-by-month running view, all rebuilt from chain logs |
| `payment_check.json` | Tax office / city | Payments found on chain against the amounts due |
| `balances.json` | Anyone | Final balances read from the chain |
| `comparison.json` / `.md` | Computed | A's year in today's Japan vs the run, with the tax difference split into the mechanism effect (0) and the effect of rule (a) (−15,900) |

## Key results

| | Presumed (all corporate receipts) | Final (no statement needed) |
|---|---|---|
| Receipts treated as employment income | 4,107,780 | 4,107,780 |
| Social insurance paid on chain (deducted automatically) | 1,015,560 | 1,015,560 |
| Employment income | 2,843,200 | 2,843,200 |
| Income tax (incl. reconstruction tax) | 48,300 | **48,300** |
| Resident tax | 142,200 | **142,200** |

Both taxes were paid on 2028-01-15 and matched on chain (`payment_check.json`). A's balance afterwards: 1,046,720. Compared with today's Japan (`comparison.md`), the employer's cost is the same, but A's taxes are 15,900 lower, because the employment income deduction also applies to the employer's former half that is now part of pay. Landlord B received 960,000 from a resident; under decision (a) this was not presumed income, so B's assessment is 0.

---

# エビデンス: ストーリー01 — 会社員の1年と、公開データからの税額計算(日本語)

**実行:** `contracts/script/poc/story01/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用)。実行結果は決定的です。再実行しても、同じアドレスと同じ取引ハッシュになります。最後の実行は2026-12-19で、ADR 0037と0038の後のコントラクトを使いました。返金はYの返品用のコントラクトを通るようになり、税務署はそれを公開データから見分けるので、推定の税額がそのまま確定します(以前の実行では、Aの申出で48,700円/142,900円から下がっていました)。気づきの一覧: [`../../story-01-findings.md`](../../story-01-findings.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間) |
| 会社員A | 30代の単身、勤務先は1社。毎月25日に額面342,315円: 給与30万円と、これまで会社が負担していた社会保険料の半分(42,315円)。**源泉徴収なし** |
| 社会保険 | Aが毎月、保険料の全額を自分のアドレスから払う: 厚生年金54,900円、健康保険29,730円(年金の仕様、論点3(a)) |
| Aの支出 | 毎月27日に個人の大家Bへ家賃8万円。毎月5日・12日・19日・26日にYスーパーで2.5万円の買い物 |
| 例外的な出来事 | 2027-07-13: Aが品物を返品し、購入を示してYの返品用のコントラクトに5,000円の返金を依頼し、Yが受理する(ユーザー、2026-12-19) |
| 年の始まる前 | Aが手持ちの現金30万円をデジタル円に交換(発行)。勤務先Xの売上は、500万円の発行1回で簡略化 |
| 税額計算 | 年が明けてから、公開されたチェーンのデータだけで計算。決定(a)に従い、登録法人からの入金は所得と推定し、例外は本人が説明する |
| 納税 | 2028-01-15: Aが所得税と住民税を、2つの税の `PublicTreasury` のアドレスへ払う |
| 比較 | 今の日本で同じ1年を過ごした場合(給与30万円、保険料の本人負担分の天引き、源泉徴収、年末調整、1年遅れの住民税の天引き)を、同じルールで計算 |
| 税制 | 2025年分(令和7年分)の所得税・住民税の規定と2025年度の保険料率(労使合計で厚生年金18.3%、健康保険9.91%)を、例として2027年に適用。雇用保険と介護保険は扱わない([`tax_rules.json`](../../../../contracts/script/poc/story01/tax_rules.json)) |

## ファイル

| ファイル | 作成者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトのアドレス(設計上は well-known URI で公開されるもの)と、テスト用の登場人物のアドレス |
| `actions.jsonl` | 実行スクリプト | 各登場人物が送った全取引(125件: 送金98件、返金の依頼と受理、準備)の時刻、ハッシュ、使ったガス。**税務署はこのファイルを読まない** |
| `assessment.json` / `.md` | 税務署・市 | 相手の種類別の入金、推定の税額と確定の税額、確認済みの除外、月ごとの累計。すべてチェーンのログから組み立てたもの |
| `payment_check.json` | 税務署・市 | チェーン上で見つかった納付と、納めるべき額の照合 |
| `balances.json` | 誰でも | チェーンから読んだ最終残高 |
| `comparison.json` / `.md` | 計算 | 今の日本でのAの1年と、実行結果の比較。税の差を、仕組みの差(0円)とルール(a)による差(−15,900円)に分けて示す |

## 主な結果

| | 推定(法人からの入金すべて) | 確定(申出は不要) |
|---|---|---|
| 給与収入とみなした額 | 4,107,780 | 4,107,780 |
| チェーン上で払った社会保険料(自動で控除) | 1,015,560 | 1,015,560 |
| 給与所得 | 2,843,200 | 2,843,200 |
| 所得税(復興特別所得税を含む) | 48,300 | **48,300** |
| 住民税 | 142,200 | **142,200** |

どちらの税も2028-01-15に納付され、チェーン上で照合できました(`payment_check.json`)。納税後のAの残高は1,046,720円です。今の日本と比べると(`comparison.md`)、会社の負担は同じですが、Aの税は15,900円少なくなりました。給与に含まれるようになった会社負担分にも、給与所得控除が適用されるためです。大家Bは住民から96万円を受け取りましたが、決定(a)では所得と推定されないため、Bの税額は0円です。
