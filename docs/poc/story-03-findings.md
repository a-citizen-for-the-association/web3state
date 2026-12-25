# Story 03 findings: a politician's money, and the kickback scheme tried again

**Status:** first run, 2026-12-26. Evidence: [`evidence/story-03-politician/`](evidence/story-03-politician/README.md). Storyline agreed with the user the same day ([`story-direction.md`](story-direction.md), step 3, option (B)): an ordinary year of a Diet member's political money, plus a re-enactment of the 2023–24 faction slush-fund scheme. Decision made on the way: political organizations are legal persons by notification, and money between them moves only as recorded spending and income ([ADR 0040](../decisions/0040-political-organizations-as-legal-persons.md)). Items are marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration, not tested).

## A. Today's version

| Step | Today: who stands in between | Who knows what, and when |
|---|---|---|
| Money in | Banks (accounts in the organization's or the representative's name), cash at events and offices | Only the receiving organization |
| Books | The organization's accounting officer; a registered political funds auditor checks the form | Only the receiving organization |
| Report | Filed with the election board or the Minister by the end of March of the next year; published in the autumn | Everyone, up to about 20 months after the money moved, as the organization reported it |
| Donors | Donors over 50,000 yen a year are published with name, address and occupation; party-ticket buyers over 200,000 yen (50,000 yen from 2027, to be confirmed) | Larger donors, by name |
| Finding wrongdoing | Researchers and journalists cross-check reports of many organizations by hand; prosecutors investigate | The 2023–24 scheme came to light this way, years after the money moved |

The 2023–24 scheme: factions held fund-raising parties, members sold tickets above their quotas, and the money above the quota was kept by the members or returned to them, often in cash, and left out of both the faction's and the members' reports.

## 1. Observed in the run

G1. [O] **Every account is public as it happens.** The income and spending of the party, the faction and Aokawa's fund management body were rebuilt from the chain alone, line by line, with dates, counterparties and purpose codes (`reports_realtime.md`). Nobody filed a report. Today the same information for 2027 is published in autumn 2028.
G2. [O] **The unrecorded kickback cannot happen.** The faction's return of 300,000 yen of ticket money to Aokawa's body (K1) was recorded as the faction's spending and the body's income on 2027-12-05, the moment it moved (ADR 0040). There is no way to move money between political organizations that leaves either side's books.
G3. [O] **Faction money paid to a Diet member personally is seen at once.** The faction's 200,000 yen to Aokawa's personal address (K2) appears in the faction's spending, and the researcher identified the payee as a Diet member through the Diet contract (`watch.md`, section 2).
G4. [O] **Passing it through a secretary is seen too.** The faction paid the secretary 150,000 yen as a "staff fee", and the secretary forwarded 150,000 yen to Aokawa the next day (K4). A simple check of payments forwarded to a Diet member within 7 days found it (section 3).
G5. [O] **Ticket money paid off the books lands where everyone can see it.** Two ticket buyers paid 100,000 yen each straight to Aokawa's personal address in the week of the faction's ticket sales (K3). These are inflows to a Diet member's address from people who also bought the faction's tickets and donated to Aokawa's body (section 4).
G6. [O] **Money that bypasses a fund's entry point cannot be spent.** 100,000 yen sent directly to Aokawa's body (K5) stayed unaccounted, and Sato, as anyone may, sent it to the treasury the next day (section 5).
G7. [O] **The legal limits are enforced by the contracts.** Donations, tickets and transfers between organizations went through per-year caps set by the election board. Donors appear as addresses: a resident or a registered corporation, never a name.
G8. [O] **A donor can follow their money.** Sato gave 10,000 yen and can see, at any moment of the year, where Aokawa's body spent its money: staff salary 1,800,000, office rent 600,000, newsletter 300,000 yen (`sato_view.md`).
G9. [O] **Cost.** 135 transactions for the year. A contribution used about 109,000–143,000 gas, a spending about 59,000–76,000, a transfer between organizations about 96,000–113,000 (`actions.jsonl`).

## 2. Paradigm shifts [C]

Ordered by impact.

G10. **Political money moves from self-reported and late to recorded and immediate.** Today the public sees what each organization chose to report, a year or more later. Here the record is the money itself, and there is no separate report to leave things out of. The cross-checking that exposed the 2023–24 scheme, done by hand over years, becomes a script anyone can run on any day (G1–G5).
G11. **The cash route closes.** Today's scheme rested on cash. With no yen cash (ADR 0036), money reaching a politician either passes through a political fund, where it is recorded, or lands in a personal address, where it is visible and becomes part of the personal record the tax office reads (story 01). The scheme's core, money kept off every book, has no place to exist.
G12. **Watching politicians becomes ordinary work.** Today a few researchers and journalists find scandals after the fact. Here any citizen, journalist or opposition party can watch the flows daily, and politicians know it. The likely effect is less a stream of exposed scandals than a change in how political money is raised and spent.
G13. **The paper machinery shrinks.** Reports, their formal audits, the election board's publication and much of the investigation's evidence-gathering are replaced by reading public data. Auditors and investigators keep the part that needs judgement: whether a recorded payment is lawful.
G14. **Political organizations own their money.** As legal persons by notification (ADR 0040), they hold assets and bear responsibility in their own name. A fund management body no longer needs a politician's name to hold property, as happened in the Rikuzankai case.
G15. **Donors are better protected than today.** Today donors over 50,000 yen a year are published by name, address and occupation. Here donors appear as addresses, traceable by legal process, while every amount stays public.

## 3. New challenges, in three kinds

**(1) Premises chosen by this project**
- Diet members' personal addresses are public (the Diet contract; ADR 0012, 0038), so everything they receive personally is visible. *Today:* members' assets are disclosed at set times; their personal accounts are not.
- In this design corporations donate only to parties (ADR 0015), so in this run only individuals bought the faction's tickets. *Today:* corporations may buy any organization's party tickets. This is a rule difference, not a mechanism difference.

**(2) Design tasks with known patterns**
- **Purpose codes:** the purpose of a spending is a free 32-byte text here. A fixed list set by law, with a hash of the receipt, would make spending comparable across organizations.
- **Transfers across election boards:** provisionally both funds must come from the same factory (BACKLOG).
- **The researcher's checks** are a few rules here; a shared open-source checker run by many parties is the natural next step.

**(3) Genuinely open risks**
- **Value that does not move on the chain:** services, goods, jobs for relatives, assets abroad. The chain shows only what passes through it. *Today:* the same, plus cash.
- **Spreading money over many people and many steps:** straw donors each within the caps, or longer chains and delays than a 7-day check catches. The data to trace them exists; proving intent still needs investigation. *Today:* such schemes are found only if someone cross-checks paper reports.

## 4. Not covered by this run

- Election campaign spending, politicians' personal asset disclosure, lobbying.
- Transfers between organizations registered with different election boards.
- Public servants: decided not to be a separate step; public money's flow is shown here through party grants from the treasury ([`story-direction.md`](story-direction.md)).

---

# ストーリー03の気づき: 政治家のお金と、裏金の手口をもう一度(日本語)

**ステータス:** 最初の実行、2026-12-26。エビデンス: [`evidence/story-03-politician/`](evidence/story-03-politician/README.md)。筋書きは同日にユーザーと合意した([`story-direction.md`](story-direction.md)、第3段階、案(B)): 国会議員の政治資金のふつうの1年に、2023〜24年の派閥の裏金の手口の再現を加える。途中で決めたこと: 政治団体は届け出で法人になり、政治団体の間のお金は記録された支出と収入としてだけ動く([ADR 0040](../decisions/0040-political-organizations-as-legal-persons.md))。各項目には**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(検証していないもの)の印を付ける。

## A. 今の社会では

| 段階 | 今: 間に入る者 | 誰が何を、いつ知るか |
|---|---|---|
| 入るお金 | 銀行(団体名か代表者名の口座)、催しや事務所での現金 | 受け取る団体だけ |
| 帳簿 | 団体の会計責任者。登録政治資金監査人が形式を点検する | 受け取る団体だけ |
| 報告 | 翌年3月末までに選挙管理委員会か総務大臣に出し、秋に公表 | 誰でも。ただしお金が動いてから最大で約20か月後に、団体が報告した内容で |
| 献金者 | 年5万円を超える献金者は、氏名、住所、職業が公表される。パーティー券は20万円超(2027年から5万円超。要確認) | 大口の献金者を、実名で |
| 不正の発見 | 研究者や記者が多くの団体の報告書を手作業で突き合わせ、検察が捜査する | 2023〜24年の裏金は、お金が動いてから何年も後に、こうして明るみに出た |

2023〜24年の手口: 派閥が資金集めのパーティーを開き、議員がノルマを超えてパーティー券を売った。ノルマを超えた分は議員が手元に残すか、派閥から議員に戻され(しばしば現金で)、派閥の報告書にも議員側の報告書にも載らなかった。

## 1. 実行で観察したこと

G1. [観察] **すべての収支が、起きたその場で公開される。** 政党、派閥、青川議員の資金管理団体の収入と支出を、チェーンだけから1行ずつ、日付、相手、目的のコードとともに組み立て直した(`reports_realtime.md`)。誰も報告書を出していない。今は、2027年の同じ情報が2028年の秋に公表される。
G2. [観察] **記録されない還流は起こせない。** 派閥がパーティー券の代金のうち30万円を青川議員の団体に戻した(K1)とき、それは動いた瞬間の2027-12-05に、派閥の支出と団体の収入として記録された(ADR 0040)。どちらかの帳簿から外れる形で、政治団体の間のお金を動かす方法はない。
G3. [観察] **派閥から議員個人へのお金は、すぐに見える。** 派閥から青川議員個人のアドレスへの20万円(K2)は、派閥の支出に現れる。研究者は、国会のコントラクトで受け取り手が国会議員だと確かめた(`watch.md`、2節)。
G4. [観察] **秘書を通しても見える。** 派閥が秘書に「スタッフ費」として15万円を払い、秘書が翌日、青川議員に15万円を送った(K4)。「7日以内に国会議員へ送られた支払い」という単純な確認で見つかった(3節)。
G5. [観察] **帳簿の外で払われたパーティー券の代金は、誰にでも見える場所に届く。** 2人の購入者が、派閥のパーティー券の販売と同じ週に、青川議員個人のアドレスにそれぞれ10万円を直接払った(K3)。これは、派閥のパーティー券を買い、青川議員の団体に献金もしている人から、国会議員のアドレスへの入金として現れる(4節)。
G6. [観察] **資金コントラクトの入口を迂回したお金は使えない。** 青川議員の団体に直接送られた10万円(K5)は記録されないまま残り、翌日、佐藤さんが(誰でもできるように)国庫に送った(5節)。
G7. [観察] **法律の上限は、コントラクトが守らせる。** 献金、パーティー券、政治団体の間の移動は、選挙管理委員会が定めた年間上限を通った。献金者はアドレスとして現れる。住民か登録法人かは分かるが、名前は出ない。
G8. [観察] **献金者は、自分のお金の行き先を追える。** 1万円を献金した佐藤さんは、1年のどの時点でも、青川議員の団体が何にお金を使ったかを見られる。スタッフの給与180万円、事務所の家賃60万円、会報30万円(`sato_view.md`)。
G9. [観察] **費用。** 1年で135件の取引。献金は約109,000〜143,000ガス、支出は約59,000〜76,000ガス、政治団体の間の移動は約96,000〜113,000ガスだった(`actions.jsonl`)。

## 2. パラダイムシフト [考察]

影響の大きい順に並べる。

G10. **政治資金が「自己申告で遅れて」から「記録されてその場で」に変わる。** 今、国民が見るのは、各団体が報告すると決めた内容を、1年以上後にである。ここでは、記録がお金そのものであり、何かを書き漏らせる別の報告書はない。2023〜24年の手口を明るみに出した突き合わせは、何年もかけた手作業だったが、誰でもいつでも走らせられるスクリプトになる(G1〜G5)。
G11. **現金の経路が閉じる。** 今の手口は現金の上に成り立っていた。円の現金がない世界(ADR 0036)では、政治家に届くお金は、政治資金コントラクトを通って記録されるか、個人のアドレスに届いて誰にでも見え、税務署が読む個人の記録の一部になるかのどちらかである(ストーリー01)。どの帳簿にも載らないお金、という手口の核心が存在する場所がない。
G12. **政治家を見張ることが、ふつうの作業になる。** 今は、少数の研究者や記者が、事後に不正を見つける。ここでは、どの市民も記者も野党も、日々お金の流れを見られ、政治家もそれを知っている。起こりそうなのは、明るみに出る不正の連続よりも、政治資金の集め方と使い方そのものの変化である。
G13. **紙の仕組みが縮む。** 報告書、その形式的な監査、選挙管理委員会の公表、捜査での証拠集めの多くが、公開データを読むことに置き換わる。監査人と捜査機関には、判断が要る部分、つまり記録された支払いが合法かどうかが残る。
G14. **政治団体が自分のお金を持つ。** 届け出で法人になるので(ADR 0040)、団体は自分の名前で財産を持ち、責任を負う。陸山会事件のように、資金管理団体が財産を持つのに政治家の名前を借りる必要はない。
G15. **献金者は今より守られる。** 今、年5万円を超える献金者は、氏名、住所、職業が公表される。ここでは、献金者はアドレスとして現れ、法的な手続きで特定でき、金額はすべて公開されたままである。

## 3. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- 国会議員の個人のアドレスは公開される(国会のコントラクト。ADR 0012、0038)ので、議員個人が受け取るものはすべて見える。*今は:* 議員の資産は決まった時期に公開されるが、個人の口座は公開されない。
- この設計では法人は政党にしか献金できない(ADR 0015)ので、この実行では個人だけが派閥のパーティー券を買った。*今は:* 法人もどの団体のパーティー券でも買える。これはルールの違いで、仕組みの違いではない。

**(2) 既知のやり方がある設計の課題**
- **目的のコード:** ここでは支出の目的は32バイトの自由な文字列である。法律で定めた一覧と、領収書のハッシュを組み合わせれば、団体をまたいで支出を比べられる。
- **選挙管理委員会をまたぐ移動:** 当面、2つの資金コントラクトは同じファクトリーから作られていなければならない(BACKLOG)。
- **研究者の確認:** ここでは少数の規則である。多くの人が走らせる、共有のオープンソースの確認ツールが自然な次の一歩である。

**(3) 本当に開かれたリスク**
- **チェーンの上を動かない価値:** サービス、物品、親族への職、海外の資産。チェーンに見えるのは、そこを通ったものだけである。*今は:* 同じことに加えて、現金もある。
- **多くの人と多くの段階にお金を分けること:** それぞれ上限内に収まる名義を借りた献金者や、7日の確認では捕まらない長い経路と遅れ。たどるためのデータはあるが、意図の立証には引き続き捜査が要る。*今は:* こうした手口は、誰かが紙の報告書を突き合わせたときにしか見つからない。

## 4. 今回の範囲外

- 選挙運動の費用、議員個人の資産公開、ロビー活動。
- 異なる選挙管理委員会に届け出た政治団体の間の移動。
- 公務員: 独立した段階にしないと決めた。公金の流れは、ここでは国庫からの政党交付金として示している([`story-direction.md`](story-direction.md))。
