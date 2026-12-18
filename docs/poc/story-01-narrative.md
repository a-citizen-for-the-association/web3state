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

**New challenges**
- A card also gives short credit (pay next month), points and chargebacks. The digital yen is like paying in cash. These services, funded today by the shop's fees, can return as separate services if people want them.
- A payment cannot be reversed by a network, as with cash or a bank transfer today. Protection rests on the shop's refund desk, the law and the courts. The refund desk can also carry a dispute procedure, and escrow or insured payments can be built as services.
- Tanaka and Himawari know Sato's address. As in scene 1, this is the premise, and misuse is punished by law.

*Findings behind this scene: P2, P12–P14, P20, P21, P32, P49, items 32–33.*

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

**新たに発生する課題**
- カードには、短い信用(翌月払い)、ポイント、チャージバック(支払いの取り消し)もついている。デジタル円は現金で払うのに近い。今は店の手数料でまかなわれているこれらのサービスは、人々が望めば、別のサービスとして戻ってこられる。
- 支払いは、決済の網によって取り消されない。今の現金や銀行振込と同じである。守りは、店の返品窓口、法律、裁判所が担う。返品窓口には争いのときの手続きも組み込め、エスクロー(代金の一時預かり)や保険付きの支払いもサービスとして作れる。
- 田中さんとひまわりスーパーは、佐藤さんのアドレスを知っている。場面1と同じく、これは前提であり、悪用は法律で罰せられる。

*この場面のもとになった気づき: P2、P12〜P14、P20、P21、P32、P49、項目32〜33。*
