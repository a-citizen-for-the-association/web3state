# Evidence: Story 05b — a stolen key, and heirs who disagree

**Run:** `contracts/script/poc/story05b/run.sh` (local anvil chain, provisional contracts from `contracts/src`; builds on story 05's setup). The run is deterministic: re-running produces the same addresses, transaction hashes and results. First run 2026-12-26. Chosen by the user the same day (option (A): finish the hypothesis check). Findings: [`../../story-05b-findings.md`](../../story-05b-findings.md). Decision: [ADR 0041](../../../decisions/0041-estate-division-by-asset.md).

## Story as run

| Item | Value |
|---|---|
| Setup | Story 05's (Fujiwara: 300,000,000 yen, two parcels, 600 shares), plus Sato with 2,000,000 yen and a thief, both residents |
| 2027-06-01 | Sato's phone is stolen. The thief sends 100,000 yen to an unregistered address, tries 1,000,000 more (refused), sends 1,000,000 to his own registered address. Sato reports in person at 11:00; the city suspends the address; the thief's next transfer is refused |
| 2027-06-02 to 07-09 | The city registers Sato's new address and proposes the heavy path; the thief's veto is refused; the Court confirms the suspension and approves the path; after 30 days Sato executes it |
| 2027-10-01 | Fujiwara dies. On 10-05 the city proposes the statutory shares; the younger child objects (off-chain); the Court does not approve |
| 2028-04-14 to 05-22 | The family court decides a division by asset; the city proposes it (`proposeDivided`); the Court approves by judgment; executed after 30 days |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses (Sato's new address and the thief's unregistered address are not listed) |
| `sato_new.json` | Sato | His new address |
| `actions.jsonl` | Driver | Every transaction (64), and the refused attempts with their reasons |
| `objection.json` | The younger child | The objection to the statutory shares (off-chain) |
| `division_decision.json` | The family court | The division by asset; its hash is the Court judgment's hash |
| `key_theft.md` | Report | The theft, step by step, and Sato's balance at his new address |
| `disputed_estate.md` | Report | The proposals, what each heir received, the tax split |

## Key results

| | Result |
|---|---|
| What the thief got | 100,000 yen to an unregistered address (the cap); 1,000,000 yen to his own registered address (identified) |
| Refused | 1,000,000 more to the unregistered address; any transfer after the report; the veto |
| Sato without his money | 38 days (report 2027-06-01 → execution 2027-07-09) |
| Estate frozen during the dispute | About 7.5 months (2027-10-01 → 2028-05-22) |
| Division executed | Elder child: both parcels (whole tokens) + 140,010,000 yen; younger child: 600 shares + 159,990,000 yen; 280,000,000 yen each in value, within 10,000 |
| Tax | 179,100,000 yen, split by what each acquired |
| Gas | Divided proposal about 451,000; its execution about 357,000 |

---

# エビデンス: ストーリー05b — 盗まれた鍵と、意見が分かれる相続人(日本語)

**実行:** `contracts/script/poc/story05b/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用。ストーリー05の準備の上に組み立てる)。実行結果は決定的で、再実行しても同じアドレス、取引ハッシュ、結果になる。最初の実行は2026-12-26。同日にユーザーが選んだ(案(A): 仮説の検証を仕上げる)。気づき: [`../../story-05b-findings.md`](../../story-05b-findings.md)。決定: [ADR 0041](../../../decisions/0041-estate-division-by-asset.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 準備 | ストーリー05のもの(藤原さん: 3億円、2つの土地、600株)に、200万円を持つ佐藤さんと、泥棒を加える(どちらも住民) |
| 2027-06-01 | 佐藤さんの携帯が盗まれる。泥棒は未登録のアドレスに10万円を送り、さらに100万円を試し(拒否)、自分の登録されたアドレスに100万円を送る。11時に佐藤さんが窓口で届け出て、市がアドレスを一時停止し、泥棒の次の送金は拒否される |
| 2027-06-02〜07-09 | 市が佐藤さんの新しいアドレスを登録し、重い手続きを提案する。泥棒の拒否権は拒否される。裁判所が一時停止を確定し、手続きを承認する。30日後に佐藤さんが実行する |
| 2027-10-01 | 藤原さんが亡くなる。10-05に市が法定相続分を提案するが、次男が異議を出し(チェーンの外)、裁判所は承認しない |
| 2028-04-14〜05-22 | 家庭裁判所が資産ごとの分割を決め、市がそれを提案し(`proposeDivided`)、裁判所が判決で承認し、30日後に実行される |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス(佐藤さんの新しいアドレスと泥棒の未登録のアドレスは載せない) |
| `sato_new.json` | 佐藤さん | 新しいアドレス |
| `actions.jsonl` | 実行スクリプト | すべての取引(64件)と、拒否された試みとその理由 |
| `objection.json` | 次男 | 法定相続分への異議(チェーンの外) |
| `division_decision.json` | 家庭裁判所 | 資産ごとの分割。そのハッシュが裁判所の判決のハッシュになる |
| `key_theft.md` | 報告 | 盗難の経過と、新しいアドレスでの佐藤さんの残高 |
| `disputed_estate.md` | 報告 | 提案、各相続人が受け取ったもの、税の分け方 |

## 主な結果

| | 結果 |
|---|---|
| 泥棒が得たもの | 未登録のアドレスへ10万円(上限)。自分の登録されたアドレスへ100万円(身元が分かる) |
| 拒否されたもの | 未登録のアドレスへのさらに100万円、届け出の後のすべての送金、拒否権 |
| 佐藤さんがお金を使えなかった期間 | 38日(届け出2027-06-01 → 実行2027-07-09) |
| 争いの間の遺産の凍結 | 約7.5か月(2027-10-01 → 2028-05-22) |
| 実行された分割 | 長男: 2つの土地(トークンのまま)+1億4,001万円。次男: 600株+1億5,999万円。価値で各2億8,000万円(差は1万円以内) |
| 税 | 1億7,910万円を、各自が取得した分に応じて分ける |
| ガス | 分割の提案は約451,000、その実行は約357,000 |
