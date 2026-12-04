# Evidence: Story 01 — an employee's year, tax from public data

**Run:** `contracts/script/poc/story01/run.sh` (local anvil chain, provisional contracts from `contracts/src`). The run is deterministic: re-running produces the same addresses and transaction hashes. Findings: [`../../story-01-findings.md`](../../story-01-findings.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST) |
| Employee A | Single, one employer, gross salary 300,000 yen on the 25th of each month, **no withholding** |
| A's spending | Rent 80,000 to individual landlord B on the 27th; shopping 25,000 at Y Supermarket on the 5th/12th/19th/26th |
| One irregular event | 2027-07-13: Y refunds 5,000 for a returned item |
| Before the year | A exchanges 300,000 cash for the stablecoin (mint); employer X's customer receipts are simplified as one mint of 4,000,000 |
| Tax computation | After the year, from public chain data only, under decision (a): receipts from registered corporations are presumed income; the resident explains exceptions |
| Payment | 2028-01-15: A pays income tax and resident tax to the two `PublicTreasury` addresses |
| Rules | 2025 (令和7年分) income-tax and resident-tax rules, applied to 2027 for illustration; no social insurance ([`tax_rules.json`](../../../../contracts/script/poc/story01/tax_rules.json)) |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract addresses (public in the design via well-known URIs) and the test actors' addresses |
| `actions.jsonl` | Driver | Every transaction each actor sent (92), with time and hash. **The tax office does not read this file.** |
| `claim_residentA.json` | A (off-chain) | A's statement that the 5,000 refund is not income, pointing at its transaction hash |
| `assessment.json` / `.md` | Tax office / city | Receipts by counterparty kind, presumed and final tax, the verified exclusion, and a month-by-month running view, all rebuilt from chain logs |
| `payment_check.json` | Tax office / city | Payments found on chain against the amounts due |
| `balances.json` | Anyone | Final balances read from the chain |

## Key results

| | Presumed (all corporate receipts) | Final (after A's statement) |
|---|---|---|
| Receipts treated as employment income | 3,605,000 | 3,600,000 |
| Employment income | 2,443,200 | 2,440,000 |
| Income tax (incl. reconstruction tax) | 79,700 | **79,600** |
| Resident tax | 203,800 | **203,500** |

Both taxes were paid on 2028-01-15 and matched on chain (`payment_check.json`). A's balance afterwards: 1,461,900. Landlord B received 960,000 from a resident; under decision (a) this was not presumed income, so B's assessment is 0.

---

# エビデンス: ストーリー01 — 会社員の1年と、公開データからの税額計算(日本語)

**実行:** `contracts/script/poc/story01/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用)。実行結果は決定的です。再実行しても、同じアドレスと同じ取引ハッシュになります。気づきの一覧: [`../../story-01-findings.md`](../../story-01-findings.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間) |
| 会社員A | 単身、勤務先は1社。毎月25日に額面30万円の給与。**源泉徴収なし** |
| Aの支出 | 毎月27日に個人の大家Bへ家賃8万円。毎月5日・12日・19日・26日にYスーパーで2.5万円の買い物 |
| 例外的な出来事 | 2027-07-13: 返品により、YがAに5,000円を返金 |
| 年の始まる前 | Aが手持ちの現金30万円をステーブルコインに交換(発行)。勤務先Xの売上は、400万円の発行1回で簡略化 |
| 税額計算 | 年が明けてから、公開されたチェーンのデータだけで計算。決定(a)に従い、登録法人からの入金は所得と推定し、例外は本人が説明する |
| 納税 | 2028-01-15: Aが所得税と住民税を、2つの `PublicTreasury` のアドレスへ払う |
| 税制 | 2025年分(令和7年分)の所得税・住民税の規定を、例として2027年に適用。社会保険は扱わない([`tax_rules.json`](../../../../contracts/script/poc/story01/tax_rules.json)) |

## ファイル

| ファイル | 作成者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトのアドレス(設計上は well-known URI で公開されるもの)と、テスト用の登場人物のアドレス |
| `actions.jsonl` | 実行スクリプト | 各登場人物が送った全取引(92件)の時刻とハッシュ。**税務署はこのファイルを読まない** |
| `claim_residentA.json` | A(チェーン外) | 5,000円の返金は所得ではない、というAの申出。その取引ハッシュを指している |
| `assessment.json` / `.md` | 税務署・市 | 相手の種類別の入金、推定の税額と確定の税額、確認済みの除外、月ごとの累計。すべてチェーンのログから組み立てたもの |
| `payment_check.json` | 税務署・市 | チェーン上で見つかった納付と、納めるべき額の照合 |
| `balances.json` | 誰でも | チェーンから読んだ最終残高 |

## 主な結果

| | 推定(法人からの入金すべて) | 確定(Aの申出の後) |
|---|---|---|
| 給与収入とみなした額 | 3,605,000 | 3,600,000 |
| 給与所得 | 2,443,200 | 2,440,000 |
| 所得税(復興特別所得税を含む) | 79,700 | **79,600** |
| 住民税 | 203,800 | **203,500** |

どちらの税も2028-01-15に納付され、チェーン上で照合できました(`payment_check.json`)。納税後のAの残高は1,461,900円です。大家Bは住民から96万円を受け取りましたが、決定(a)では所得と推定されないため、Bの税額は0円です。
