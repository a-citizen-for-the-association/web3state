# Evidence: Story 02 — shopping with item records, a maker finds its loyal customers

**Run:** `contracts/script/poc/story02/run.sh` (local anvil chain, provisional contracts from `contracts/src`). The run is deterministic: re-running produces the same addresses, transaction hashes and results. First run 2026-12-20. Scope agreed with the user the same day ([`story-direction.md`](../../story-direction.md), step 2). Findings: [`../../story-02-findings.md`](../../story-02-findings.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST) |
| Sato (resident A) | Shops at Himawari Supermarket every week (5th/12th/19th/26th, 25,000 yen each, as in story 01) and at a drugstore once a month (3,000 yen). Buys Kogane curry roux on every Himawari trip |
| Other customers | Fourteen residents, each shopping at Himawari once a month (3,000–12,000 yen), with different habits for Kogane products (from always to never) |
| Tills | `CheckoutContract`, one per shop, deployed and registered by `CheckoutContractFactory`. Whether items are recorded is fixed at creation: Himawari's till records them, the drugstore's does not |
| A purchase | The shop opens a bill (amount and, if recorded, each item's JAN code, quantity and unit price; they must add up); the customer pays it, and the digital yen moves directly from the customer to the shop. Paying is the consent to the record |
| Products | Fictional JAN codes in the GS1 range 20–29 (reserved for in-store use), so no fictional maker collides with a real one. Kogane Foods (こがね食品) is prefix `2012345`; another maker `2023456`; Himawari's own fresh-food code `2100000…` |
| After the year | 2028-01-10: Kogane Foods reads the public till records, picks addresses that bought its products in at least 10 of 12 months (its own rule), and posts an invitation to a free sample of a new product on the `NoticeBoard`. The offer text is off-chain; its hash is on the chain |
| Sato's reply | Sato's wallet shows the notice, checks that the sender is a registered corporation and that the text matches the hash, and Sato signs a reply and a loyalty claim (off-chain). The delivery address goes to the carrier off-chain and is not part of the run |
| Anyone checks | The claim's signature is verified and the address's Kogane purchases are recomputed from public data |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses |
| `actions.jsonl` | Driver | Every transaction (517: setup, 228 bills opened and paid, the notice), with time, hash and gas. **The maker and the checker do not read this file.** |
| `loyal_customers.json` / `.md` | Kogane Foods | Addresses that bought Kogane products, by months, items and spend; the loyal ones by the maker's rule. Public data only |
| `offer.json` | Kogane Foods | The offer text (off-chain); its keccak hash is in the notice |
| `sato_wallet.json` | Sato's wallet | Notices shown and their checks; the signed reply and loyalty claim |
| `loyalty_proof.json` | Anyone | Signature checks and the claim recomputed from public data |
| `public_view_sato.md` | Anyone | What one address's public record shows: purchases by product at the recording till, amounts only at the other |

## Key results

| | Result |
|---|---|
| Addresses that bought Kogane products | 10 of 15 customers |
| Loyal by the maker's rule (≥ 10 of 12 months) | 3, Sato first: 12 of 12 months, 76 items, 23,648 yen |
| Notice to the 3 addresses | 1 transaction, 33,447 gas |
| Sato's claim | Signature valid; the same signature on an altered message is rejected; the purchases recomputed by anyone match |
| Sato at the drugstore | 12 × 3,000 yen visible; what was bought is not on the chain |
| Gas per purchase | Opening a bill: about 58,000 with items (Sato's baskets), about 53,000 without; paying: about 84,000. A plain transfer in story 01: 48,580 |

---

# エビデンス: ストーリー02 — 品目を記録する買い物と、ロイヤルカスタマーを見つけるメーカー(日本語)

**実行:** `contracts/script/poc/story02/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用)。実行結果は決定的で、再実行しても同じアドレス、取引ハッシュ、結果になる。最初の実行は2026-12-20。範囲は同日にユーザーと合意した([`story-direction.md`](../../story-direction.md)、第2段階)。気づき: [`../../story-02-findings.md`](../../story-02-findings.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間) |
| 佐藤さん(住民A) | 毎週ひまわりスーパーで買い物をし(5日・12日・19日・26日、各2.5万円。ストーリー01と同じ)、月に1回ドラッグストアで買い物をする(3,000円)。ひまわりでは毎回、こがねカレールウを買う |
| ほかの客 | 14人の住民が、ひまわりで月に1回買い物をする(3,000〜12,000円)。こがね食品の商品の買い方はさまざま(必ず買う人から、まったく買わない人まで) |
| レジ | 店ごとの`CheckoutContract`。`CheckoutContractFactory`がデプロイして登録する。品目を記録するかは作るときに決まる: ひまわりのレジは記録し、ドラッグストアのレジは記録しない |
| 1回の買い物 | 店が請求を出し(金額と、記録する設定なら品目ごとのJANコード、数量、単価。合計が一致しなければならない)、客が支払う。デジタル円は客から店へ直接動く。支払うことが記録への同意になる |
| 商品 | JANコードは架空で、店内用に予約されたGS1の範囲20〜29を使うので、実在のメーカーと重ならない。こがね食品は`2012345`、別のメーカーは`2023456`、ひまわりの生鮮の店内コードは`2100000…` |
| 年が明けて | 2028-01-10: こがね食品が公開されたレジの記録を読み、12か月のうち10か月以上自社の商品を買ったアドレスを選び(メーカー自身のルール)、新商品の無料サンプルの案内を`NoticeBoard`に出す。案内の本文はチェーンの外にあり、ハッシュがチェーンに載る |
| 佐藤さんの返事 | 佐藤さんのウォレットが案内を表示し、送り主が登録法人であることと、本文がハッシュと一致することを確かめる。佐藤さんは返事とロイヤルカスタマーであることの主張に署名する(チェーンの外)。送り先の住所はチェーンの外で配送業者に渡し、実行には含めない |
| 誰でも確かめる | 主張の署名を検証し、そのアドレスのこがね食品の購入を公開データから計算し直す |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス |
| `actions.jsonl` | 実行スクリプト | すべての取引(517件: 準備、228件の請求と支払い、案内)と、時刻、ハッシュ、ガス。**メーカーと確認する者は、このファイルを読まない。** |
| `loyal_customers.json` / `.md` | こがね食品 | こがね食品の商品を買ったアドレスの、月数、個数、金額と、メーカーのルールでのロイヤルカスタマー。公開データだけを使う |
| `offer.json` | こがね食品 | 案内の本文(チェーンの外)。keccakハッシュが案内に入っている |
| `sato_wallet.json` | 佐藤さんのウォレット | 表示した案内と、その確認の結果。署名した返事とロイヤルカスタマーの主張 |
| `loyalty_proof.json` | 誰でも | 署名の確認と、公開データから計算し直した主張 |
| `public_view_sato.md` | 誰でも | 1つのアドレスの公開記録で見えるもの: 記録するレジでは商品ごとの購入、もう1つのレジでは金額だけ |

## 主な結果

| | 結果 |
|---|---|
| こがね食品の商品を買ったアドレス | 客15人のうち10 |
| メーカーのルール(12か月のうち10か月以上)でのロイヤルカスタマー | 3。1位は佐藤さん: 12か月中12か月、76個、23,648円 |
| 3つのアドレスへの案内 | 取引1回、33,447ガス |
| 佐藤さんの主張 | 署名は有効。同じ署名を書き換えたメッセージに使うと拒否される。誰が計算し直しても購入の記録と一致する |
| ドラッグストアでの佐藤さん | 3,000円×12回が見える。何を買ったかはチェーンに載らない |
| 1回の買い物のガス | 請求を出す: 品目ありで約58,000(佐藤さんの買い物)、品目なしで約53,000。支払う: 約84,000。ストーリー01のただの送金は48,580 |
