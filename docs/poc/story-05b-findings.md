# Story 05b findings: a stolen key, and heirs who disagree

**Status:** first run, 2026-12-26. Evidence: [`evidence/story-05b-key-and-dispute/`](evidence/story-05b-key-and-dispute/README.md). Chosen by the user the same day as option (A): finish checking the paper's hypothesis with the cases story 05 left open ([`story-05-findings.md`](story-05-findings.md), section 2). Decision made on the way: the heavy path can divide an estate by asset ([ADR 0041](../decisions/0041-estate-division-by-asset.md)). Items are marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration, not tested).

## A. Today's version

| Case | Today |
|---|---|
| A stolen phone or card | The bank stops the card on a call; the owner can withdraw at a branch with ID the same or next day; a new card in one to two weeks. Unauthorized withdrawals with stolen cards are often compensated under the depositor protection law (to be confirmed) |
| Heirs who disagree | Accounts stay frozen until the heirs agree or the family court decides; mediation often takes about a year (to be confirmed). Since 2019 each heir may withdraw a limited amount of deposits before the division (to be confirmed). The tax return is still due in 10 months, filed provisionally by statutory shares |

## 1. Observed in the run

V1. [O] **What a thief with the key could do before the report.** With Sato's stolen phone, the thief sent 100,000 yen to an unregistered address (the most the cap allows); 1,000,000 yen more was refused. He also sent 1,000,000 yen to his own registered address, which went through and identifies him (`key_theft.md`).
V2. [O] **The report stopped the thief at once.** One hour after the theft Sato reported in person; the city suspended the address, and the thief's next transfer was refused. His attempt to veto the heavy path with the stolen key was refused too: a suspended address cannot veto.
V3. [O] **Sato got his money back at a new address, but waited 38 days.** The city registered his new address the next day and proposed the heavy path; the Court confirmed the suspension and approved the path a week later; after the 30-day waiting period Sato executed it himself on 2027-07-09. For 38 days he could not use his money.
V4. [O] **A dispute freezes the estate until it is decided, as today.** The city's statutory-share proposal was never approved, because the younger child objected. The estate stayed frozen from Fujiwara's death on 2027-10-01 until the division was executed on 2028-05-22, about 7.5 months (`disputed_estate.md`).
V5. [O] **A division by asset is carried out in one execution.** The family court gave the elder child both parcels and the younger child the 600 shares, balancing with money. The city proposed exactly that (ADR 0041), the Court approved it by a judgment whose hash is the decision's hash, and one execution moved the parcels whole to the elder child (the same tokens, not co-ownership shares), the shares whole to the younger child, and the money 46.67% / 53.33%. Each received 280,000,000 yen in value, within 10,000 yen.
V6. [O] **The tax still follows from public data.** The estate (560,000,000 yen by the same valuations as story 05) gives 179,100,000 yen of inheritance tax, split by what each heir acquired.
V7. [O] **Contract change.** `SuccessorMigration.proposeDivided` and zero/whole-share handling in `RealEstateToken`, with two tests (86 pass). Cost in the run: the divided proposal about 451,000 gas, its execution about 357,000.

## 2. The hypothesis, checked again

Story 05 confirmed one of the four drawbacks (privacy). This run adds the cases it left open.

| Drawback | Story 05 | This run | Verdict now |
|---|---|---|---|
| Privacy leaks | Confirmed | — | **Confirmed** |
| Frozen assets | Six weeks, by design | 7.5 months while the heirs disagreed (V4) | **Same as today.** A dispute freezes assets in both; today's limited withdrawal before division has no counterpart here yet |
| Key loss | Not run | Theft stopped at once and losses capped, but 38 days without access (V1–V3) | **Confirmed in part: the delay.** Losses are smaller and traceable; access is much slower than a bank's |
| Complex succession | Simpler with statutory shares | Simpler with a division by asset too, once decided (V5) | **Simpler than today,** after ADR 0041 |

**What this means for the paper.** Two costs are real: visibility (a premise) and the time to recover a key (a design parameter). The second is not inherent: the 30-day waiting period exists so that a true owner can veto a fraudulent heavy path. When the owner reported in person, the address is suspended and cannot veto anyway, so the wait protects nobody. A shorter waiting period for court-confirmed theft cases would bring recovery close to a bank's. The working hypothesis "large drawbacks for large values, real estate and inheritance" is not supported; the narrower claim from story 05 stands: **for the wealthy, the chain's main cost is visibility, not procedure,** with key recovery as a fixable parameter.

## 3. Paradigm shifts [C]

V8. **A stolen key is a capped, traceable loss.** Today a stolen phone with banking apps can empty accounts through mule accounts before the owner notices. Here the thief can send at most the cap to unregistered addresses; everything else goes to identified people.
V9. **Courts decide; the chain executes.** The family court's decision is still the hard part, as today. What disappears is everything after it: no visits to each bank, broker and registry; one execution carries out the whole division.

## 4. New challenges, in three kinds

**(1) Premises chosen by this project**
- The digital yen has no admin who could reverse the thief's 1,000,000 yen to his registered address (ADR 0037). Recovery is by law against an identified person, not by the money's rules.

**(2) Design tasks with known patterns**
- **Waiting period for theft:** shorten it when the owner reported in person and the Court confirmed the suspension (see section 2).
- **Money during the wait or the dispute:** a limited release to the owner's new address, or to each heir, like today's limited withdrawal before division.
- **Per-token division:** two parcels to two different heirs, or share classes divided differently (ADR 0041, provisional limit).

**(3) Genuinely open risks**
- **The window before the report:** whatever a thief moves to registered addresses before the owner reports is gone until the law recovers it. *Today:* the same window exists for phone banking, often with less traceability.

## 5. Not covered

- Wills (a will is another off-chain document the division follows).
- Heirs abroad (`NationalAbroad` successors).
- A key lost without theft (the same path, without the thief's attempts).

---

# ストーリー05bの気づき: 盗まれた鍵と、意見が分かれる相続人(日本語)

**ステータス:** 最初の実行、2026-12-26。エビデンス: [`evidence/story-05b-key-and-dispute/`](evidence/story-05b-key-and-dispute/README.md)。同日にユーザーが案(A)として選んだ: ストーリー05が残した場合で、論文の仮説の検証を仕上げる([`story-05-findings.md`](story-05-findings.md)、2節)。途中で決めたこと: 重い手続きで、遺産を資産ごとに分けられるようにする([ADR 0041](../decisions/0041-estate-division-by-asset.md))。各項目には**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(検証していないもの)の印を付ける。

## A. 今の社会では

| 場合 | 今 |
|---|---|
| 盗まれた携帯やカード | 電話1本で銀行がカードを止める。本人は身分証で、その日か翌日に窓口で引き出せる。新しいカードは1〜2週間。盗まれたカードによる不正な引き出しは、預金者保護法で補償されることが多い(要確認) |
| 意見が分かれる相続人 | 相続人が合意するか家庭裁判所が決めるまで、口座は凍結されたまま。調停にはしばしば1年ほどかかる(要確認)。2019年から、分割の前でも各相続人が預金を一定額まで引き出せる(要確認)。相続税の申告は10か月で、法定相続分で仮に申告する |

## 1. 実行で観察したこと

V1. [観察] **届け出の前に、鍵を持つ泥棒ができたこと。** 佐藤さんの盗まれた携帯で、泥棒は未登録のアドレスに10万円を送った(上限いっぱい)。さらに100万円は拒否された。泥棒は自分の登録されたアドレスにも100万円を送り、これは通ったが、泥棒が誰かを示している(`key_theft.md`)。
V2. [観察] **届け出で、泥棒はすぐに止まった。** 盗難の1時間後に佐藤さんが窓口で届け出ると、市がアドレスを一時停止し、泥棒の次の送金は拒否された。盗んだ鍵で重い手続きに拒否権を使おうとした試みも拒否された。一時停止されたアドレスは拒否権を使えない。
V3. [観察] **佐藤さんは新しいアドレスでお金を取り戻したが、38日待った。** 市は翌日に新しいアドレスを登録し、重い手続きを提案した。裁判所は1週間後に一時停止を確定し、手続きを承認した。30日の待機期間の後、2027-07-09に佐藤さん自身が実行した。38日間、佐藤さんは自分のお金を使えなかった。
V4. [観察] **争いがあると、決まるまで遺産は凍結される。今と同じ。** 次男が異議を出したので、市の法定相続分の提案は承認されなかった。遺産は、藤原さんが亡くなった2027-10-01から、分割が実行された2028-05-22まで、約7.5か月凍結された(`disputed_estate.md`)。
V5. [観察] **資産ごとの分割は、1回の実行で行える。** 家庭裁判所は、長男に2つの土地を、次男に600株を与え、お金で釣り合いを取った。市はそのとおりに提案し(ADR 0041)、裁判所は審判の文書のハッシュを判決のハッシュとして承認した。1回の実行で、土地はそのまま長男に(共有持分ではなく同じトークンのまま)、株式はそのまま次男に、お金は46.67%と53.33%に動いた。2人とも、価値で1万円以内の差で2億8,000万円ずつを受け取った。
V6. [観察] **相続税は、引き続き公開データから計算できる。** 遺産(ストーリー05と同じ評価で5億6,000万円)から、相続税1億7,910万円が出て、各相続人が取得した分に応じて分けられる。
V7. [観察] **コントラクトの変更。** `SuccessorMigration.proposeDivided`と、`RealEstateToken`での割合0と100%の扱いを加え、テストを2件書いた(86件成功)。実行での費用は、分割の提案が約451,000ガス、その実行が約357,000ガス。

## 2. 仮説の再検証

ストーリー05は、4つの難点のうち1つ(プライバシー)を裏付けた。この実行は、残っていた場合を加える。

| 難点 | ストーリー05 | この実行 | 現時点の判定 |
|---|---|---|---|
| 資産が見えてしまう | 裏付けられた | — | **裏付けられた** |
| 資産が動かせなくなる | 設計どおり6週間 | 相続人の意見が分かれた間、7.5か月(V4) | **今と同じ。** 争いがあればどちらでも凍結される。今の分割前の一部引き出しに当たる仕組みは、ここにはまだない |
| 鍵をなくす | 実行していない | 盗難はすぐ止まり、損失には上限があるが、38日間使えない(V1〜V3) | **一部裏付けられた: 時間がかかる。** 損失は小さく、たどれるが、使えるようになるまでは銀行よりずっと遅い |
| 相続が複雑になる | 法定相続分なら単純 | 資産ごとの分割でも、決まった後は単純(V5) | **今より単純。** ADR 0041の後 |

**論文にとっての意味。** 本当の費用は2つある。見えてしまうこと(前提)と、鍵の回復にかかる時間(設計の値)である。2つ目は、本質的なものではない。30日の待機期間は、本当の持ち主が不正な重い手続きに拒否権を使えるようにするためにある。持ち主が窓口で届け出た場合、アドレスは一時停止され、どのみち拒否権を使えないので、待機は誰も守っていない。裁判所が盗難を確定した場合の待機期間を短くすれば、回復は銀行に近づく。作業仮説「大きな金額、不動産、相続には大きな難点がある」は裏付けられない。ストーリー05の狭い主張が残る: **富裕層にとってのチェーンの主な費用は、手続きではなく、見えてしまうことである。** 鍵の回復は、直せる設計の値である。

## 3. パラダイムシフト [考察]

V8. **盗まれた鍵は、上限があり、たどれる損失になる。** 今、銀行のアプリが入った携帯を盗まれると、持ち主が気づく前に、受け子の口座を通じて口座が空になりうる。ここでは、泥棒が未登録のアドレスに送れるのは上限までで、それ以外は身元の分かる人に届く。
V9. **裁判所が決め、チェーンが実行する。** 家庭裁判所の判断は、今と同じく難しい部分のままである。消えるのはその後のすべてである。銀行、証券会社、登記所を回る必要はなく、1回の実行で分割全体が行われる。

## 4. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- デジタル円には、泥棒が自分の登録されたアドレスに送った100万円を取り消せる管理者がいない(ADR 0037)。回復は、お金のルールではなく、身元の分かる人に対する法律による。

**(2) 既知のやり方がある設計の課題**
- **盗難の場合の待機期間:** 持ち主が窓口で届け出て、裁判所が一時停止を確定した場合は短くする(2節を参照)。
- **待機や争いの間のお金:** 持ち主の新しいアドレスや各相続人に、一定額を先に渡す仕組み。今の分割前の一部引き出しに当たる。
- **トークンごとの分割:** 2つの土地を別々の相続人に、あるいは株式の種類ごとに違う分け方をする場合(ADR 0041の仮の制限)。

**(3) 本当に開かれたリスク**
- **届け出までの時間:** 持ち主が届け出る前に泥棒が登録されたアドレスに動かしたお金は、法律で取り戻すまで戻らない。*今は:* 携帯のバンキングにも同じ時間があり、たどれる度合いはしばしば低い。

## 5. 今回の範囲外

- 遺言(遺言も、分割が従うチェーンの外の文書である)。
- 国外の相続人(`NationalAbroad`の承継者)。
- 盗難ではない鍵の紛失(泥棒の試みがないだけで、同じ手続き)。
