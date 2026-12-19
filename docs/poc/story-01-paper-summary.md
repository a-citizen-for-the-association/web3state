# Story 01: paper summary (draft)

**Status:** first draft, 2026-12-20. This is the second half of story form (c): the same year as the narrative ([`story-01-narrative.md`](story-01-narrative.md)), written for the paper. It uses the symbols of the evidence (A, X, B, Y) and cites the evidence files and the finding numbers of [`story-01-findings.md`](story-01-findings.md) (P1–P50 for paradigm shifts, 1–59 for procedural items). **[O]** marks results observed in the run; **[C]** marks considerations inferred from it and not tested.

## 1. Question

Can one ordinary employee's year (salary, rent, shopping, social-insurance premiums and tax) run on a public chain with the digital yen, and can the state compute the tax from public chain data alone? What changes compared with today's Japan, which new mechanisms become possible, and which new challenges arise?

## 2. Setup

**Premises** (decided before the run; not results):
- Money is the **digital yen**, a Bank of Japan retail CBDC in two tiers. No holding cap, no yen cash, no admin or role on the token ([ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md), [0036](../decisions/0036-no-yen-cash.md), [0037](../decisions/0037-programmable-money-limits.md)).
- Addresses and transactions are public; misuse of an address–person link is punished by law ([ADR 0039](../decisions/0039-public-transactions-premise.md)).
- **No withholding.** The employer pays gross pay. The employer's former half of the premiums is part of pay, and A pays the whole premium from A's own address (pension spec, Issue 3(a)).
- **Presumption (a):** receipts from registered corporations are presumed income. The state computes and notifies; the resident checks and objects (P15–P17).
- **Rule (a) of P34:** all pay is employment income, and all premiums are deducted.

**Actors:** employee A (single, in their 30s); employer X; individual landlord B; supermarket Y; the tax office and the city (an off-chain script).

**The year (2027):** 12 salaries of 342,315 yen; 24 premium payments (pension 54,900 and health 29,730 a month); 12 rents of 80,000 to B; 48 purchases of 25,000 at Y; one refund of 5,000 through Y's refund contract (A's request citing the purchase, Y's acceptance); two tax payments on 2028-01-15.

**Tools:** provisional Solidity contracts (Foundry, 72 tests), a local anvil chain, and Python drivers. Tax rules are data: the 2025 income-tax and resident-tax rules and 2025 premium rates, applied to 2027 for illustration (`tax_rules.json`). The run is deterministic: re-running gives the same addresses, hashes and figures.

**Method of computation:** the tax office reads only the registry's `Registered` events and the token's `Transfer` events. It never reads the actors' own log (`actions.jsonl`). The same year in today's Japan is computed with the same rules for comparison.

## 3. Results [O]

| Measure | Today | web3state (run) | Source |
|---|---|---|---|
| Employer's annual cost | 4,107,780 | 4,107,780 | `comparison.md` |
| Premiums paid by A | 507,780 (employee half) | 1,015,560 (whole) | `comparison.md` |
| Income tax + resident tax | 206,400 | 190,500 | `comparison.md` |
| of which: effect of the mechanism | | 0 | `comparison.md` |
| of which: effect of rule (a) | | −15,900 | `comparison.md`, P34 |
| A's take-home after premiums and taxes | 2,885,820 | 2,901,720 | `comparison.md` |
| Resident tax paid | June 2028 – May 2029 | 2028-01-15 | `comparison.md`, item 6 |
| Statements A had to make | (year-end adjustment through X) | 0 | `assessment.md`, P49 |
| Banks in the year's payments | in each payment | 0 of 98 transfers and the refund | `actions.jsonl`, P1 |
| Employer's state paperwork | withholding, year-end adjustment, reports | none: 12 transfers | items 10, 19, P15 |

Further observations:
- **Tax from public data.** The assessment used public logs only. The presumed tax was already final (income tax 48,300, resident tax 142,200), and both payments were matched on chain by sender and treasury address, with no payment slip (`assessment.md`, `payment_check.json`; items 2–3, 25).
- **A running figure.** At any month end the tax on the income so far can be computed; at the end of June 2027 it was income tax 0 and resident tax 44,300 (item 7).
- **Refunds recognised by their contract.** The tax office labelled the 5,000 as a refund because it came from a contract deployed by the public refund factory, so no statement was needed. In earlier runs, a plain refund transfer required A's statement (P49; items 16, 34).
- **Premiums are the record.** Each premium transfer is the contribution record and was deducted automatically (1,015,560) (P33).
- **The rule, not the data, limits what is taxed.** B's 960,000 of rent is on the chain, but rule (a) does not count receipts from residents, so B was assessed at 0 (item 30).
- **Visibility of the burden.** A paid 190,500 in tax at once and 1,015,560 in premiums from A's own wallet: about 29% of gross pay, none of it silently deducted (P16, P35).
- **Cost on the chain.** The year's 98 transfers and the refund used 5,082,206 gas; one salary transfer used 48,580. On today's low-cost chains this is about a yen or less per transfer (P1, P2; figures to be sourced for the chain chosen).

## 4. Paradigm shifts [C]

Ordered by impact, society-level first. Each is inferred from the run and compared with today's baseline.

1. **Banks leave each payment and stay at the gate** (P1–P4, P41–P43). Payments go wallet to wallet. Banks keep the exchange between the tiers, foreign currency, interest-bearing deposits and lending. Salary deposits no longer gather in banks by default, so banks must win deposits with interest.
2. **Credit moves** (P40, P44, P46). Bank credit creation leaves ordinary payments. Credit is raised by explaining investments, or supplied by the Bank of Japan, whose choice of collateral and assets then allocates credit. Loans become priced at the real cost of funding. Today's near-free deposits hide a subsidy from depositors to borrowers; without that subsidy, loans that work at the real cost continue.
3. **The state deals with each person directly** (P15, P37). The employer stops being the state's administrative arm for tax and social insurance. Today this channel is why most employees never file a return.
4. **Information merges into one public layer** (P5, P17, P28–P30). Today the bank, card company, employer, city and credit bureau each hold one slice. On the chain, money flows form one layer that anyone can analyse. The state's computation becomes auditable by citizens, and the state loses its monopoly on its own tax data.
5. **Intermediaries are replaced, not removed** (P9, P18–P27, P47). Payment networks, payroll vendors, collection agents, credit bureaus and guarantee companies lose their core. Wallet providers, exchangers, key-recovery services, indexers and tax apps take new roles. The "main bank" becomes the "main wallet".
6. **The public back office and the one-year delay disappear** (P22–P24; items 6–9). Slips, collection agents, designated banks and report matching go. Charges and benefits keyed to last year's income can follow current income; wage statistics become full monthly counts.
7. **Tax and premiums become visible** (P16, P35). Whether this raises scrutiny of spending or resistance to tax is a hypothesis to test against the fiscal-illusion literature. Visibility depends on payment design: auto-pay is allowed, but each payment shows what it funds (decision (c)).
8. **A payment's type is shown by the contract that pays it** (P49). Refunds, payroll, expenses, leases and insurance can each come from a typed contract. Presumption errors shrink, and residents' statements become rare exceptions.
9. **Purchase data opens to makers and consumers** (P50, raised by the user). With item-level recording at checkout, makers find loyal addresses without collecting names, and consumers can prove their loyalty. Today purchase data is the retailer's monopoly. To be run in story step 2.
10. **Seigniorage grows; deposit insurance shrinks** (P48). The digital yen's margin goes to the treasury, including on digital yen held abroad; it could fund the second tier.

## 5. New challenges, in three kinds

Following the project's method, each challenge is sorted by kind and compared with today.

**(1) Premises chosen by this project.** Stated once; they are choices, not defects.
- Public addresses and transactions: every counterparty can see an address's history (P17, [ADR 0039](../decisions/0039-public-transactions-premise.md)). *Today:* a few institutions each see one slice deeply.
- No withholding: tax is paid as one bill after the year, and saving for it is the resident's job (items 14–15, 53). *Today:* withholding works as forced saving and hides the burden.
- No holding cap, no negative rates: the interest-rate floor is exactly zero (P45, [ADR 0037](../decisions/0037-programmable-money-limits.md)). *Today:* cash already sets a floor slightly below zero.
- The chain: a shared security layer with a national rule layer ([ADR 0034](../decisions/0034-layered-chain-premise.md), P7).

**(2) Design tasks with known patterns** ("next things to build"):
- Typed payment contracts for payroll, expenses, leases and insurance, and a dependant credential, so that deductions and non-income receipts need no paperwork (P49; items 11, 30, 35–37).
- Tax auto-pay or set-aside with a statement of what is funded (P16(c); items 44–45).
- Key recovery as an everyday service (P27; ADR 0032).
- A dispute procedure on the refund contract (P32, P49).
- Recalibrating total-income thresholds for rule (a), and defining the premium base (P34, P36).
- A mechanism to collect unpaid tax from a wallet (item 29).
- Opt-in item recording at checkout (P50).

**(3) Genuinely open risks** (stated with what is known):
- **Digital bank run** (P10, P43): deposits can move into digital yen instantly; how fast the Bank of Japan can lend as the last resort is open. *Today:* runs happen too, and app-based transfers already made them fast (Silicon Valley Bank, 2023); the digital yen adds a risk-free place to run to inside every wallet.
- **The Bank of Japan as allocator of credit** (P44): its asset choices become credit allocation, with questions of independence and monetary financing. *Today:* the Bank of Japan already holds about half of government bonds after quantitative easing.
- **Magnitude** of the change in deposit and loan rates (P46): central bank studies give a wide range; a hypothesis, not a result.
- **Limits of deterrence** for misuse of address links: detection, irreversibility, firms abroad (ADR 0039). **Price discrimination by address history** without knowing the person is not yet covered (P50).
- **Fraud without reversal** (P32). *Today:* card payments can be charged back, but bank transfers are also final; fraud victims rely on freezing the recipient's account.
- **Concentration in wallet providers** (P26): the risk moves from main banks to main wallets.
- **Dependence on the registry** (item 58), and **fairness** between fully visible on-chain income and remaining off-chain income (abroad, individuals, barter; item 57). *Today:* employees are already the most visible taxpayers, through withholding.

## 6. Limitations

- One employee, one employer, a simple year. Changing jobs, side jobs, bonuses, dependants, moving city, corporate and consumption tax, and unpaid tax were not run (findings, section 11).
- Illustrative rules: 2025 rules applied to 2027; employment and long-term-care insurance not modelled.
- A local anvil chain, not a production L2; gas is measured, but cost in yen depends on the chain chosen.
- Money entering the chain (A's opening balance, X's receipts) was simplified as mints; in the two-tier model it passes a bank or exchanger (P1 note).
- Cost figures for today's intermediaries (part A of the findings) are orders of magnitude from general knowledge, to be sourced ("Sources to verify").
- [C] items are inferences. The banking items (P40–P48) in particular are hypotheses for the paper, to be checked against the money-creation and CBDC literature. Scene 6 of the narrative illustrates them; it was not run.

## 7. Next

Story step 2 (shopping): an item-recording checkout contract with consumer opt-in, a maker finding loyal addresses and sending a benefit (P50), more typed payment contracts, and price discrimination by address. Then step 3 (public servants, politicians, the poor, the wealthy).

## Map to the narrative

| Narrative scene | Sections and findings here |
|---|---|
| 1. The first salary | 3; 4.1, 4.3; P1, P15 |
| 2. Rent and shopping | 4.4, 4.5, 4.9; P12–P13, P21, P49–P50 |
| 3. Premiums from Sato's own wallet | 3; 4.7; P33–P35 |
| 4. The tax office's notice | 3; 4.6, 4.8; items 2–7, P49 |
| 5. The year in numbers | 3 (comparison); P34 |
| 6. Banks, loans and the Bank of Japan (illustration) | 4.1, 4.2, 4.10; 5(3); P40–P48 |
| 7. What is left | 5(2), 7 |

---

# ストーリー01: 論文向けの要約(下書き)(日本語)

**ステータス:** 最初の下書き、2026-12-20。ストーリーの形式(c)の後半にあたる。物語([`story-01-narrative.md`](story-01-narrative.md))と同じ1年を、論文向けに書いたもの。エビデンスの記号(A、X、B、Y)を使い、エビデンスのファイルと[`story-01-findings.md`](story-01-findings.md)の番号(パラダイムシフトはP1〜P50、手続きの項目は1〜59)を示す。**[観察]**は実行で観察した結果、**[考察]**は実行から推論したもので、検証はしていない。

## 1. 問い

普通の会社員の1年(給与、家賃、買い物、社会保険料、税)を、デジタル円を使って公開チェーンの上で回せるか。国は、公開されたチェーンのデータだけから税額を計算できるか。今の日本と比べて何が変わり、どのような仕組みが新しく作れ、どのような課題が新たに発生するか。

## 2. 設定

**前提**(実行の前に決めたもので、結果ではない):
- お金は**デジタル円**。日本銀行が発行し、二層構造で流通させるリテールCBDCである。保有上限なし、円の現金なし、トークンに管理者や役割なし([ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)、[0036](../decisions/0036-no-yen-cash.md)、[0037](../decisions/0037-programmable-money-limits.md))。
- アドレスと取引は公開される。アドレスと個人の紐付きを悪用すれば法律で罰する([ADR 0039](../decisions/0039-public-transactions-premise.md))。
- **源泉徴収なし。** 勤務先は額面で払う。これまで会社が負担していた保険料の半分は給与の一部になり、Aが保険料の全額を自分のアドレスから払う(年金の仕様、論点3(a))。
- **推定(a):** 登録法人からの入金は所得と推定する。国が計算して通知し、本人が確認して異議を述べる(P15〜P17)。
- **P34のルール(a):** 給与はすべて給与所得とし、保険料はすべて控除する。

**登場者:** 会社員A(30代の単身)、勤務先X、個人の大家B、スーパーY、税務署と市(チェーンの外のスクリプト)。

**1年(2027年):** 342,315円の給与が12回。保険料の支払いが24回(毎月、厚生年金54,900円と健康保険29,730円)。Bへの家賃8万円が12回。Yでの2.5万円の買い物が48回。Yの返品用のコントラクトを通じた5,000円の返金が1回(購入を示したAの依頼と、Yの受理)。2028-01-15に税の支払いが2回。

**道具:** 仮実装のSolidityコントラクト(Foundry、テスト72件)、ローカルの anvil チェーン、Pythonの実行スクリプト。税のルールはデータである: 2025年の所得税・住民税のルールと2025年の保険料率を、例示のため2027年に当てはめた(`tax_rules.json`)。実行結果は決定的で、再実行しても同じアドレス、ハッシュ、数字になる。

**計算の方法:** 税務署は、登録簿の `Registered` イベントとトークンの `Transfer` イベントだけを読む。登場者自身の記録(`actions.jsonl`)は読まない。比較のため、同じ1年を今の日本の仕組みで、同じルールを使って計算した。

## 3. 結果 [観察]

| 項目 | 今の日本 | web3state(実行) | 出典 |
|---|---|---|---|
| 勤務先の年間の負担 | 4,107,780 | 4,107,780 | `comparison.md` |
| Aが払う保険料 | 507,780(本人負担分) | 1,015,560(全額) | `comparison.md` |
| 所得税と住民税 | 206,400 | 190,500 | `comparison.md` |
| うち、仕組みによる差 | | 0 | `comparison.md` |
| うち、ルール(a)による差 | | −15,900 | `comparison.md`、P34 |
| 保険料と税を払った後のAの手取り | 2,885,820 | 2,901,720 | `comparison.md` |
| 住民税を払う時期 | 2028年6月〜2029年5月 | 2028-01-15 | `comparison.md`、項目6 |
| Aがした申出 | (Xを通じた年末調整) | 0 | `assessment.md`、P49 |
| 1年の支払いに関わった銀行 | 支払いのたびに関わる | 98回の送金と返金のいずれにも関わらず | `actions.jsonl`、P1 |
| 勤務先が国のためにした事務 | 源泉徴収、年末調整、各種の届出 | なし: 送金12回 | 項目10、19、P15 |

そのほかの観察:
- **公開データからの税額。** 税額の計算には公開されたログだけを使った。推定の税額がそのまま確定し(所得税48,300円、住民税142,200円)、2回の支払いは送り主と国庫のアドレスでチェーン上で照合された。納付書は要らなかった(`assessment.md`、`payment_check.json`、項目2〜3、25)。
- **途中の税額。** どの月末でも、その時点までの所得に対する税額を計算できる。2027年6月末の時点では、所得税0円、住民税44,300円だった(項目7)。
- **返金を、払ったコントラクトで見分ける。** 5,000円は、公開された返品用のコントラクトの工場が作ったコントラクトから来たので、税務署はこれを返金と判断し、申出は要らなかった。以前の実行では、ただの送金による返金に、Aの申出が必要だった(P49、項目16、34)。
- **保険料の支払いがそのまま記録になる。** 保険料の送金の1回1回が納付の記録であり、自動で控除された(1,015,560円)(P33)。
- **課税の範囲を決めるのはデータではなくルール。** Bの家賃収入96万円はチェーン上にあるが、ルール(a)は住民からの入金を数えないので、Bの税額は0円になった(項目30)。
- **負担が見える。** Aは税190,500円を一度に、保険料1,015,560円を自分のウォレットから払った。額面の約29%であり、黙って差し引かれたものはない(P16、P35)。
- **チェーン上の費用。** 1年の98回の送金と返金で5,082,206ガス、給与の送金1回で48,580ガスを使った。今の手数料の安いチェーンなら、1回あたり1円かそれ以下になる(P1、P2。採用するチェーンについて出典を確認する)。

## 4. パラダイムシフト [考察]

影響の大きい順に、社会全体に関わるものから並べる。いずれも実行から推論したもので、今の仕組みと比べている。

1. **銀行は個々の支払いから外れ、入口に残る**(P1〜P4、P41〜P43)。支払いはウォレットからウォレットへ直接届く。銀行には、二層の間の交換、外貨、利息の付く預金、融資が残る。給与の預金が黙っていても銀行に集まる仕組みはなくなるので、銀行は利息で預金を獲得する必要がある。
2. **信用の流れが変わる**(P40、P44、P46)。銀行の信用創造は、ふだんの支払いの領域から外れる。信用は、投資の内容を説明して集めるか、日本銀行が供給する。その場合、日本銀行が担保や資産をどう選ぶかが、信用の配分になる。融資は、資金の本当の調達コストで値付けされる。今のほぼ無利息の預金は、預金者から借り手への補助を見えなくしている。その補助がなくなっても、本当のコストで成り立つ融資は続く。
3. **国が一人ひとりと直接向き合う**(P15、P37)。勤務先は、税と社会保険について国の事務の代行役ではなくなる。今、多くの会社員が確定申告をしないで済むのは、この経路があるからである。
4. **情報が1つの公開の層にまとまる**(P5、P17、P28〜P30)。今は、銀行、カード会社、勤務先、市、信用情報機関がそれぞれ一部分だけを持つ。チェーンの上では、お金の流れが誰でも分析できる1つの層になる。国の計算を市民が検証できるようになり、国は自分の税のデータの独占を失う。
5. **仲介者はなくなるのではなく、入れ替わる**(P9、P18〜P27、P47)。決済網、給与計算の業者、収納代行、信用情報機関、家賃保証会社は中心の価値を失う。ウォレットの事業者、交換業者、鍵の復旧サービス、インデクサ、税のアプリが新しい役割を担う。「メインバンク」は「メインウォレット」になる。
6. **公的部門の裏方の事務と、1年の遅れがなくなる**(P22〜P24、項目6〜9)。納付書、収納代行、指定金融機関、届出の照合がなくなる。前年の所得で決まっていた負担や給付が、今の所得に合わせられる。賃金統計は毎月の全数になる。
7. **税と保険料が見える**(P16、P35)。これが歳出への関心を高めるのか、税への反発を強めるのかは、財政錯覚の研究と照らして検証する仮説である。見えるかどうかは支払いの設計で決まる。自動払いは認めるが、支払いのたびに何の財源になるかを示す(決定(c))。
8. **支払いの種類を、払うコントラクトで示す**(P49)。返金、給与、経費、家賃、保険は、それぞれの種類のコントラクトから払える。推定の誤りが減り、本人の申出はまれな例外になる。
9. **購買データが、メーカーと消費者に開かれる**(P50、ユーザーの指摘)。レジで品目を記録すれば、メーカーは名前を集めずにロイヤルカスタマーのアドレスを見つけられ、消費者は自分がロイヤルカスタマーであることを証明できる。今は購買データを小売店が独占している。ストーリーの第2段階で実行する。
10. **通貨発行益が増え、預金保険が縮む**(P48)。デジタル円の利ざやは国庫に入り、海外で保有されるデジタル円の分も含む。二層目の費用に充てることもできる。

## 5. 新たに発生する課題: 3つの種類

このプロジェクトの方法に従い、課題を種類ごとに分け、今の仕組みと比べる。

**(1) このプロジェクトが選んだ前提。** 一度だけ述べる。選択であり、欠陥ではない。
- アドレスと取引の公開: 取引の相手は誰でも、そのアドレスの履歴を見られる(P17、[ADR 0039](../decisions/0039-public-transactions-premise.md))。*今は:* 少数の機関が、それぞれ一部分を深く見ている。
- 源泉徴収なし: 税は年が明けてから一度に払い、そのための貯えは本人の仕事になる(項目14〜15、53)。*今は:* 源泉徴収が強制的な貯蓄として働き、負担を見えなくしている。
- 保有上限なし、マイナス金利なし: 金利の下限はちょうどゼロになる(P45、[ADR 0037](../decisions/0037-programmable-money-limits.md))。*今は:* 現金がすでに、ゼロより少し下に下限を作っている。
- チェーン: 共有の安全性の層の上に、国のルールの層を置く([ADR 0034](../decisions/0034-layered-chain-premise.md)、P7)。

**(2) 既知のやり方がある設計の課題**(「次に作るもの」):
- 給与、経費、家賃、保険の種類ごとの支払いのコントラクトと、扶養の証明書。控除や所得でない入金に、書類が要らなくなる(P49、項目11、30、35〜37)。
- 何の財源かを示したうえでの、税の自動払いや積み立て(P16(c)、項目44〜45)。
- 日常のサービスとしての鍵の復旧(P27、ADR 0032)。
- 返品用のコントラクトに付ける、争いの手続き(P32、P49)。
- ルール(a)に合わせた、総所得金額による基準の見直しと、保険料の算定の基礎の定義(P34、P36)。
- 滞納された税をウォレットから徴収する仕組み(項目29)。
- レジでの品目の記録を、本人が選べるようにすること(P50)。

**(3) 本当に開かれたリスク**(分かっていることとともに述べる):
- **デジタルの取り付け騒ぎ**(P10、P43): 預金は一瞬でデジタル円に移れる。日本銀行が最後の貸し手としてどれだけ速く貸せるかは未定。*今は:* 取り付けは今もあり、アプリでの送金がすでにそれを速くしている(シリコンバレー銀行、2023年)。デジタル円は、どのウォレットの中にも、リスクのない逃げ先を加える。
- **信用を配分する日本銀行**(P44): 資産の選び方が信用の配分になり、独立性と財政ファイナンスの問題が生じる。*今は:* 量的緩和の後、日本銀行はすでに国債の約半分を持っている。
- 預金金利と貸出金利の変化の**大きさ**(P46): 中央銀行の研究の幅は広い。結果ではなく仮説である。
- アドレスの紐付きの悪用に対する**抑止の限界**: 発見のしにくさ、取り返しのつかなさ、海外の企業(ADR 0039)。相手が誰かを知らないまま、**アドレスの履歴で価格を変える**ことは、まだ対象外(P50)。
- **取り消せない支払いでの詐欺**(P32)。*今は:* カードの支払いはチャージバックできるが、銀行振込も取り消せない。詐欺の被害者は、相手の口座の凍結に頼っている。
- **ウォレット事業者への集中**(P26): リスクはメインバンクからメインウォレットに移る。
- **登録簿への依存**(項目58)と、すべて見えるチェーン上の所得と、残るチェーン外の所得(海外、個人間、物々交換)の間の**公平**(項目57)。*今は:* 会社員は源泉徴収を通じて、すでに最も見える納税者である。

## 6. 限界

- 会社員1人、勤務先1社の単純な1年である。転職、副業、賞与、扶養、年の途中の引っ越し、法人税と消費税、滞納は実行していない(気づき、第11節)。
- 例示のルール: 2025年のルールを2027年に当てはめた。雇用保険と介護保険は扱っていない。
- 本番のL2ではなく、ローカルの anvil チェーンで実行した。ガスは計測したが、円での費用は採用するチェーンによる。
- チェーンにお金が入る部分(Aの最初の残高、Xの売上)は、発行として簡略化した。二層構造では銀行か交換業者を通る(P1の注記)。
- 今の仲介者の費用(気づきのA部)は一般知識による桁の目安で、出典を確認する(「確認すべき出典」)。
- [考察]は推論である。特に銀行の項目(P40〜P48)は論文のための仮説であり、信用創造とCBDCの文献と照らして確認する。物語の場面6はそれを描いたもので、実行はしていない。

## 7. 次へ

ストーリーの第2段階(買い物): 消費者が選べる、品目を記録するレジのコントラクト、メーカーがロイヤルカスタマーのアドレスを見つけて特典を送ること(P50)、種類ごとの支払いのコントラクトの追加、アドレスによる価格の差別。その後、第3段階(公務員、政治家、貧困層、富裕層)。

## 物語との対応

| 物語の場面 | この要約の節と気づき |
|---|---|
| 1. 最初の給与 | 3、4.1、4.3、P1、P15 |
| 2. 家賃と買い物 | 4.4、4.5、4.9、P12〜P13、P21、P49〜P50 |
| 3. 自分のウォレットからの保険料 | 3、4.7、P33〜P35 |
| 4. 税務署からの通知 | 3、4.6、4.8、項目2〜7、P49 |
| 5. 1年を数字で | 3(比較)、P34 |
| 6. 銀行、融資、日本銀行(例示) | 4.1、4.2、4.10、5(3)、P40〜P48 |
| 7. 残る問い | 5(2)、7 |
