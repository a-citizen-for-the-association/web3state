# Evidence: Story 04 — public assistance that comes to the person

**Run:** `contracts/script/poc/story04/run.sh` (local anvil chain, provisional contracts from `contracts/src`). The run is deterministic: re-running produces the same addresses, transaction hashes and results. First run 2026-12-26. Storyline agreed with the user the same day ([`story-direction.md`](../../story-direction.md), step 3, the poor, option (b)). Findings: [`../../story-04-findings.md`](../../story-04-findings.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST) |
| Kobayashi | Paid 200,000 yen a month by a logistics company until March, then out of work; part-time at a supermarket from July (60,000, 90,000, 120,000 yen), full-time from October (200,000 yen). In February he moves 60,000 yen to another address of his own |
| Other residents | Resident B, paid 80,000 yen a month; resident C, paid 300,000 yen a month |
| The welfare office | On the 10th of each month it computes last month's pay of every resident from public transfers by registered corporations, and notifies once those below the minimum cost of living (130,000 yen, single person, illustrative). On the 15th it checks the consent of those who answered and pays the difference from the city's welfare treasury; when the difference is 0 it ends support and tells the person |
| Decisions | Kobayashi consents (household of 1, one savings address); resident B does not answer |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses (Kobayashi's savings address is not listed: the office learns it from his declaration) |
| `actions.jsonl` | Driver | Every transaction (64), with time, hash and gas |
| `office_log.jsonl` | The welfare office | Each notice, consent check, payment and end, with the income it used |
| `notices/` | The welfare office | Notice texts (off-chain); their hashes are on the chain |
| `consents/kobayashi.json` | Kobayashi's wallet | The signed consent: household size and savings addresses |
| `consent_check_kobayashi.json` | The welfare office | Signature, transfers to unregistered addresses against the declaration, savings |
| `kobayashi_wallet.json` | Kobayashi's wallet | The notices, each from the municipality and matching its hash |
| `case_kobayashi.md` | Anyone with the log | Month by month: pay, assistance, total |
| `public_view_kobayashi.md` | Anyone | What the address shows to someone who knows nothing else |

## Key results

| | Result |
|---|---|
| Notice without an application | 2027-05-10, after April pay of 0 |
| Consent to first payment | 3 days (2027-05-12 → 2027-05-15) |
| Last pay to first assistance | 2027-03-25 → 2027-05-15 (the office checks monthly) |
| Assistance | 130,000 × 3, then 70,000, 40,000, 10,000 yen; 510,000 yen in all; no income reports |
| End | 2027-11-15, automatically, with a notice |
| Asset check | His February transfer to another address was declared; savings 60,000 yen within the allowance of 65,000 |
| Resident B | Notified in February, did not answer, nothing paid |
| Gas | Treasury payment about 56,000; notice about 27,000 |

---

# エビデンス: ストーリー04 — 本人のもとに届く生活保護(日本語)

**実行:** `contracts/script/poc/story04/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用)。実行結果は決定的で、再実行しても同じアドレス、取引ハッシュ、結果になる。最初の実行は2026-12-26。筋書きは同日にユーザーと合意した([`story-direction.md`](../../story-direction.md)、第3段階、貧困層、案(b))。気づき: [`../../story-04-findings.md`](../../story-04-findings.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間) |
| 小林さん | 3月まで物流会社から月20万円の給与を受け、その後失業。7月からスーパーでパート(6万円、9万円、12万円)、10月から正社員(20万円)。2月に自分の別のアドレスへ6万円を移す |
| ほかの住民 | 住民B(月8万円)、住民C(月30万円) |
| 福祉事務所 | 毎月10日に、登録法人からの公開の送金から全住民の前月の給与を計算し、最低生活費(13万円、単身、例示の値)を下回った人に一度だけ知らせる。15日に、答えた人の同意を確かめ、市の福祉の国庫から差額を払う。差額が0になったら支援を終え、本人に伝える |
| 本人の決定 | 小林さんは同意する(世帯1人、貯金のアドレス1つ)。住民Bは答えない |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス(小林さんの貯金のアドレスは載せない。市は本人の申告で知る) |
| `actions.jsonl` | 実行スクリプト | すべての取引(64件)と、時刻、ハッシュ、ガス |
| `office_log.jsonl` | 福祉事務所 | 知らせ、同意の確認、支払い、終了と、そのとき使った収入 |
| `notices/` | 福祉事務所 | 知らせの本文(チェーンの外)。ハッシュがチェーンに載る |
| `consents/kobayashi.json` | 小林さんのウォレット | 署名した同意: 世帯の人数と貯金のアドレス |
| `consent_check_kobayashi.json` | 福祉事務所 | 署名、未登録のアドレスへの送金と申告の照合、貯金 |
| `kobayashi_wallet.json` | 小林さんのウォレット | 知らせ。どれも市から来ており、ハッシュと一致する |
| `case_kobayashi.md` | 記録を見られる人 | 月ごと: 給与、支給、合計 |
| `public_view_kobayashi.md` | 誰でも | ほかに何も知らない人に、そのアドレスが見せるもの |

## 主な結果

| | 結果 |
|---|---|
| 申請なしの知らせ | 2027-05-10。4月の給与が0円だったため |
| 同意から最初の支給まで | 3日(2027-05-12 → 2027-05-15) |
| 最後の給与から最初の支給まで | 2027-03-25 → 2027-05-15(市は月に1回確かめる) |
| 支給 | 13万円×3回、続いて7万円、4万円、1万円。合計51万円。収入の届け出はなし |
| 終了 | 2027-11-15に自動で。知らせ付き |
| 資産の確認 | 2月の別のアドレスへの送金は申告済み。貯金6万円は認められる上限6.5万円の範囲内 |
| 住民B | 2月に知らせを受け、答えず、何も払われなかった |
| ガス | 国庫からの支払いは約56,000、知らせは約27,000 |
