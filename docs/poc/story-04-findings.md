# Story 04 findings: public assistance that comes to the person

**Status:** first run, 2026-12-26. Evidence: [`evidence/story-04-public-assistance/`](evidence/story-04-public-assistance/README.md). Storyline agreed with the user the same day ([`story-direction.md`](story-direction.md), step 3, the poor): Kobayashi loses a job, the city notices from public data, tells him he may be eligible, and pays on his consent, option (b). Items are marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration, not tested).

## A. Today's version

| Step | Today | Problems often pointed out |
|---|---|---|
| Applying | The person goes to the city's welfare office and applies; nothing starts without an application | Being turned away at the counter; shame |
| Investigation | A caseworker examines income and assets, queries banks, and asks relatives whether they can support the person | Takes time; many do not apply to avoid the relatives being asked |
| Payment | Monthly, the minimum cost of living minus income, to a bank account or at the counter | Every change of income has to be reported |
| Result | The share of eligible people who actually receive it (take-up rate) is commonly estimated at around 20% (to be confirmed) | Most of those who should receive it do not |

Intermediaries today: the welfare office's counter and caseworkers, banks (account queries and payment), relatives (support queries), and the person's own paperwork. Even a flat payment to everyone, the 2020 special cash payment, took months to arrive.

## 1. Observed in the run

W1. [O] **The city noticed without an application.** On 2027-05-10 the welfare office computed every resident's April pay from public transfers by registered corporations. Kobayashi's was 0, below the minimum cost of living (130,000 yen in this run), and he received a notice from the city. Nobody applied (`office_log.jsonl`, `case_kobayashi.md`).
W2. [O] **The person decided.** Kobayashi signed a consent with his household size and his savings address. A resident notified in February, with 80,000 yen a month, did not answer: nothing was paid, and the office did not notify again (option (b)).
W3. [O] **The asset check was a look at public data.** Kobayashi had moved 60,000 yen to another address of his own in February. The office saw that transfer on the chain, confirmed that he had declared that address, and read its balance: within the allowance. No bank was queried, and no relative was asked.
W4. [O] **Payment started three days after consent and followed his income.** The difference came on the 15th of each month: 130,000 yen while he had no pay, then 70,000, 40,000 and 10,000 yen as his part-time pay rose, 510,000 yen in all. He reported nothing (`case_kobayashi.md`).
W5. [O] **Support ended by itself, with a way back.** When his pay reached 200,000 yen in October, the November payment was 0 and the city told him that support had ended and that, if his income fell again, it would notify him without an application.
W6. [O] **The notices are trustworthy.** Kobayashi's wallet confirmed that both notices came from the municipality (the holder of the ResidentLink municipality role) and that their texts match the hashes on the chain (`kobayashi_wallet.json`).
W7. [O] **Cost.** 64 transactions for the year; a payment from the treasury about 56,000 gas, a notice about 27,000.

## 2. Paradigm shifts [C]

Ordered by impact.

W8. **From application to notice: the take-up gap can close.** Today the person must know about the system, go to the counter and apply, and most eligible people do not. Here the state sees from its own data who has fallen below the line and says so. The person only has to answer. The main reason for today's low take-up, that assistance waits for an application, disappears.
W9. **The investigation becomes a check of public data.** Bank queries, asset paperwork and much of the caseworker's verification are replaced by reading the chain and checking the person's signed declaration against it. Caseworkers can spend their time on what needs people: health, housing, finding work.
W10. **Assistance follows income month by month.** Today a change of income has to be reported, and mistakes become overpayments or suspicions of fraud. Here the amount is computed from the pay already on the chain, so working more never needs a report, and stopping is automatic.
W11. **Leaving and coming back costs nothing.** Because the state keeps watching income, a person who leaves assistance knows they will be told if they fall below the line again. The fear of losing a safety net once off it, a known reason people stay on assistance, weakens.
W12. **The same machinery serves any income-based benefit.** Child allowances, emergency payments and tax-free-household benefits can reach the right addresses in days, without forms or bank-account registration (compare the 2020 payment).

## 3. New challenges, in three kinds

**(1) Premises chosen by this project**
- Receiving assistance is visible at the address level: the treasury's payments carry the code `public-assistance` (ADR 0039; `public_view_kobayashi.md`). No name is on the chain, and misusing a known address-person link is punished by law. *Today:* receiving assistance is confidential, but the person has to reveal their situation at the counter, to banks' inquiries and to relatives.

**(2) Design tasks with known patterns**
- **The first gap:** Kobayashi's last pay was on 2027-03-25 and the first assistance came on 2027-05-15, because the office checks last month's income once a month. Checking when an expected pay does not arrive, or weekly, would shorten it to days.
- **The real rules:** this run uses a simple difference. Public assistance also has an earnings deduction (so that working always pays), rent, household size and other parts; all are computations on the same data.
- **People who cannot operate a wallet:** delegation and allowances (ADR 0036) are needed for some of the people this system serves most.

**(3) Genuinely open risks**
- **Assets the state cannot see:** money that never passed through the person's registered address (for example, from abroad or from other people's addresses) is not in the trail. The declaration and the law still carry that part. *Today:* bank queries reach domestic accounts only; cash and assets held elsewhere are equally hard to see.
- **Income outside pay:** this run counts pay from registered corporations. Informal work, transfers from family and income from abroad need rules for what counts.

## 4. Not covered by this run

- Households of more than one person, rent and the earnings deduction.
- Delegation for people who cannot use a wallet.
- Other benefits (child allowance, pensions for low income), and the comparison of costs with today's administration.

---

# ストーリー04の気づき: 本人のもとに届く生活保護(日本語)

**ステータス:** 最初の実行、2026-12-26。エビデンス: [`evidence/story-04-public-assistance/`](evidence/story-04-public-assistance/README.md)。筋書きは同日にユーザーと合意した([`story-direction.md`](story-direction.md)、第3段階、貧困層): 小林さんが職を失い、市が公開データから気づき、対象になりうると知らせ、本人の同意で支給する(案(b))。各項目には**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(検証していないもの)の印を付ける。

## A. 今の社会では

| 段階 | 今 | よく指摘される問題 |
|---|---|---|
| 申請 | 本人が市の福祉事務所に行って申請する。申請がなければ何も始まらない | 窓口で追い返されること、恥ずかしさ |
| 調査 | ケースワーカーが収入と資産を調べ、銀行に照会し、親族に援助できるかを問い合わせる | 時間がかかる。親族に問い合わせが行くのを避けて、申請しない人が多い |
| 支給 | 毎月、最低生活費から収入を引いた額を、口座か窓口で払う | 収入が変わるたびに届け出が要る |
| 結果 | 対象になりうる人のうち、実際に受けている人の割合(捕捉率)は、2割前後という推計が多い(要確認) | 受けるべき人の多くが受けていない |

今、間に入る者: 福祉事務所の窓口とケースワーカー、銀行(口座の照会と支払い)、親族(扶養の照会)、そして本人の書類。全員に同じ額を配るだけの2020年の特別定額給付金でさえ、届くまでに数か月かかった。

## 1. 実行で観察したこと

W1. [観察] **申請なしに、市が気づいた。** 2027-05-10、福祉事務所は登録法人からの公開の送金から、すべての住民の4月の給与を計算した。小林さんは0円で、最低生活費(この実行では13万円)を下回ったので、市から知らせが届いた。誰も申請していない(`office_log.jsonl`、`case_kobayashi.md`)。
W2. [観察] **本人が決めた。** 小林さんは、世帯の人数と貯金のアドレスを書いた同意に署名した。2月に知らせを受けた月収8万円の住民は答えなかった。何も払われず、市も重ねて知らせなかった(案(b))。
W3. [観察] **資産の確認は、公開データを見ることだった。** 小林さんは2月に、自分の別のアドレスに6万円を移していた。市はその送金をチェーンで見て、そのアドレスが申告されていることを確かめ、残高を読んだ。認められる範囲内だった。銀行への照会も、親族への問い合わせもなかった。
W4. [観察] **支給は同意の3日後に始まり、収入に合わせて変わった。** 差額は毎月15日に届いた。給与がない間は13万円、パートの給与が増えるにつれて7万円、4万円、1万円、合わせて51万円。小林さんは何も届け出ていない(`case_kobayashi.md`)。
W5. [観察] **支援はひとりでに終わり、戻る道も示された。** 10月に給与が20万円に戻ると、11月の支給額は0円になった。市は、支援が終わったことと、収入がまた下がれば申請なしに知らせることを伝えた。
W6. [観察] **知らせは信頼できる。** 小林さんのウォレットは、2つの知らせがどちらも市(ResidentLinkの市の役割を持つアドレス)から来たことと、本文がチェーン上のハッシュと一致することを確かめた(`kobayashi_wallet.json`)。
W7. [観察] **費用。** 1年で64件の取引。国庫からの支払いは約56,000ガス、知らせは約27,000ガスだった。

## 2. パラダイムシフト [考察]

影響の大きい順に並べる。

W8. **申請から知らせへ: 受けるべき人が受けていない状態が解消しうる。** 今は、本人が制度を知り、窓口に行き、申請しなければならず、対象になりうる人の多くが受けていない。ここでは、国が自分のデータから、誰が基準を下回ったかを見て、本人に伝える。本人は答えるだけでよい。今の捕捉率の低さの主な原因である「支援は申請を待つ」が消える。
W9. **調査が、公開データの確認になる。** 銀行への照会、資産の書類、ケースワーカーの確認作業の多くが、チェーンを読み、本人の署名付きの申告と照らすことに置き換わる。ケースワーカーは、人が要る仕事、つまり健康、住まい、仕事探しに時間を使える。
W10. **支給が、月ごとに収入に合わせて変わる。** 今は、収入が変わるたびに届け出が要り、間違いは過払いや不正の疑いになる。ここでは、チェーンにすでにある給与から額が計算されるので、多く働いても届け出は要らず、終わるのも自動である。
W11. **抜けるのも戻るのも、負担がない。** 国が収入を見続けるので、生活保護を抜けた人は、また基準を下回れば知らせが来ると分かっている。一度抜けたら安全網を失うという恐れ(生活保護にとどまる理由として知られている)が弱まる。
W12. **同じ仕組みが、収入に基づくあらゆる給付に使える。** 児童手当、緊急の給付、住民税非課税世帯への給付は、書類も口座の登録もなしに、数日で正しいアドレスに届けられる(2020年の給付と比べて)。

## 3. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- 生活保護を受けていることは、アドレス単位で見える。国庫の支払いには`public-assistance`のコードが付く(ADR 0039、`public_view_kobayashi.md`)。名前はチェーンに載らず、アドレスと個人の結びつきの悪用は法律で罰する。*今は:* 受給は秘密にされるが、本人は窓口、銀行の照会、親族に自分の状況を明かさなければならない。

**(2) 既知のやり方がある設計の課題**
- **最初の空白:** 小林さんの最後の給与は2027-03-25で、最初の支給は2027-05-15だった。市が前月の収入を月に1回確かめるからである。来るはずの給与が来なかったときや毎週確かめるようにすれば、数日に縮められる。
- **実際のルール:** この実行は単純な差額を使った。生活保護には、勤労控除(働けば必ず手取りが増えるようにする)、家賃、世帯の人数などの部分もある。どれも同じデータの上の計算である。
- **ウォレットを操作できない人:** 代理と小遣いの仕組み(ADR 0036)は、この制度が最も支えるべき人の一部に必要である。

**(3) 本当に開かれたリスク**
- **国に見えない資産:** 本人の登録されたアドレスを一度も通らなかったお金(たとえば海外から、あるいはほかの人のアドレスから)は、たどれる記録に入らない。その部分は引き続き申告と法律が担う。*今は:* 銀行の照会が届くのは国内の口座だけで、現金やほかの場所の資産は同じように見えにくい。
- **給与以外の収入:** この実行は登録法人からの給与を数えた。非公式の仕事、家族からの送金、海外からの収入については、何を収入に数えるかのルールが要る。

## 4. 今回の範囲外

- 2人以上の世帯、家賃、勤労控除。
- ウォレットを使えない人のための代理。
- ほかの給付(児童手当、低所得者の年金)と、今の行政の費用との比較。
