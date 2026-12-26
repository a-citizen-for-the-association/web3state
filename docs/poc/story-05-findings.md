# Story 05 findings: the wealthy — a land sale, money abroad, and inheritance

**Status:** first run, 2026-12-26. Evidence: [`evidence/story-05-wealthy/`](evidence/story-05-wealthy/README.md). Storyline agreed with the user the same day ([`story-direction.md`](story-direction.md), step 3, the wealthy, option (B)). This step tests the weak side of the paper's working hypothesis: that the chain suits ordinary retail activity but has large drawbacks for large values, real estate and inheritance (privacy leaks, frozen assets, key loss, complex succession). Items are marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration, not tested). *Updated by [story 05b](story-05b-findings.md) (2026-12-26): key theft, heirs who disagree, and division by asset ([ADR 0041](../decisions/0041-estate-division-by-asset.md)); its section 2 has the hypothesis check with all cases.*

## A. Today's version

| Scene | Today | Intermediaries |
|---|---|---|
| Selling land | Contract, payment and registration on the same day; the price by bank transfer; the scrivener files the registration | Estate agent, judicial scrivener, banks, Legal Affairs Bureau |
| Money abroad | Bank remittance (over 1,000,000 yen reported to the state); foreign account information exchanged between countries (CRS, from 2018); exit tax on securities of 100 million yen or more (to be confirmed) | Banks, tax office |
| Inheritance | Accounts frozen at death; birth-to-death family registers collected to fix the heirs; a division agreement; transfers at every bank, broker and the land registry (land registration compulsory since 2024); inheritance tax return within 10 months | Banks, brokers, scrivener, tax accountant, lawyer, Legal Affairs Bureau, tax office |
| Knowing the estate | The family's own search and declaration; omissions are often found in tax audits | Tax accountant, tax office |

## 1. Observed in the run

R1. [O] **The land sale moved title and money in one step.** The buyer deposited 80,000,000 yen with the land registry, Fujiwara's agent (his judicial scrivener) approved the buyer, and Fujiwara closed: the parcel and the money changed hands in one transaction. No bank, and no same-day coordination of payment and registration (`actions.jsonl`, 2027-03-10).
R2. [O] **Money cannot slip abroad unseen.** Fujiwara's 5,000,000 yen to his own unregistered address was refused by the digital yen's rule (over the cap of 100,000 yen per 30 days). 100,000 yen within the cap went through. 30,000,000 yen through a licensed exchanger went through, with a declaration of purpose and source that the exchanger reports (ADR 0035; `exchanger_declaration.json`). The transfer to the exchanger is public, and the total at unregistered addresses (100,000 yen) is an indicator anyone can compute (`unregistered_total.md`).
R3. [O] **Inheritance moved everything at once.** After the city ended Fujiwara's registration on 2027-10-01, his assets waited. The city proposed the heirs and shares on 10-05, the Court approved by a judgment of two of three judges on 10-12, and after the 30-day public waiting period anyone executed it on 11-12. One transaction split the money (177,950,000 yen each), the home (two co-ownership tokens of one half) and the shares (300 each) between the two children (`heirs_after.md`).
R4. [O] **The estate was known from the chain.** At the block of death the tax office read his digital yen (355,900,000), his land token and his 600 shares, and listed the outflows of the past three years that need questions: 100,000 yen to an unregistered address, 30,000,000 yen to a licensed exchanger (with the exchanger's report). With its own valuations (land by the road-price method, shares by the valuation rules), it computed 181,800,000 yen of inheritance tax, which the heirs paid on 2027-12-10: ten weeks after the death (`inheritance_tax.md`). Today the return is due ten months after death.
R5. [O] **A wealthy person's fortune is visible at the address.** Anyone who knew Fujiwara's address saw 355,900,000 yen, a land token (a salted hash, no lot number) and 600 shares of a named company, and his history: the land sale, the dividend, the money sent abroad (`public_view_fujiwara.md`).
R6. [O] **The run found a bug in the land registry.** When a parcel was split among heirs, the second heir received a quarter instead of a half: in Solidity, copying a struct in memory makes an alias, so each heir's share compounded the previous one. The existing test had checked only the first heir. Fixed in `RealEstateToken`, with the test extended to the second heir (it fails before the fix; 84 tests pass after).
R7. [O] **Cost.** 55 transactions. Opening the land settlement used about 229,000 gas, closing it 162,000; the inheritance in one execution about 780,000.

## 2. The hypothesis, checked

The user's hypothesis listed four drawbacks for large values, real estate and inheritance. This run supports one of them and not the other three.

| Drawback in the hypothesis | What the run showed | Verdict |
|---|---|---|
| Privacy leaks | The whole fortune is visible to anyone who knows the address (R5) | **Confirmed.** This is the real cost for the wealthy |
| Frozen assets | Frozen for six weeks by design, between death and the heavy path (R3) | **Not worse than today.** Today's accounts are frozen at death and released over months |
| Key loss | Not run separately; it takes the same heavy path as death | Neutral: tedious by design, but complete |
| Complex succession | One proposal, one judgment, one execution moved money, land and shares; the tax was computed from the chain (R3, R4) | **Simpler and faster than today,** on condition that the heirs take the statutory shares (see section 4) |
| (Large values) | The land sale was safer than today, at a fixed cost whatever the price (R1) | No drawback seen |

So this run does not support "retail only on the chain". It supports a narrower statement: **for the wealthy, the chain's main cost is visibility, not procedure.** The paper should test this against the remaining cases (estate division by asset, key loss, disputes) before concluding.

## 3. Paradigm shifts [C]

Ordered by impact.

R8. **Inheritance becomes weeks of procedure, not months.** Collecting family registers, closing accounts at each bank and broker, and re-registering land and shares are replaced by one proposal, one judgment and one execution. The estate on the chain is known completely at the block of death. The work left for professionals is judgement: valuation, disputes, wills.
R9. **Domestic wealth cannot be hidden.** Today undeclared assets are found, if at all, by tax audits. Here every asset on the chain is listed at death, and money that left the address left a trail: a public transfer and, through an exchanger, a report. Inheritance tax becomes fairer between those who hide and those who do not.
R10. **Capital flight is visible, not blocked.** The cap stops a resident from quietly sending large sums to unregistered addresses; larger amounts go through licensed exchangers with declarations; the total abroad is a public indicator. The response to a rising total is a change of law, decided in the open (ADR 0035).
R11. **Real estate settlement risk disappears.** The deposit, the title and the money are handled by the land registry itself in one transaction. The bank's role in settlement ends; the scrivener's role continues as the owner's agent.
R12. **Visibility may change how wealth is held.** If personal fortunes are visible, wealthy people may hold more through corporations, whose holdings are public anyway (ADR 0012), or through trusts and funds at registered addresses. A demand for personal security and privacy services may grow.

## 4. New challenges, in three kinds

**(1) Premises chosen by this project**
- A fortune is visible at the address level (ADR 0039); misusing a known address-person link is punished by law. *Today:* wealth is private, but leaks through registries, lifestyle and data breaches.
- After a death, whoever holds the key can still move the digital yen; inheritance law applies off-chain (certified-stablecoin spec, ADR 0031). In this run nobody held the key.

**(2) Design tasks with known patterns**
- **Estate division by asset:** the heavy path applies one ratio to every asset. A division agreement that gives the house to one child and the shares to the other needs per-asset allocation in the proposal.
- **Valuation:** land and unlisted-share values stay off-chain; linking the official road-price data by hash would make the computation reproducible by the heirs.
- **Exchanger declarations:** anchoring each declaration's hash on the chain would let the tax office and the heir show that a report exists, without publishing it.
- **Implementation review:** R6 shows that provisional contracts need tests of every party in multi-party operations, not only the first.

**(3) Genuinely open risks**
- **Security of visibly wealthy people:** being identifiable as rich invites targeted crime and fraud. Punishing misuse of the link does not undo an attack. *Today:* the wealthy are also targeted, through lists and leaks, but less precisely.
- **Splitting money across many people:** the cap is per sender, so many registered senders (relatives, employees) could each send within the cap. The flows are public and traceable, but proving coordination needs investigation. *Today:* the same with cash couriers and many bank accounts.
- **Assets outside the chain and abroad:** art, foreign property bought with money already abroad, and other countries' assets are outside what the chain lists. *Today:* the same, with CRS as a partial view.

## 5. Not covered by this run

- Key loss, disputes among heirs, wills, heirs abroad.
- Listed shares (clearing house), mortgages.
- Estate division by asset (section 4).

---

# ストーリー05の気づき: 富裕層 — 土地の売却、国外へのお金、相続(日本語)

**ステータス:** 最初の実行、2026-12-26。エビデンス: [`evidence/story-05-wealthy/`](evidence/story-05-wealthy/README.md)。筋書きは同日にユーザーと合意した([`story-direction.md`](story-direction.md)、第3段階、富裕層、案(B))。この段階は、論文の作業仮説の弱い側を検証する。仮説は、チェーンは日常の買い物に向くが、大きな金額、不動産、相続には大きな難点がある(資産が見えてしまうこと、資産が動かせなくなること、鍵をなくすこと、相続が複雑になること)というものである。各項目には**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(検証していないもの)の印を付ける。*[ストーリー05b](story-05b-findings.md)で更新(2026-12-26): 鍵の盗難、意見が分かれる相続人、資産ごとの分割([ADR 0041](../decisions/0041-estate-division-by-asset.md))。その2節に、すべての場合を含む仮説の検証がある。*

## A. 今の社会では

| 場面 | 今 | 間に入る者 |
|---|---|---|
| 土地を売る | 契約、決済、登記を同じ日に行う。代金は銀行振込。登記は司法書士が申請する | 不動産会社、司法書士、銀行、法務局 |
| 国外へのお金 | 銀行の海外送金(100万円超は国に報告)。国外の口座の情報は国同士で交換される(CRS、2018年から)。1億円以上の有価証券を持って出国すると課税(要確認) | 銀行、税務署 |
| 相続 | 死亡で口座が凍結される。生まれてから亡くなるまでの戸籍を集めて相続人を確定し、遺産分割協議を経て、銀行、証券会社、法務局ごとに名義を変える(相続登記は2024年から義務)。相続税は10か月以内に申告 | 銀行、証券会社、司法書士、税理士、弁護士、法務局、税務署 |
| 遺産の把握 | 家族自身の調査と申告が頼り。申告漏れが税務調査でよく見つかる | 税理士、税務署 |

## 1. 実行で観察したこと

R1. [観察] **土地の売却は、権利とお金を1回で動かした。** 買い手が8,000万円を土地の登記簿のコントラクトに預け、藤原さんの代理人(司法書士)が買い手を承認し、藤原さんが締めた。土地とお金は1回の取引で入れ替わった。銀行も、支払いと登記を同じ日に合わせる段取りも要らなかった(`actions.jsonl`、2027-03-10)。
R2. [観察] **お金は、見えないまま国外に抜けられない。** 藤原さんが自分の未登録のアドレスに送ろうとした500万円は、デジタル円のルールで拒否された(30日で10万円の上限を超えるため)。上限内の10万円は通った。免許を受けた両替業者を通した3,000万円は、目的と出所の申告付きで通り、両替業者がそれを報告する(ADR 0035、`exchanger_declaration.json`)。両替業者への送金は公開され、未登録のアドレスにある総額(10万円)は誰でも計算できる指標である(`unregistered_total.md`)。
R3. [観察] **相続は、すべてを一度に動かした。** 市が2027-10-01に藤原さんの登録を終えると、資産は待機した。市が10-05に相続人と持分を提案し、裁判所が10-12に3人中2人の裁判官の判決で承認し、30日の公開の待機期間の後、11-12に誰でも実行できた。1回の取引で、お金(1人1億7,795万円)、自宅(持分2分の1の共有の2つのトークン)、株式(1人300株)が2人の子に分けられた(`heirs_after.md`)。
R4. [観察] **遺産はチェーンから分かった。** 税務署は、死亡したブロックでのデジタル円(3億5,590万円)、土地のトークン、600株を読み、過去3年の流出のうち確認が要るものを挙げた。未登録のアドレスへの10万円と、両替業者への3,000万円(両替業者の報告付き)である。自らの評価(土地は路線価、株式は評価のルール)と合わせて相続税1億8,180万円を計算し、相続人は2027-12-10に納めた。死亡から10週間である(`inheritance_tax.md`)。今は、申告期限が死亡から10か月後である。
R5. [観察] **富裕層の資産は、アドレスで見える。** 藤原さんのアドレスを知る人は誰でも、3億5,590万円、土地のトークン(ソルト付きのハッシュで地番はない)、名前の分かる会社の600株と、その履歴(土地の売却、配当、国外へ送ったお金)を見られた(`public_view_fujiwara.md`)。
R6. [観察] **実行で、土地の登記簿の不具合が見つかった。** 土地を相続人に分けると、2人目の相続人が2分の1ではなく4分の1を受け取った。Solidityでは、メモリ上の構造体を代入すると複製ではなく同じものを指すので、各相続人の持分が前の人の計算に重なっていた。既存のテストは1人目しか確かめていなかった。`RealEstateToken`を修正し、テストを2人目まで広げた(修正前は失敗し、修正後は84件すべて成功)。
R7. [観察] **費用。** 55件の取引。土地の決済を開くのに約229,000ガス、締めるのに162,000ガス、相続を1回で実行するのに約780,000ガスを使った。

## 2. 仮説の検証

ユーザーの仮説は、大きな金額、不動産、相続について4つの難点を挙げていた。この実行は、そのうち1つを裏付け、残る3つは裏付けなかった。

| 仮説の難点 | 実行で示されたこと | 判定 |
|---|---|---|
| 資産が見えてしまう | アドレスを知る人には、資産の全体が見える(R5) | **裏付けられた。** 富裕層にとっての本当の費用はこれである |
| 資産が動かせなくなる | 死亡から重い手続きまでの6週間、設計どおり凍結された(R3) | **今より悪くない。** 今は死亡で口座が凍結され、解除に何か月もかかる |
| 鍵をなくす | 別には実行していない。死亡と同じ重い手続きを通る | 中立: 意図して手間をかけるが、漏れはない |
| 相続が複雑になる | 1回の提案、1回の判決、1回の実行で、お金、土地、株式が動き、税はチェーンから計算した(R3、R4) | **今より単純で速い。** ただし相続人が法定相続分で受け継ぐ場合(4節を参照) |
| (大きな金額) | 土地の売却は今より安全で、費用は価格に関係なく一定だった(R1) | 難点は見られない |

したがって、この実行は「チェーンは日常の買い物だけ」を裏付けない。裏付けるのは、より狭い主張である: **富裕層にとってのチェーンの主な費用は、手続きではなく、見えてしまうことである。** 結論を出す前に、論文は残りの場合(資産ごとの遺産分割、鍵の紛失、争い)でこれを確かめるべきである。

## 3. パラダイムシフト [考察]

影響の大きい順に並べる。

R8. **相続が、何か月もの手続きから数週間の手続きになる。** 戸籍を集め、銀行や証券会社ごとに解約し、土地と株式の名義を変える作業が、1回の提案、1回の判決、1回の実行に置き換わる。チェーン上の遺産は、死亡したブロックで漏れなく分かる。専門家に残るのは判断の仕事、つまり評価、争い、遺言である。
R9. **国内の資産は隠せない。** 今、申告されない資産は、見つかるとしても税務調査でである。ここでは、チェーン上の資産は死亡時にすべて一覧になり、アドレスから出たお金は跡を残す。公開の送金と、両替業者を通したなら報告である。相続税は、隠す人と隠さない人の間で公平になる。
R10. **資本の国外流出は、止めるのではなく見える。** 上限が、住民が大きな額を未登録のアドレスに黙って送ることを止める。それより大きな額は、申告付きで免許を受けた両替業者を通る。国外にある総額は公開の指標である。総額が増えたときの対応は法律の改正で、公開の場で決まる(ADR 0035)。
R11. **不動産の決済のリスクが消える。** 預け金、権利、お金を、土地の登記簿のコントラクト自身が1回の取引で扱う。決済での銀行の役割は終わり、司法書士の役割は所有者の代理人として続く。
R12. **見えることが、資産の持ち方を変えるかもしれない。** 個人の資産が見えるなら、富裕層は、どのみち保有が公開される法人(ADR 0012)や、登録されたアドレスの信託やファンドを通して持つことを増やすかもしれない。身の安全とプライバシーのためのサービスの需要が伸びるかもしれない。

## 4. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- 資産はアドレス単位で見える(ADR 0039)。アドレスと個人の結びつきの悪用は法律で罰する。*今は:* 資産は秘密だが、登記簿、暮らしぶり、情報漏洩から漏れる。
- 死亡の後も、鍵を持つ人はデジタル円を動かせる。相続法はチェーンの外で適用する(認定ステーブルコインの仕様、ADR 0031)。この実行では誰も鍵を持っていなかった。

**(2) 既知のやり方がある設計の課題**
- **資産ごとの遺産分割:** 重い手続きは、すべての資産に同じ割合を当てる。家を一方の子に、株式をもう一方の子に、という遺産分割協議には、提案の中で資産ごとに割り当てる仕組みが要る。
- **評価:** 土地と非上場株式の評価はチェーンの外に残る。公的な路線価のデータをハッシュで結べば、相続人も計算を再現できる。
- **両替業者の申告:** 各申告のハッシュをチェーンに記録すれば、報告そのものを公開せずに、報告があることを税務署や相続人が示せる。
- **実装の確認:** R6は、仮実装のコントラクトには、複数の相手がいる操作で最初の1人だけでなく全員を確かめるテストが要ることを示している。

**(3) 本当に開かれたリスク**
- **資産が見える富裕層の身の安全:** 裕福だと分かることは、狙った犯罪や詐欺を招く。結びつきの悪用を罰しても、起きた被害は戻らない。*今は:* 富裕層も名簿や漏洩を通じて狙われるが、精度はより低い。
- **多くの人にお金を分けること:** 上限は送り手ごとなので、多くの登録された送り手(親族、従業員)がそれぞれ上限内で送ることができる。流れは公開されてたどれるが、示し合わせの立証には捜査が要る。*今は:* 現金の運び屋や多くの銀行口座で同じことができる。
- **チェーンの外や国外の資産:** 美術品、すでに国外にあるお金で買った外国の不動産、他国の資産は、チェーンが一覧にできる範囲の外にある。*今は:* 同じで、CRSが部分的な見え方を与える。

## 5. 今回の範囲外

- 鍵の紛失、相続人の争い、遺言、国外の相続人。
- 上場株式(清算機関)、抵当権。
- 資産ごとの遺産分割(4節)。
