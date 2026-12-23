# Evidence: Story 02b — a maker and its long-time users build a relationship

**Run:** `contracts/script/poc/story02b/run.sh` (local anvil chain, provisional contracts from `contracts/src`; reuses story 02's scripts). The run is deterministic: re-running produces the same addresses, transaction hashes and results. First run 2026-12-23. Storyline set by the user the same day ([`story-direction.md`](../../story-direction.md), step 2b). Findings: [`../../story-02b-findings.md`](../../story-02b-findings.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST), the same shopping as story 02 |
| Sato (resident A) | Chooses products by their own standards and keeps buying Kogane Foods (こがね食品) products: at Himawari Supermarket every week (as in story 02) and a Kogane cup soup at a convenience store on the 8th and 22nd of every month (1,000 yen). The reason is Sato's own and is not on the chain |
| Tills | Story 02's two tills, plus the convenience store's till, which also records items |
| 2028-01-10 | Kogane Foods finds the addresses that bought its products in at least 10 of 12 months (its own rule), across every recording till, and posts a notice asking them to evaluate a sample of a new product before launch and to give advice. The sample goes by carrier, off-chain |
| Replies | Each invited wallet checks the notice and signs an evaluation (rating and comment). One address that never bought Kogane products sends feedback too, unasked. Off-chain |
| Review | Kogane Foods checks each signature and recomputes each sender's purchases from public data |
| 2028-02-15 | Kogane Foods posts its answer to the evaluators: what it heard and what it changes before launch |
| Anyone checks | Sato's signed claim of being a long-time user, and the answer's sender and hash |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses |
| `actions.jsonl` | Driver | Every transaction (569: setup, 252 bills opened and paid, two notices), with time, hash and gas. **The maker and the checker do not read this file.** |
| `loyal_customers.json` / `.md` | Kogane Foods | Addresses that bought Kogane products, by months, items and spend; the long-time users by the maker's rule |
| `request.json` | Kogane Foods | The request text (off-chain); its keccak hash is in the first notice |
| `feedback.json` | The wallets | Four signed evaluations |
| `sato_wallet.json` | Sato's wallet | Notices shown and their checks; Sato's signed long-time user claim |
| `feedback_review.json` / `.md` | Kogane Foods | Each feedback's signature and the sender's purchases recomputed from public data |
| `answer.json` | Kogane Foods | The answer text (off-chain); its hash is in the second notice |
| `relationship_proof.json` | Anyone | Sato's claim and the answer checked |
| `relationship_sato.md` | Anyone | The relationship of Sato's address with Kogane Foods, from public data and Sato's signatures |

## Key results

| | Result |
|---|---|
| Long-time users found (≥ 10 of 12 months) | 3 of 10 buying addresses; Sato first: 12 of 12 months, 100 items (76 at Himawari, 24 at the convenience store), 27,680 yen |
| Request to the 3 addresses | 1 transaction, 33,483 gas |
| Feedback | 4 signed, all valid; 3 from invited addresses with 11–12 months of purchases (average rating 4.00), 1 unasked from an address with no Kogane purchase |
| Answer to the evaluators | 1 transaction, 33,471 gas; three changes, each answering a user's comment |
| Sato's claim | Signature valid; an altered claim is rejected; purchases recomputed by anyone match |
| New contracts | None |

---

# エビデンス: ストーリー02b — メーカーと長く使ってくれる人たちが関係を築く(日本語)

**実行:** `contracts/script/poc/story02b/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用。ストーリー02のスクリプトを再利用)。実行結果は決定的で、再実行しても同じアドレス、取引ハッシュ、結果になる。最初の実行は2026-12-23。筋書きは同日にユーザーが決めた([`story-direction.md`](../../story-direction.md)、段階2b)。気づき: [`../../story-02b-findings.md`](../../story-02b-findings.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間)。買い物はストーリー02と同じ |
| 佐藤さん(住民A) | 自分の基準で製品を選び、こがね食品の製品を買い続ける。毎週ひまわりスーパーで(ストーリー02と同じ)、毎月8日と22日にコンビニでこがね食品のカップスープを(1,000円)。理由は佐藤さん自身のもので、チェーンには載らない |
| レジ | ストーリー02の2つのレジに、品目を記録するコンビニのレジを加える |
| 2028-01-10 | こがね食品が、品目を記録するすべてのレジから、12か月のうち10か月以上自社の製品を買ったアドレスを見つけ(自社のルール)、発売前の新商品のサンプルの評価と意見を頼む案内を出す。サンプルはチェーンの外で配送業者が届ける |
| 返事 | 案内を受けたウォレットがそれぞれ案内を確かめ、評価(点数とコメント)に署名する。こがね食品の製品を買ったことのないアドレスも1つ、頼まれずに意見を送る。チェーンの外 |
| 確認 | こがね食品が各署名を確かめ、送り主の購入を公開データから計算し直す |
| 2028-02-15 | こがね食品が、評価した人たちに答えを出す: 聞いたことと、発売前に変えること |
| 誰でも確かめる | 長く使っているという佐藤さんの署名付きの主張と、答えの送り主とハッシュ |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス |
| `actions.jsonl` | 実行スクリプト | すべての取引(569件: 準備、252件の請求と支払い、2回の案内)と、時刻、ハッシュ、ガス。**メーカーと確認する者は、このファイルを読まない。** |
| `loyal_customers.json` / `.md` | こがね食品 | こがね食品の製品を買ったアドレスの月数、個数、金額と、メーカーのルールで長く使ってくれる人 |
| `request.json` | こがね食品 | 依頼の本文(チェーンの外)。keccakハッシュが1回目の案内に入っている |
| `feedback.json` | 各ウォレット | 署名付きの評価4件 |
| `sato_wallet.json` | 佐藤さんのウォレット | 表示した案内と確認の結果。長く使っているという佐藤さんの署名付きの主張 |
| `feedback_review.json` / `.md` | こがね食品 | 各評価の署名と、公開データから計算し直した送り主の購入 |
| `answer.json` | こがね食品 | 答えの本文(チェーンの外)。ハッシュが2回目の案内に入っている |
| `relationship_proof.json` | 誰でも | 佐藤さんの主張と答えの確認 |
| `relationship_sato.md` | 誰でも | 佐藤さんのアドレスとこがね食品の関係。公開データと佐藤さんの署名から |

## 主な結果

| | 結果 |
|---|---|
| 長く使ってくれる人(12か月のうち10か月以上) | 買ったアドレス10のうち3。1位は佐藤さん: 12か月中12か月、100個(ひまわりで76、コンビニで24)、27,680円 |
| 3つのアドレスへの依頼 | 取引1回、33,483ガス |
| 評価 | 署名付き4件、すべて有効。3件は案内したアドレスから(11〜12か月の購入あり、平均4.00)、1件はこがね食品の購入のないアドレスから頼まれずに |
| 評価した人への答え | 取引1回、33,471ガス。3つの変更が、それぞれ利用者の意見に応える |
| 佐藤さんの主張 | 署名は有効。書き換えた主張は拒否される。誰が購入を計算し直しても一致する |
| 新しいコントラクト | なし |
