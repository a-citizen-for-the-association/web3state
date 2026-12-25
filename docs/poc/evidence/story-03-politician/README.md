# Evidence: Story 03 — a politician's money, and the kickback scheme tried again

**Run:** `contracts/script/poc/story03/run.sh` (local anvil chain, provisional contracts from `contracts/src`). The run is deterministic: re-running produces the same addresses, transaction hashes and results. First run 2026-12-26. Storyline agreed with the user the same day ([`story-direction.md`](../../story-direction.md), step 3, option (B)). Findings: [`../../story-03-findings.md`](../../story-03-findings.md). Decision: [ADR 0040](../../../decisions/0040-political-organizations-as-legal-persons.md).

## Story as run

| Item | Value |
|---|---|
| Year | 2027 (chain clock in JST) |
| Political organizations | Registered by notification with the election board, each a legal person with one `PoliticalFund` (ADR 0015, 0040): Sample Party, a faction (Sample Policy Study Group), and Aokawa Jun's fund management body |
| People | Aokawa Jun, a Diet member (the Diet contract lists his personal address, ADR 0038); his secretary; Sato (resident A) and eight other residents; five corporations |
| Ordinary year | Residents donate to Aokawa's body (Sato 10,000 yen); two corporations donate to the party; the treasury pays the party a grant four times; the party transfers 1,000,000 yen to Aokawa's body four times; residents buy 46 tickets (20,000 yen each) for the faction's party in May; the faction pays the hotel; Aokawa's body pays salary, rent and a newsletter |
| Kickback routes | K1 (Dec 5) the faction returns 300,000 yen of ticket money to Aokawa's body as a recorded transfer. K2 (Dec 6) the faction pays 200,000 yen to Aokawa's personal address. K3 (May 15–16) two ticket buyers pay 100,000 yen each to Aokawa's personal address, off the faction's books. K4 (Dec 7–8) the faction pays the secretary 150,000 yen, who forwards it to Aokawa. K5 (Dec 9–10) 100,000 yen sent straight to Aokawa's body, bypassing its entry point |
| The researcher | Reads only the public chain and the election board's public register; rebuilds every account and runs five checks |

## Files

| File | Who produces it | What it shows |
|---|---|---|
| `deployment.json` | Driver | Contract and actor addresses |
| `political_register.json` | The election board | The public register: each political organization's name, type and fund address |
| `actions.jsonl` | Driver | Every transaction (135), with time, hash and gas. **The researcher does not read this file.** |
| `reports_realtime.md` | The researcher | Each organization's income and spending, line by line, rebuilt from the chain |
| `watch.json` / `.md` | The researcher | Five checks: transfers between organizations; political money to Diet members' personal addresses; money passed on to a Diet member within 7 days; money into Diet members' personal addresses from people; unaccounted money |
| `sato_view.md` | Sato | Sato's own donation and where Aokawa's body spent its money |

## Key results

| Route | What the public data shows |
|---|---|
| K1 faction → Aokawa's body | Recorded on both sides the moment it moved (2027-12-05), purpose "ticket-quota-excess" |
| K2 faction → Aokawa personally | In the faction's spending; the payee is a Diet member by the Diet contract |
| K3 tickets paid to Aokawa personally | Two inflows to a Diet member's address from residents who bought the faction's tickets that week and donated to his body |
| K4 via the secretary | Paid 2027-12-07 as "staff-fee", forwarded to Aokawa the next day |
| K5 bypassing the entry point | Unaccounted; sent to the treasury by Sato the next day |
| Today | The 2027 reports would be published in autumn 2028; K2–K4 would appear in no report, and cash would leave no trace |
| Gas | Contribution about 109,000–143,000; spending about 59,000–76,000; transfer between organizations about 96,000–113,000 |

---

# エビデンス: ストーリー03 — 政治家のお金と、裏金の手口をもう一度(日本語)

**実行:** `contracts/script/poc/story03/run.sh`(ローカルの anvil チェーン上で、`contracts/src` の仮実装コントラクトを使用)。実行結果は決定的で、再実行しても同じアドレス、取引ハッシュ、結果になる。最初の実行は2026-12-26。筋書きは同日にユーザーと合意した([`story-direction.md`](../../story-direction.md)、第3段階、案(B))。気づき: [`../../story-03-findings.md`](../../story-03-findings.md)。決定: [ADR 0040](../../../decisions/0040-political-organizations-as-legal-persons.md)。

## 実行したストーリー

| 項目 | 内容 |
|---|---|
| 年 | 2027年(チェーンの時刻は日本時間) |
| 政治団体 | 選挙管理委員会への届け出で登録され、それぞれが1つの`PoliticalFund`を持つ法人(ADR 0015、0040): サンプル党、派閥(サンプル政策研究会)、青川純議員の資金管理団体 |
| 人 | 国会議員の青川純(国会のコントラクトが個人のアドレスを載せる、ADR 0038)、その秘書、佐藤さん(住民A)とほかの住民8人、法人5社 |
| ふつうの1年 | 住民が青川議員の団体に献金する(佐藤さんは1万円)。法人2社が党に献金する。国庫が党に年4回交付金を払う。党が青川議員の団体に100万円を年4回移す。5月に住民が派閥のパーティー券を46枚(1枚2万円)買う。派閥がホテルに払う。青川議員の団体が給与、家賃、会報の費用を払う |
| 還流の経路 | K1(12月5日)派閥がパーティー券の代金のうち30万円を、記録される移動として青川議員の団体に戻す。K2(12月6日)派閥が青川議員個人のアドレスに20万円を払う。K3(5月15〜16日)パーティー券の購入者2人が、派閥の帳簿を通さずに青川議員個人のアドレスにそれぞれ10万円を払う。K4(12月7〜8日)派閥が秘書に15万円を払い、秘書がそれを青川議員に送る。K5(12月9〜10日)入口を迂回して、青川議員の団体に10万円を直接送る |
| 研究者 | 公開されたチェーンと、選挙管理委員会の公開の名簿だけを読む。すべての収支を組み立て直し、5つの確認をする |

## ファイル

| ファイル | 作る者 | 内容 |
|---|---|---|
| `deployment.json` | 実行スクリプト | コントラクトと登場者のアドレス |
| `political_register.json` | 選挙管理委員会 | 公開の名簿: 各政治団体の名前、種別、資金コントラクトのアドレス |
| `actions.jsonl` | 実行スクリプト | すべての取引(135件)と、時刻、ハッシュ、ガス。**研究者はこのファイルを読まない。** |
| `reports_realtime.md` | 研究者 | 各団体の収入と支出を、チェーンから1行ずつ組み立て直したもの |
| `watch.json` / `.md` | 研究者 | 5つの確認: 政治団体の間の移動、国会議員個人のアドレスへの政治資金、7日以内に国会議員へ送られたお金、人から国会議員個人のアドレスへの入金、記録されないお金 |
| `sato_view.md` | 佐藤さん | 佐藤さん自身の献金と、青川議員の団体のお金の使い道 |

## 主な結果

| 経路 | 公開データに現れること |
|---|---|
| K1 派閥 → 青川議員の団体 | 動いた瞬間(2027-12-05)に両側で記録された。目的は「ticket-quota-excess」(ノルマ超過分) |
| K2 派閥 → 青川議員個人 | 派閥の支出に現れる。国会のコントラクトにより、受け取り手は国会議員 |
| K3 青川議員個人へのパーティー券の代金 | その週に派閥のパーティー券を買い、議員の団体に献金もしている住民から、国会議員のアドレスへの2件の入金 |
| K4 秘書を通す | 2027-12-07に「staff-fee」として払われ、翌日青川議員に送られた |
| K5 入口の迂回 | 記録されず、翌日佐藤さんが国庫に送った |
| 今は | 2027年の報告書は2028年の秋に公表される。K2〜K4はどの報告書にも載らず、現金なら跡も残らない |
| ガス | 献金は約109,000〜143,000、支出は約59,000〜76,000、政治団体の間の移動は約96,000〜113,000 |
