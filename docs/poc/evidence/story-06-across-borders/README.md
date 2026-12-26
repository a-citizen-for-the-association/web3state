# Evidence: Story 06 — people across borders

**Run:** `contracts/script/poc/story06/run.sh` (local anvil chain, provisional contracts from `contracts/src`, plus a PoC-only stand-in DAO). About three minutes. Findings: [`../../story-06-findings.md`](../../story-06-findings.md). Decision: [ADR 0042](../../../decisions/0042-standing-gifts-from-each-person.md).

**How the crowd's transactions are sent.** The 10,000 residents' and the community voters' transactions are real transactions whose sender is each person's address, but the test node sends them by impersonation (it does not hold their keys), mined in blocks one second apart. Gas for these addresses is set on the test node; it is not part of the story. The node's base fee is fixed at zero so that thousands of transactions can be mined in order. Everything else is sent with `cast` as in the other stories.

## Story as run

| Item | Value |
|---|---|
| Country A | Has web3state's mechanisms (the digital yen and its registry stand for A's) |
| Country B | Has none; its people's movement (20,000 people in the story) runs a stand-in DAO (`CommunityDAOStandIn`, PoC only), where the user's next project, community network, is meant to be |
| 2027-01-01 | 10,000 residents of A register, receive money, approve `PledgeBook` and pledge 1,000 yen a month to the community's address in B (unregistered) |
| 2027-01-02 | B's coordinators add 200 voters, five project leads, and, without being able to tell, 20 addresses one person controls |
| 5th of each month | A keeper collects every pledge in batches of 400; each gift leaves the member's own address |
| February, August | Project proposals (forest, solar, water, school; in August a community hall); members vote; passed proposals are paid; leads change part into local currency at an exchanger in B |
| July | 100 members cancel; the last 50 members have no money left after June |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses |
| `sybil_addresses.json` | Driver | For the evidence reader: the 20 addresses one person controls (the stand-in cannot know) |
| `actions.jsonl` | Driver | Single transactions with time, hash and gas; the crowd steps as summary lines |
| `across_borders.md` | Report | Gifts by month, decisions and payments, the public indicator, cost |
| `community_votes.md` | Report | Each proposal's votes, and what the 20 addresses changed |
| `by_month.json` | Report | Monthly figures |

## Key results

| | Result |
|---|---|
| Gifts in 2027 | 119,100 gifts, 119,100,000 yen: 10,000,000 a month to June, 9,850,000 from July |
| Largest amount any member sent to an unregistered address in a month | 1,000 yen (cap 100,000 per 30 days) |
| Cancellations and failures | 100 cancelled in July; 50 failed from July (no money), each recorded, none blocking others |
| Community decisions | 8 proposals, 7 passed, 74,000,000 yen paid; 23,000,000 yen changed at the exchanger in B |
| The 20 addresses | Turned the community-hall vote from 95–105 (fail) into 115–105 (pass) |
| Public indicator at year end | 119,100,000 yen at unregistered addresses |
| Gas per gift | About 63,200 (batches of 400); a plain transfer is 48,580 |

---

# エビデンス: ストーリー06 — 国境を越える人々(日本語)

**実行:** `contracts/script/poc/story06/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトと、PoC専用の代わりのDAOを使用)。約3分。気づき: [`../../story-06-findings.md`](../../story-06-findings.md)。決定: [ADR 0042](../../../decisions/0042-standing-gifts-from-each-person.md)。

**大勢の取引の送り方。** 1万人の住民とコミュニティの投票者の取引は、それぞれの人のアドレスを送り手とする本物の取引だが、テスト用ノードがなりすましの機能で送る(ノードは鍵を持たない)。1秒ずつ離れたブロックに入れる。これらのアドレスのガスはテスト用ノードで与えたもので、ストーリーの一部ではない。何千もの取引を順番どおりに入れるため、ノードの手数料の基準額は0に固定した。それ以外は、ほかのストーリーと同じく`cast`で送る。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 国A | web3stateの仕組みを持つ(デジタル円と登録簿が国Aのものの代わり) |
| 国B | 仕組みを持たない。民衆の運動(ストーリーでは2万人)が、代わりのDAO(`CommunityDAOStandIn`、PoC専用)を使う。ユーザーの次の取り組みcommunity networkが入る場所 |
| 2027-01-01 | 国Aの1万人の住民が登録され、お金を受け取り、`PledgeBook`に引き出しを許可し、国Bのコミュニティのアドレス(未登録)に月1,000円を約束する |
| 2027-01-02 | 国Bの世話役が、200人の投票者、5人のプロジェクトの責任者、そして見分けられないまま、1人が持つ20のアドレスを参加者に加える |
| 毎月5日 | 集金役が400件ずつすべての約束を集める。どの支援も参加者自身のアドレスから出る |
| 2月、8月 | プロジェクトの提案(植林、太陽光、水、学校、8月には集会所)。参加者が投票し、可決されたものに払う。責任者は一部を国Bの両替業者で現地の通貨に替える |
| 7月 | 100人が解約する。最後の50人は6月の後にお金が尽きる |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス |
| `sybil_addresses.json` | 実行スクリプト | エビデンスの読者のため: 1人が持つ20のアドレス(代わりのDAOは知りえない) |
| `actions.jsonl` | 実行スクリプト | 個別の取引と時刻、ハッシュ、ガス。大勢の手順は要約の行 |
| `across_borders.md` | 報告 | 月ごとの支援、決定と支払い、公開の指標、費用 |
| `community_votes.md` | 報告 | 各提案の投票と、20のアドレスが変えたもの |
| `by_month.json` | 報告 | 月ごとの数字 |

## 主な結果

| | 結果 |
|---|---|
| 2027年の支援 | 119,100件、1億1,910万円。6月までは月1,000万円、7月からは月985万円 |
| 参加者1人が1か月に未登録のアドレスへ送った最大額 | 1,000円(上限は30日で10万円) |
| 解約と失敗 | 7月に100人が解約。50人が7月から失敗(お金がない)。それぞれ記録され、ほかを止めない |
| コミュニティの決定 | 8つの提案のうち7つが可決、7,400万円を支払い。2,300万円を国Bの両替業者で両替 |
| 20のアドレス | 集会所の投票を95対105(否決)から115対105(可決)に変えた |
| 年末の公開の指標 | 未登録のアドレスに1億1,910万円 |
| 支援1件のガス | 約63,200(400件ずつ)。ただの送金は48,580 |
