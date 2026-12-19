# Story 01: Sato's year (narrative, draft)

**Status:** draft in progress (2026-12-19). Written for general readers, story form (c): a summary for the paper follows later. Scenes are written one at a time in dialogue with the user. Figures come from the PoC run ([evidence](evidence/story-01-salary-year/README.md)); the findings behind each scene are listed at its end ([`story-01-findings.md`](story-01-findings.md)). Names may still change.

## Cast

| Name | Role | In the evidence and findings |
|---|---|---|
| Sato | A company employee, single, in their 30s | A |
| Aoba Trading | Sato's employer | X |
| Tanaka | Sato's landlord, an individual | B |
| Himawari Supermarket | Where Sato shops | Y |
| The tax office and the city | They compute and collect income tax and resident tax | Tax office, city |

The story takes place in 2027 in a Japan rebuilt on a blockchain. Money is the **digital yen**: the Bank of Japan issues it, and banks pass it on (a two-tier CBDC). There is no yen cash.

## Scene 1. January: the first salary arrives

On the morning of January 25, Sato's phone buzzed. Aoba Trading had sent 342,315 yen.

In today's Japan, the same month would look different. The company would pay into Sato's bank account. Before that, it would take off Sato's half of the pension and health insurance premiums and an estimate of income tax, and in most years resident tax as well. About 250,000 yen would arrive, and the payslip would explain the rest. To make those deductions, the company keeps Sato's family details on file. A bank and the interbank network carry the money, and the company's payroll staff, or an outsourcer, does the state's paperwork every month.

Here nothing is taken off. The 342,315 yen is the 300,000 salary plus 42,315, the half of the premiums the company used to pay on Sato's behalf. That half is now simply part of the pay. The money goes from the company's address to Sato's address directly, without a bank account. The transfer cost the company about a yen in chain fees, in place of a bank transfer fee. Aoba Trading did nothing for the state: no withholding, no year-end adjustment, no family details to collect.

Banks have not vanished. The digital yen in the company's wallet entered the chain through a bank, the only gate between the Bank of Japan and the public. But the payment itself no longer needs one.

**Today**
- The bank carries the salary and holds it as a deposit, which it can lend out.
- The company deducts tax and premiums, keeps family details, and files reports for the state.

**In this state**
- The full salary arrives, without a bank, at a fee of about a yen.
- The company only pays. The state deals with Sato directly.

**New good mechanisms**
- Sato sees the full cost of their work, including the half of the premiums that used to be hidden.
- The company no longer needs to know about Sato's family.
- Payroll shrinks to computing gross pay and sending it.

**New challenges**
- Setting money aside for premiums and next spring's tax becomes Sato's own task; today the company withholds it. Wallets can offer automatic set-asides, as banks offer automatic savings today.
- Sato's key now protects the salary, as a card and PIN protect a bank account today. Everyday recovery services are needed (the design already has successor and suspension paths).
- Aoba Trading knows Sato's address and can see its history. Addresses and transactions are public by premise; using that history beyond the salary, for example in Sato's evaluation, is punished by law.

*Findings behind this scene: P1–P5, P15, P17, P18, P27, P35, P41–P42.*

## Scene 2. Every month: rent and shopping

Two days later, on January 27, Sato paid the rent: 80,000 yen to Tanaka, the landlord. It went from Sato's address to Tanaka's, and Tanaka saw it arrive the same minute.

In today's Japan, rent rarely travels so directly. Most new leases go through a rent-guarantee company, which Sato would pay to guarantee the rent, and often a management company collects the rent by bank transfer or automatic debit. At signing, Sato would have had to prove their income with papers. Here the rent goes straight to Tanaka for about a yen. By the end of the year, twelve payments made on the due date sit on the chain, where anyone can check them. When Sato next rents a flat, that record speaks for Sato.

Every week Sato shopped at Himawari Supermarket, 25,000 yen at a time. At the till Sato tapped a phone, and the shop received the full 25,000. Today about four in ten purchases in Japan are paid by card, QR code or e-money, and the shop pays the payment companies about 2 to 3.5 percent, built into its prices. On Sato's 1.2 million yen of shopping in a year, that is roughly 24,000 to 42,000 yen.

In July, Sato returned an item. From the phone, Sato sent a refund request to Himawari's refund desk, a small contract the shop runs, pointing at the purchase. The shop accepted it, and 5,000 yen came back from the refund desk. Because the money came from that desk, anyone looking at the chain can tell it is a refund, not income. Next spring, the tax office would not need to ask.

**Today**
- Rent passes through a guarantee company, a management company and a bank; income is proved with papers.
- Shops pay card and QR fees, and the card company holds Sato's purchase history.

**In this state**
- Rent and shopping go straight from wallet to wallet, at about a yen each.
- The shop receives the full price.

**New good mechanisms**
- Sato's rent history is verifiable by anyone, so a guarantee can be judged from it, and the landlord's collection cost falls.
- The money shops pay to payment networks today can go into prices or margins.
- A refund desk shows that a payment is a refund, so no one has to explain it to the tax office.
- If the checkout also records which products Sato bought, the makers of those products can find Sato's address as a loyal customer and thank Sato directly, without knowing Sato's name. Sato, in turn, can prove that loyalty. (This is the subject of the next story, shopping.)

**New challenges**
- A card also gives short credit (pay next month), points and chargebacks. The digital yen is like paying in cash. These services, funded today by the shop's fees, can return as separate services if people want them.
- A payment cannot be reversed by a network, as with cash or a bank transfer today. Protection rests on the shop's refund desk, the law and the courts. The refund desk can also carry a dispute procedure, and escrow or insured payments can be built as services.
- Tanaka and Himawari know Sato's address. As in scene 1, this is the premise, and misuse is punished by law.

*Findings behind this scene: P2, P12–P14, P20, P21, P32, P49, P50, items 32–33.*

## Scene 3. Every month: premiums from Sato's own wallet

Two hours after the salary arrived, at noon, Sato's wallet paid two premiums: 54,900 yen for the Employees' Pension and 29,730 yen for health insurance. Sato had set this up once, when starting the job. Each month the wallet pays automatically and shows a statement: how much was paid, and what it funds.

In today's Japan, Sato would see only half of this. The company takes Sato's half, 42,315 yen, from each payslip and pays the other half itself, so the employee never sees it. The company also does the paperwork: monthly remittance, the annual remuneration report, the change reports, and the notices when someone joins or leaves.

Here Sato pays the whole premium, 84,630 yen a month and 1,015,560 yen over the year, about a quarter of the gross pay. It is not new money taken from Sato: the company's half now arrives inside the salary (scene 1), and leaves again here. What changes is what Sato can see. Sato now knows what their work really costs the company, 4,107,780 yen a year, and what the social insurance costs, in full.

Each payment is itself the record of contribution. It sits on the chain, so the record of Sato's pension cannot be lost, as some were in today's Japan. Next spring the tax office will find these 24 payments and deduct them automatically, with no certificate to file.

**Today**
- The company deducts half the premium, pays the other half unseen, and files the reports.
- The pension record is kept by the pension service, from the company's reports.

**In this state**
- Sato's wallet pays the full premium automatically, with a statement of what it funds.
- The payments are the contribution record, and the deduction is computed from them.

**New good mechanisms**
- The full cost of labour and of social insurance becomes visible to the person who earns it.
- Contribution records cannot be lost, and nothing has to be reported to make them.
- The company's social-insurance paperwork disappears.

**New challenges**
- Premiums no longer come off before pay arrives. Automatic payment with a statement (decided for this state) keeps them paid; today withholding plays that role. A missed premium can leave a gap in health cover, so wallets need reminders when the balance is short.
- Seeing the full amount every month may make people more critical of the premium level. That is part of the political shift of making tax and premiums visible.
- The premium base needs a rule: if premiums were computed on the new, larger pay, they would rise in a loop. This run kept the base at the old salary.

*Findings behind this scene: P16, P33, P35–P38.*

## Scene 4. The next January: the tax office's notice

In early January 2028, a notice from the tax office arrived in Sato's wallet. It did not ask Sato for anything. It said what the tax office had found and what Sato owed.

The tax office had read only the public chain. Twelve payments had reached Sato's address from a registered corporation, Aoba Trading: 4,107,780 yen, presumed to be pay. Twenty-four payments had gone from Sato's address to the pension and health-insurance treasuries: 1,015,560 yen, deducted. The 5,000 yen from Himawari's refund desk was recognised as a refund and left out. From these figures, under the published rules, the notice set income tax at 48,300 yen and resident tax at 142,200 yen. Anyone with the same public data could have done the same sum, and Sato's tax app did, to check it. The figures matched, so Sato had nothing to object to. Had they not matched, Sato could have objected, pointing at the transactions on the chain.

In today's Japan, the same year ends differently. Each month the company withholds an estimate of income tax. In December it runs the year-end adjustment from the forms Sato fills in about insurance and family, and corrects the estimate. Resident tax comes a year late: the city computes it from the company's report and takes it from Sato's pay from June to the following May. Sato would have done nothing and seen little.

On January 15, Sato's wallet paid 190,500 yen to the two tax treasuries, with a statement of what it was for and what it funds. That afternoon the tax office's own check found both payments on the chain. The resident tax on 2027 income was settled more than a year earlier than it would be today, when its last instalment falls in May 2029.

**Today**
- The company withholds, adjusts at year end, and reports to the city; resident tax follows a year later.
- The tax office and the city rely on the company's reports; Sato rarely sees the computation.

**In this state**
- The state computes from public data and notifies Sato; Sato checks and may object.
- Sato pays once, automatically, with a statement of what the tax funds.

**New good mechanisms**
- Anyone can recompute the tax from public data, so the state's computation can be audited by citizens.
- Income, premiums and refunds are read from the chain: no year-end forms, no certificates, no matching of reports.
- Resident tax follows the year's income at once, so charges set from income (daycare fees, for example) need not lag a year.

**New challenges**
- The tax arrives as one payment of 190,500 yen. Setting money aside during the year (scene 1) becomes important; today withholding spreads it out.
- Seeing the whole tax at once may raise both scrutiny of public spending and resistance to tax. That is the political side of a visible tax.
- Income that the rule does not presume needs other handling. Tanaka's 960,000 yen of rent is visible on the chain, but the rule presumes only receipts from corporations, so Tanaka files as today. The tax office can flag regular payments between residents for review.
- Deductions that leave no trace on the chain (life insurance, dependants) still need a statement or a tokenised record. Sato had none this year.

*Findings behind this scene: P16, P22, P23, P28, P30, P33, P49, items 24–31.*

## Scene 5. The year in numbers

After paying, Sato opened the year's summary in the tax app. Next to it, the app showed the same year lived in today's Japan: the same job, the same rent, the same shopping.

| | Today's Japan | This state |
|---|---|---|
| What the company spent on Sato's work | 4,107,780 | 4,107,780 |
| Gross pay | 3,600,000 | 4,107,780 |
| Premiums paid by Sato | 507,780 | 1,015,560 |
| Income tax | 53,700 | 48,300 |
| Resident tax | 152,700 | 142,200 |
| Left to Sato after premiums and tax | 2,885,820 | 2,901,720 |

The company spent exactly the same in both worlds. Sato kept 15,900 yen more here. Sato wanted to know why, and the app could show it, because every figure came from public data and published rules.

The mechanism itself made no difference. If the company's former half of the premiums were still kept out of income, as today, the tax would be the same to the yen. The 15,900 yen comes from a rule this state chose: everything the company pays is pay, and all premiums are deducted. Because the company's former half is now pay, the employment income deduction also applies to it. Today that half never appears on a payslip, so no deduction applies.

The costs around the money changed too. Today the company pays bank fees and payroll processing for Sato (up to roughly 20,000 yen a year), Himawari pays card fees on Sato's shopping (roughly 24,000 to 42,000 yen), and the city pays to collect and match the tax. Here the chain fees for Sato's whole year come to roughly a hundred yen.

**Today**
- The employer's half of the premiums is invisible, and the tax rules work around it.
- The money's journey costs tens of thousands of yen a year, spread over the company, the shop and the public.

**In this state**
- Every figure can be traced to public data and published rules.
- The effect of the mechanism (0 yen) and the effect of a chosen rule (−15,900 yen) can be told apart.

**New good mechanisms**
- A policy debate can start from exact, shared figures: what a rule change does to whom can be computed for everyone, not estimated from surveys.
- The cost of moving money falls from tens of thousands of yen to about a hundred yen a year for one person.

**New challenges**
- The rule this state chose lowers tax for every employee in the same way, so total revenue falls unless rates or deductions are adjusted. This is a choice to be made openly, not a side effect to hide.
- Sato's total income now looks about 400,000 yen higher for the same life. Thresholds set by income (basic deduction tiers, dependant limits, the resident-tax exemption line, daycare fees) have to be recalibrated for the new rule.

*Findings behind this scene: part A, P2, P12, P34, P35, P39.*

---

# ストーリー01: 佐藤さんの1年(物語、下書き)(日本語)

**ステータス:** 下書き中(2026-12-19)。一般の読者に向けて書く(ストーリーの形(c))。論文の要約は後で作る。場面はユーザーと対話しながら1つずつ書く。数字はPoCの実行による([エビデンス](evidence/story-01-salary-year/README.md))。各場面のもとになった気づきは、場面の最後に挙げる([`story-01-findings.md`](story-01-findings.md))。名前は後で変えるかもしれない。

## 登場人物

| 名前 | 役 | エビデンスと気づきでの記号 |
|---|---|---|
| 佐藤さん | 会社員。30代の単身 | A |
| 青葉商事 | 佐藤さんの勤務先 | X |
| 田中さん | 佐藤さんの大家。個人 | B |
| ひまわりスーパー | 佐藤さんが買い物をする店 | Y |
| 税務署と市 | 所得税と住民税を計算し、集める | 税務署、市 |

舞台は2027年、ブロックチェーンの上に作り直された日本である。お金は**デジタル円**で、日本銀行が発行し、銀行が人々に渡す(二層構造のCBDC)。円の現金はない。

## 場面1. 1月、最初の給与が届く

1月25日の朝、佐藤さんのスマートフォンが小さく震えた。勤めている青葉商事から、342,315円が届いたのだ。

今の日本なら、同じ月はこうなる。会社は佐藤さんの銀行口座に給与を振り込む。その前に、厚生年金と健康保険の保険料の本人負担分と、所得税の見込み額を引き、たいていの年は住民税も引く。届くのは約25万円で、残りは給与明細が説明する。こうした天引きのために、会社は佐藤さんの家族の情報も手元に置いている。お金を運ぶのは銀行と銀行間のネットワークで、会社の給与担当者か代行業者が、毎月、国の事務を代わりに行っている。

この国では、何も引かれない。342,315円は、給与30万円に、これまで会社が佐藤さんのために払っていた保険料の半分、42,315円を足したものだ。その半分は、今はただ給与の一部になっている。お金は会社のアドレスから佐藤さんのアドレスへ、銀行の口座を通らずに直接届く。会社がチェーンに払った手数料は1円ほどで、銀行の振込手数料の代わりになる。青葉商事は国のために何もしなかった。源泉徴収も、年末調整も、家族の情報を集めることもない。

銀行が消えたわけではない。会社のウォレットにあるデジタル円は、日本銀行と人々の間にある唯一の入口、銀行を通ってチェーンに入ってきた。ただ、支払いそのものには、もう銀行は要らない。

**今の世界では**
- 銀行が給与を運び、預金として預かり、それを貸し出せる。
- 会社が税と保険料を天引きし、家族の情報を持ち、国のために届け出る。

**この国では**
- 給与が満額、銀行を通らず、1円ほどの手数料で届く。
- 会社は払うだけで、国は佐藤さんと直接向き合う。

**新しく作れる良い仕組み**
- 佐藤さんには、隠れていた保険料の半分を含めた、自分の仕事の本当のコストが見える。
- 会社は、佐藤さんの家族について知る必要がなくなる。
- 給与の事務は、総支給額を計算して送るだけに縮む。

**新たに発生する課題**
- 保険料と来年の春の税の分を取り分けておくのは、佐藤さん自身の仕事になる。今は会社が天引きしている。今の銀行の自動積立のように、ウォレットが自動の取り分けを提供できる。
- 給与を守るのは佐藤さんの鍵になる。今、銀行口座をカードと暗証番号が守っているのと同じである。日常の復旧のサービスが必要になる(設計には承継と停止の経路がすでにある)。
- 青葉商事は佐藤さんのアドレスを知っており、その履歴を見られる。アドレスと取引の公開は前提であり、その履歴を給与の支払いを超えて使うこと(例えば佐藤さんの評価に使うこと)は、法律で罰せられる。

*この場面のもとになった気づき: P1〜P5、P15、P17、P18、P27、P35、P41〜P42。*

## 場面2. 毎月、家賃と買い物を払う

2日後の1月27日、佐藤さんは家賃を払った。大家の田中さんへ8万円。佐藤さんのアドレスから田中さんのアドレスへ送られ、田中さんは、届いたことをすぐに確かめられた。

今の日本では、家賃がこれほど直接に届くことは少ない。新しい賃貸契約の多くは家賃保証会社を通し、佐藤さんは自分を保証してもらうためにその会社にお金を払う。家賃は管理会社が、銀行振込や口座振替で集めることも多い。契約のときには、収入を書類で証明しなければならなかった。この国では、家賃は1円ほどの手数料で田中さんに直接届く。年の終わりには、期日どおりに払った12回の記録がチェーン上に並び、誰でも確かめられる。佐藤さんが次に部屋を借りるとき、その記録が佐藤さんの代わりに語ってくれる。

毎週、佐藤さんはひまわりスーパーで買い物をした。1回に2万5千円。レジでスマートフォンをかざすと、店には2万5千円がそのまま届く。今の日本では、買い物の約4割がカード、QRコード、電子マネーで払われ、店は決済の会社に2〜3.5%ほどを払っている。その分は値段に含まれている。佐藤さんの1年の買い物120万円なら、およそ2万4千円から4万2千円にあたる。

7月、佐藤さんは買った品物を返品した。スマートフォンから、ひまわりスーパーの返品窓口(店が運営する小さなコントラクト)に、購入の記録を示して返金を依頼する。店が受理すると、5,000円が返品窓口から返ってきた。返品窓口から届いたお金なので、チェーンを見れば誰でも、所得ではなく返金だと分かる。来年の春、税務署が佐藤さんに尋ねる必要もない。

**今の世界では**
- 家賃は、保証会社、管理会社、銀行を通る。収入は書類で証明する。
- 店はカードやQRの手数料を払い、カード会社が佐藤さんの購買の履歴を持つ。

**この国では**
- 家賃も買い物も、ウォレットからウォレットへ直接、1件1円ほどで届く。
- 店は代金を満額受け取る。

**新しく作れる良い仕組み**
- 佐藤さんの家賃の支払い履歴は誰でも確かめられるので、保証の判断に使え、大家の集金の費用も下がる。
- 今、店が決済の網に払っているお金を、値段や利益に回せる。
- 返品窓口が、その支払いが返金であることを示すので、誰も税務署に説明しなくてよい。
- 会計のときに、どの製品を買ったかまで記録すれば、その製品のメーカーは、佐藤さんの名前を知らないまま、佐藤さんのアドレスをロイヤルカスタマーとして見つけ、直接お礼ができる。佐藤さんの側も、そのことを証明できる。(これは次のストーリー、買い物の主題である。)

**新たに発生する課題**
- カードには、短い信用(翌月払い)、ポイント、チャージバック(支払いの取り消し)もついている。デジタル円は現金で払うのに近い。今は店の手数料でまかなわれているこれらのサービスは、人々が望めば、別のサービスとして戻ってこられる。
- 支払いは、決済の網によって取り消されない。今の現金や銀行振込と同じである。守りは、店の返品窓口、法律、裁判所が担う。返品窓口には争いのときの手続きも組み込め、エスクロー(代金の一時預かり)や保険付きの支払いもサービスとして作れる。
- 田中さんとひまわりスーパーは、佐藤さんのアドレスを知っている。場面1と同じく、これは前提であり、悪用は法律で罰せられる。

*この場面のもとになった気づき: P2、P12〜P14、P20、P21、P32、P49、P50、項目32〜33。*

## 場面3. 毎月、保険料を自分のウォレットから払う

給与が届いた2時間後、正午に、佐藤さんのウォレットは2つの保険料を払った。厚生年金54,900円と、健康保険29,730円。佐藤さんは、働き始めたときに一度設定しただけである。毎月、ウォレットが自動で払い、明細を示す。いくら払い、それが何に使われるのかを。

今の日本なら、佐藤さんに見えるのはこの半分だけだ。会社は佐藤さんの負担分42,315円を毎月の給与から引き、残りの半分は会社が払うので、従業員には見えない。会社は事務も担う。毎月の納付、年1回の算定基礎届、月額変更届、入社と退職のときの届け出である。

この国では、佐藤さんが保険料の全額を払う。月84,630円、1年で1,015,560円、額面の約4分の1である。佐藤さんから新しく取られるお金ではない。会社の負担分は給与に含まれて届き(場面1)、ここで出ていくだけだ。変わるのは、佐藤さんに見えるものである。佐藤さんは、自分の仕事に会社が本当にかけている費用(年4,107,780円)と、社会保険の費用の全体を知るようになる。

1回1回の支払いが、そのまま納付の記録になる。記録はチェーン上にあるので、今の日本で一部の年金記録が失われたようなことは起こらない。来年の春、税務署はこの24回の支払いを見つけ、証明書の提出なしに自動で控除する。

**今の世界では**
- 会社が保険料の半分を天引きし、残りの半分を見えないところで払い、届け出をする。
- 年金の記録は、会社の届け出をもとに年金の機関が管理する。

**この国では**
- 佐藤さんのウォレットが保険料の全額を自動で払い、それが何に使われるかの明細を示す。
- 支払いがそのまま納付の記録になり、控除もそこから計算される。

**新しく作れる良い仕組み**
- 労働と社会保険の本当の費用が、それを稼ぐ本人に見える。
- 納付の記録は失われず、記録を作るための届け出も要らない。
- 会社の社会保険の事務がなくなる。

**新たに発生する課題**
- 保険料は、給与が届く前に引かれなくなる。この国で決めた「明細付きの自動払い」が、支払いを確実にする。今は天引きがその役割を担っている。払い漏れは健康保険の空白につながりうるので、残高が足りないときにウォレットが知らせる仕組みが要る。
- 毎月全額が見えると、保険料の水準をより厳しく見る人が増えるかもしれない。これは、税と保険料が見えるようになることの、政治的な変化の一部である。
- 保険料の算定の基礎にルールが要る。増えた給与をもとに保険料を計算すると、保険料が上がり続ける循環が起きる。今回の実行では、基礎を以前の給与のままにした。

*この場面のもとになった気づき: P16、P33、P35〜P38。*

## 場面4. 翌年の1月、税務署からの通知

2028年1月の初め、佐藤さんのウォレットに税務署からの通知が届いた。佐藤さんに何かを求める通知ではない。税務署が何を見つけ、佐藤さんがいくら納めるかを伝えるものだった。

税務署が読んだのは、公開されたチェーンだけである。登録法人の青葉商事から佐藤さんのアドレスへ、12回の入金があった。4,107,780円で、給与と推定された。佐藤さんのアドレスから年金と健康保険の公金口座へ、24回の支払いがあった。1,015,560円で、控除された。ひまわりスーパーの返品窓口からの5,000円は、返金と見分けられて除かれた。これらの数字から、公開されたルールに従って、通知は所得税を48,300円、住民税を142,200円とした。同じ公開データがあれば誰でも同じ計算ができ、佐藤さんの税のアプリも、確かめるために計算した。数字は一致したので、佐藤さんに異議はなかった。一致しなければ、チェーン上の取引を示して異議を出せた。

今の日本では、同じ1年の終わり方が違う。会社は毎月、所得税の見込み額を源泉徴収する。12月には、佐藤さんが保険や家族について書く書類をもとに年末調整をして、見込み額を直す。住民税は1年遅れて来る。市は会社の届け出から計算し、6月から翌年5月まで佐藤さんの給与から引く。佐藤さんは何もせず、ほとんど何も見ないまま終わる。

1月15日、佐藤さんのウォレットは2つの税の公金口座に190,500円を払った。何の税で、何に使われるかの明細付きである。その日の午後、税務署の確認で、2つの支払いがチェーン上に見つかった。2027年の所得にかかる住民税は、今より1年以上早く納め終わった。今なら、最後の分を納めるのは2029年5月である。

**今の世界では**
- 会社が源泉徴収し、年末調整をし、市に届け出る。住民税は1年後に来る。
- 税務署と市は会社の届け出に頼り、佐藤さんが計算を目にすることはまれである。

**この国では**
- 国が公開データから計算して佐藤さんに通知し、佐藤さんは確かめ、異議を出せる。
- 佐藤さんは、税が何に使われるかの明細付きで、1回、自動で払う。

**新しく作れる良い仕組み**
- 誰でも公開データから税額を計算し直せるので、国の計算を市民が監査できる。
- 所得、保険料、返金はチェーンから読む。年末調整の書類も、証明書も、届け出の照合も要らない。
- 住民税がその年の所得にすぐ追いつくので、所得で決まる負担(例えば保育料)も1年遅れにならずに済む。

**新たに発生する課題**
- 税は190,500円の1回の支払いとして来る。1年の間に取り分けておくこと(場面1)が大切になる。今は源泉徴収がそれを分散している。
- 税の全体が一度に見えると、公金の使い道を厳しく見る目と、税への抵抗の両方が強まりうる。これは見える税の政治的な側面である。
- ルールが推定しない所得には、別の扱いが要る。田中さんの家賃収入960,000円はチェーン上に見えているが、ルールが推定するのは法人からの入金だけなので、田中さんは今と同じく申告する。税務署は、住民どうしの定期的な支払いを確認の対象として拾える。
- チェーンに跡が残らない控除(生命保険料、扶養)には、申出かトークン化した記録が引き続き要る。佐藤さんには今年それがなかった。

*この場面のもとになった気づき: P16、P22、P23、P28、P30、P33、P49、項目24〜31。*

## 場面5. 1年を数字で振り返る

納税を終えた佐藤さんは、税のアプリで1年のまとめを開いた。その隣に、アプリは同じ1年を今の日本で過ごした場合を並べて見せた。同じ仕事、同じ家賃、同じ買い物である。

| | 今の日本 | この国 |
|---|---|---|
| 佐藤さんの仕事に会社がかけた費用 | 4,107,780 | 4,107,780 |
| 額面の給与 | 3,600,000 | 4,107,780 |
| 佐藤さんが払った保険料 | 507,780 | 1,015,560 |
| 所得税 | 53,700 | 48,300 |
| 住民税 | 152,700 | 142,200 |
| 保険料と税を払った後に佐藤さんに残る額 | 2,885,820 | 2,901,720 |

会社がかけた費用は、どちらの世界でもまったく同じだった。この国では、佐藤さんの手元に15,900円多く残った。佐藤さんは理由を知りたくなり、アプリはそれを示せた。すべての数字が、公開データと公開されたルールから来ているからだ。

仕組みそのものは、何の差も生まなかった。これまで会社が負担していた保険料の半分を、今と同じく所得から外したままにすれば、税は1円まで同じになる。15,900円は、この国が選んだルールから来ている。会社が払うものはすべて給与とし、保険料はすべて控除する、というルールである。会社が負担していた半分が給与になったので、給与所得控除がその分にもかかる。今はその半分が給与明細に現れないので、控除もかからない。

お金のまわりの費用も変わった。今は、会社が佐藤さんの分の振込手数料と給与計算の費用を払い(年に最大2万円ほど)、ひまわりスーパーが佐藤さんの買い物のカードの手数料を払い(およそ2万4千円から4万2千円)、市が税の収納と照合の費用を払っている。この国では、佐藤さんの1年分のチェーンの手数料は、およそ100円である。

**今の世界では**
- 会社負担分の保険料は見えず、税のルールはそれを避けて作られている。
- お金が動くための費用は年に数万円で、会社、店、公の負担に分かれている。

**この国では**
- すべての数字を、公開データと公開されたルールまでたどれる。
- 仕組みの効果(0円)と、選んだルールの効果(−15,900円)を区別できる。

**新しく作れる良い仕組み**
- 政策の議論を、正確で共有された数字から始められる。ルールを変えると誰に何が起きるかを、調査からの推計ではなく、全員について計算できる。
- お金を動かす費用は、1人あたり年に数万円から100円ほどに下がる。

**新たに発生する課題**
- この国が選んだルールは、すべての会社員の税を同じように下げるので、税率や控除を見直さなければ税収は減る。これは隠すべき副作用ではなく、開かれた場で決めるべき選択である。
- 同じ暮らしでも、佐藤さんの合計所得は約40万円高く見える。所得で決まる基準(基礎控除の段階、扶養の限度、住民税の非課税の線、保育料)は、新しいルールに合わせて作り直す必要がある。

*この場面のもとになった気づき: A部、P2、P12、P34、P35、P39。*
