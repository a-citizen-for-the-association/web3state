# Evidence: Story 05 — the wealthy: a land sale, money abroad, and inheritance

**Run:** `contracts/script/poc/story05/run.sh` (local anvil chain, provisional contracts from `contracts/src`). The run is deterministic: re-running produces the same addresses, transaction hashes and results. First run 2026-12-26. Storyline agreed with the user the same day ([`story-direction.md`](../../story-direction.md), step 3, the wealthy, option (B)). Findings: [`../../story-05-findings.md`](../../story-05-findings.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST) |
| Fujiwara | Founder of Fujiwara Shoji. Holds 300,000,000 yen, two parcels (home and a rental lot, agent: his judicial scrivener) and 600 of 1,000 shares |
| 2027-03-10 | Sells the rental lot to a property company for 80,000,000 yen, in one settlement transaction |
| 2027-06-28 | Dividend of 10,000 yen a share |
| 2027-08-05/06 | Tries to send 5,000,000 yen to his own unregistered address (refused), sends 100,000 yen (within the cap), sends 30,000,000 yen to a licensed exchanger with a declaration |
| 2027-10-01 | Dies; the city ends his registration. Nobody holds his key |
| Heavy path | City proposes the heirs (two children, half each) on 10-05; the Court approves by judgment (two of three judges) on 10-12; executed after the 30-day waiting period on 11-12 |
| Inheritance tax | Computed by the tax office from the chain at the block of death, the flagged outflows, the exchanger's report and its own valuations; paid by the heirs on 12-10 |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses (his unregistered address is not listed) |
| `actions.jsonl` | Driver | Every transaction (55), with time, hash and gas, and the refused attempt with its reason |
| `exchanger_declaration.json` | The exchanger | Purpose and source of the 30,000,000 yen, reported to the authorities (off-chain) |
| `valuation.json` | The tax office | Its valuations of the land (road price) and the shares (off-chain, illustrative) |
| `inheritance_tax.json` / `.md` | The tax office | The estate at the block of death, the flagged outflows, the tax by heir |
| `heirs_after.md` | Anyone | What each heir holds after the heavy path |
| `public_view_fujiwara.md` | Anyone | What Fujiwara's address showed the day before he died |
| `unregistered_total.md` | Anyone | The public indicator of digital yen at unregistered addresses |

## Key results

| | Result |
|---|---|
| Land sale | Title and 80,000,000 yen exchanged in one transaction |
| Money abroad | 5,000,000 yen direct: refused (cap 100,000 per 30 days). 30,000,000 yen through the exchanger: declared and reported; the transfer is public |
| Death to assets with the heirs | 6 weeks (2027-10-01 → 11-12): proposal, judgment, 30-day waiting period, one execution |
| Each heir | 177,950,000 yen of his money, a one-half share of the home, 300 shares |
| Estate and tax | 566,000,000 yen (including the flagged outflows); tax 181,800,000 yen, paid 10 weeks after the death |
| Bug found | The co-ownership split gave the second heir a quarter; fixed in `RealEstateToken`, test extended |
| Gas | Settlement about 229,000 + 162,000; the inheritance execution about 780,000 |

---

# エビデンス: ストーリー05 — 富裕層: 土地の売却、国外へのお金、相続(日本語)

**実行:** `contracts/script/poc/story05/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用)。実行結果は決定的で、再実行しても同じアドレス、取引ハッシュ、結果になる。最初の実行は2026-12-26。筋書きは同日にユーザーと合意した([`story-direction.md`](../../story-direction.md)、第3段階、富裕層、案(B))。気づき: [`../../story-05-findings.md`](../../story-05-findings.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間) |
| 藤原さん | 藤原商事の創業者。3億円、2つの土地(自宅と賃貸用の土地。代理人は司法書士)、1,000株のうち600株を持つ |
| 2027-03-10 | 賃貸用の土地を不動産会社に8,000万円で売る。決済は1回の取引 |
| 2027-06-28 | 1株1万円の配当 |
| 2027-08-05/06 | 自分の未登録のアドレスに500万円を送ろうとして拒否され、上限内の10万円を送り、申告付きで3,000万円を両替業者に送る |
| 2027-10-01 | 亡くなる。市が登録を終える。誰も鍵を持っていない |
| 重い手続き | 10-05に市が相続人(2人の子、半分ずつ)を提案し、10-12に裁判所が判決で承認し(3人中2人の裁判官)、30日の待機期間の後、11-12に実行 |
| 相続税 | 税務署が、死亡したブロックでのチェーン、確認が要る流出、両替業者の報告、自らの評価から計算し、12-10に相続人が納める |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス(未登録のアドレスは載せない) |
| `actions.jsonl` | 実行スクリプト | すべての取引(55件)と、時刻、ハッシュ、ガス。拒否された試みとその理由 |
| `exchanger_declaration.json` | 両替業者 | 3,000万円の目的と出所。当局に報告(チェーンの外) |
| `valuation.json` | 税務署 | 土地(路線価)と株式の評価(チェーンの外、例示の値) |
| `inheritance_tax.json` / `.md` | 税務署 | 死亡したブロックでの遺産、確認が要る流出、相続人ごとの税 |
| `heirs_after.md` | 誰でも | 重い手続きの後に各相続人が持つもの |
| `public_view_fujiwara.md` | 誰でも | 亡くなる前日に藤原さんのアドレスが見せていたもの |
| `unregistered_total.md` | 誰でも | 未登録のアドレスにあるデジタル円の公開の指標 |

## 主な結果

| | 結果 |
|---|---|
| 土地の売却 | 権利と8,000万円を1回の取引で交換 |
| 国外へのお金 | 直接の500万円は拒否(30日で10万円の上限)。両替業者を通した3,000万円は申告・報告され、送金は公開される |
| 死亡から相続人の手元まで | 6週間(2027-10-01 → 11-12): 提案、判決、30日の待機期間、1回の実行 |
| 各相続人 | 1億7,795万円、自宅の2分の1の持分、300株 |
| 遺産と税 | 5億6,600万円(確認が要る流出を含む)。税1億8,180万円を死亡の10週間後に納付 |
| 見つかった不具合 | 共有の分割で2人目の相続人が4分の1になっていた。`RealEstateToken`を修正し、テストを広げた |
| ガス | 決済は約229,000+162,000、相続の実行は約780,000 |
