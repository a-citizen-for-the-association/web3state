# PoC direction: a step-by-step story (user's memo)

**Recorded 2026-11-28 at the user's request.** This replaces the theme list in [`themes.md`](themes.md) as the way forward. Not started: on resume, build a persuasive story **in dialogue with the user** first.

## Approach

Try things **little by little**: a sequence of scenarios that build on each other into one story, rather than a list of independent themes. For each step, ask: **what changes compared with today's world**, what **new good mechanisms** become possible, and what **bad points** arise.

*Note (2026-12-19, user): "bad points" is replaced by **new challenges**: they are the other challenges that arise when today's mechanisms are rebuilt on a chain, not defects. Do not frame them negatively, and do not assume that web3 is worse by default.*

Ground rule: the fact that an address can become known is mentioned briefly, **not treated as a major drawback**.

## Story outline (the user's questions)

1. **An ordinary company employee receives salary in the stablecoin.** *(The money is the digital yen, a Bank of Japan CBDC in two tiers, [ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md); the user's original wording is kept.)* Next, **the tax office computes the tax due from that data**. Then **the employee pays the tax.** Personal data stays private, but the flow of salary receipts and the tax paid on it are public on-chain. Compared with today, what additional good mechanisms can be built, and what bad points arise?
2. **An ordinary person goes shopping.** Instead of handing all personal data to companies as today, a new service shares only partial information both ways using NFTs and similar means. What changes compared with today's mechanisms?
3. **Other people:** what if the person is not a company employee but a **public servant**? A **politician** or another special occupation? The **poor**? The **wealthy**?
4. **Other countries:** if other countries had the same mechanism, what would happen **at the national level**? At the **people's level**, what new businesses and forms of mutual cooperation become possible?
5. **In the end:** how does the state differ from today's states?

The PoCs are to follow this story.

## Lenses to apply at every step

Added 2026-12-05, after the step-1 findings missed the most important shift (banks dropping out of money flows) until the user pointed it out.

1. **Draw today's flow first.** Before listing findings, draw how the same activity works today, with **every intermediary**: banks and payment networks, vendors, professions, public bodies. Then compare: who **disappears**, who **loses or gains revenue**, who gets a **new role**. A simulation silently leaves out the intermediaries it removes, so what is missing from the run must be looked for on purpose.
2. **Money and credit:** where the money sits, who earns the interest on it, what happens to credit creation and monetary policy.
3. **Information:** who knew what before and who knows it now; which information monopolies end.
4. **Public finance and sovereignty:** public costs and revenue, and revenue that may flow abroad.
5. **People:** the effect on each group (employee, employer, the poor, the wealthy, and so on).
6. **Order by impact:** society-level shifts first, procedural details after.

## Why this was missed (step 1, first version)

- The findings were organised by the actors in the run (employee, employer, tax office, city, landlord, shop). Banks were not actors because the design had already removed them, so their absence produced no finding.
- The evidence-first marking ([O]/[C]) favoured small, checkable items over structural inference.
- "Banks are not used" had been a premise of the design since the stablecoin decisions, so it read as background rather than as a difference from today.
- The list was ordered by actor, not by impact, so even a structural item would have been buried.

**Progress:** step 1 first run (2026-12-05) — [`story-01-findings.md`](story-01-findings.md). Step 2 first run (2026-12-20) — [`story-02-findings.md`](story-02-findings.md). Step 2b first run (2026-12-23) — [`story-02b-findings.md`](story-02b-findings.md). Step 3 (politicians) first run (2026-12-26) — [`story-03-findings.md`](story-03-findings.md). Step 3 (the poor) first run (2026-12-26) — [`story-04-findings.md`](story-04-findings.md). Step 3 (the wealthy) first run (2026-12-26) — [`story-05-findings.md`](story-05-findings.md); open cases (key theft, disputed estate) — [`story-05b-findings.md`](story-05b-findings.md). Step 4 scene 5 (people across borders) first run (2026-12-26) — [`story-06-findings.md`](story-06-findings.md).

**Step 2 scope (agreed 2026-12-20):** Himawari pays through a checkout contract set to record item codes (one other shop's contract does not record them, for comparison); a fictional maker finds its loyal addresses from chain data off-chain; it sends them an offer of a new-product sample (the delivery address is exchanged off-chain); Sato proves by signature that their address is a loyal customer. Whether item codes are recorded is a setting of the contract. What a company gives its loyal customers is the company's own choice, not a state design question.

*Note for later (user, 2026-12-20): customers' voice and shareholders.* In Japan in the 1980s and 1990s people spoke of "Sony believers" (ソニー信者). On a chain, such loyalty can be seen at once. Companies that value their loyal customers change their relationship with users: they are expected to treat customers better, and customers' voice grows. Today the party that can change a company's course is its shareholders, but shareholders are not necessarily customers; they think of profitability, and it is doubtful that they really care about the products. This mechanism may change that contradiction, a potentially large paradigm shift. The user wants a PoC to show that this change can happen (not necessarily in step 2).

**Decided (2026-12-20): (b).** This runs as a separate step 2b after step 2, since it builds on finding loyal addresses. Candidate shape: count the overlap between a maker's shareholders (ShareToken, ADR 0030) and its customers on chain, and hold a poll open only to addresses with proven purchases. *Consumer co-ops are not a precedent (user, a co-op member):* members formally hold one vote each through representative meetings (総代会), but in practice a member finds no way to bring their voice into management or products. Formal ownership has not given customers a voice.

**Step 2b storyline (set by the user, 2026-12-23; replaces the candidate shape above):** Sato shops at a supermarket and a convenience store, choosing products by their own standards (natural ingredients, a company that does not take too much profit, serious climate action) and so buying the same company's products every time. Today the company cannot notice such a person, and Sato cannot prove buying this way; web3state shows both are possible (premises: CBDC payment on a chain is normal, and applications pay with item codes recorded). When this is normal, companies can approach people with such buying behaviour (ask for advice, have new-product samples evaluated), and buyers can show they are long-time users: a relationship between companies and users that cannot exist today may emerge. The buyer's reason need not be visible; the buying is what is seen and proved. Shareholder overlap is left for later (BACKLOG).

**Step 3 order (decided 2026-12-26):** politicians → the poor → the wealthy. Public servants are not a separate step: their pay works like step 1's salary with a public payer, and public money's flow is shown with the politicians' step (kept as a note). The wealthy stay in because they test the weak side of the paper's hypothesis (large values, real estate, inheritance) and pair with the poor.

**Politicians (agreed 2026-12-26): option (B).** An ordinary year of a Diet member's political money, plus a re-enactment of the 2023–24 faction slush-fund scheme. On the way the user asked why political organizations are not legal persons; decided that in web3state they become legal persons by notification and that money between them moves only as recorded spending and income, with today's rules kept so that only the mechanism differs ([ADR 0040](../decisions/0040-political-organizations-as-legal-persons.md)).

**The poor (agreed 2026-12-26): option (b).** Public assistance: the state notices from public pay data that a resident has fallen below the minimum cost of living, tells them, and pays on their signed consent (with household size and savings addresses); no application. Automatic payment without consent (a) was not chosen, so that the person decides and declares what the state cannot see.

**Step 4: other countries (started 2026-12-26).** Candidate scenes: (1) a foreign worker's remittance, (2) trade settlement, (3) tax for people working in two countries, (4) cross-border aid, and (5) **added by the user:** cross-border problem-solving projects built by people, DAO-like, to test the possibility of people-led rather than politics-led diplomacy (climate change, Global South). Scene 5 first. Decisions: country B (the recipients) has **no** web3state mechanisms (option (b)); amounts are **people-scale**, so the cap stays as it is (option (3)): for example 10,000 people in country A each give 1,000 yen a month, 10 million yen a month, under today's rules. Gifts go from each person's own address, not through a pool ([ADR 0042](../decisions/0042-standing-gifts-from-each-person.md)). Country B's side needs a small substitute mechanism (something like an on-chain DAO); in the PoC it is a stand-in, and its design is the starting point of the user's next project, **community network**, a bridge until web3state exists (a separate project).

**The wealthy (agreed 2026-12-26): option (B).** A wealthy founder's year: a land sale (atomic settlement), money moved abroad (cap and licensed exchanger with declaration), death and inheritance by the heavy path, inheritance tax from public data, and what his address shows. It tests the weak side of the paper's hypothesis.

---

# PoCの方向性: 段階を追ったストーリー(ユーザーのメモ)(日本語)

**2026-11-28、ユーザーの求めで記録。** これからの進め方として、[`themes.md`](themes.md)のテーマの一覧に代わるもの。未着手: 再開したら、まず**ユーザーと対話しながら**説得力のあるストーリーを作る。

## 進め方

独立したテーマを並べるのではなく、**少しずつ試していく**: 積み重なって1つのストーリーになる一連のシナリオにする。各段階で、**今の世界と何が変わるのか**、どのような**良い仕組みが新しく作れるのか**、どのような**ダメな点が生じるのか**を問う。

*注記(2026-12-19、ユーザー): 「ダメな点」は**新たに発生する課題**と言い換える。これは、今の仕組みをチェーンの上に作り直したときに生じる別の課題であり、欠陥ではない。否定的に書かず、web3だから劣るという先入観を持たない。*

前提: アドレスが知られうることは簡単に指摘するにとどめ、**大きなデメリットとは捉えない**。

## ストーリーの骨子(ユーザーの問い)

1. **普通に働く会社員が、給与所得をステーブルコインで受け取る。** *(お金はデジタル円、つまり日本銀行が発行し二層構造で流通させるCBDCである。[ADR 0033](../decisions/0033-digital-yen-two-tier-cbdc.md)。ユーザーの元の言葉を残す。)* 次に、**そのデータをもとに税務署が納税額を計算する。** 次に、**会社員が納税する。** 個人情報は公開しないが、給与所得の受け取りの流れと、それに対する納税額はチェーン上で公開される。今と比べて、追加でどのような良い仕組みが作れるのか、またはどのようなダメな点が生じるのか。
2. **一般人が買い物をする。** 今のように企業に全ての個人情報を渡すのではなく、NFTなどを使って部分的に相互に情報を共有する新しいサービスが考案されたとして、今の世界の仕組みと何が変わるのか。
3. **ほかの人々:** 会社員ではなく**公務員**だったらどうか。**政治家**のような特殊な職業ならどうか。**貧困層**は。**富裕層**は。
4. **ほかの国:** 世界のほかの国にも同じ仕組みがあったら、**国家レベル**ではどのようなことが起こるか。**民衆レベル**では、どのような新しいビジネスや相互協力ができるのか。
5. **最終的に:** 国家は今の国家とどのように違ってくるのか。

実証実験はこのストーリーに沿って行う。

## 各段階で必ず当てる観点

2026-12-05に追加。第1段階の気づきで、最も重要な変化(お金の流れから銀行が外れること)が、ユーザーに指摘されるまで漏れていたため。

1. **まず今の流れを描く。** 気づきを挙げる前に、同じ活動が今どう行われているかを、**すべての仲介者**(銀行や決済ネットワーク、業者、専門職、公的機関)を含めて描く。そのうえで比べる: 誰が**いなくなる**か、誰の**収益が減り、または増える**か、誰に**新しい役割**ができるか。シミュレーションは、取り除いた仲介者を黙って省いてしまう。だから、実行に「ないもの」は意識して探す。
2. **お金と信用:** お金がどこにあるか、その利息を誰が得るか、信用創造と金融政策がどうなるか。
3. **情報:** 誰が何を知っていて、今は誰が知っているか。どの情報の独占が終わるか。
4. **財政と主権:** 公的なコストと収入、海外へ流れうる収益。
5. **人々:** 層ごとの影響(会社員、雇用主、貧困層、富裕層など)。
6. **影響の大きさの順に並べる:** 社会全体に関わる変化を先に、手続きの細部を後にする。

## 見落としの原因(第1段階の最初の版)

- 気づきを、実行に登場した人物(会社員、雇用主、税務署、市、大家、店)ごとに整理した。銀行は、設計の時点ですでに取り除かれていたので登場人物にならず、いないことが気づきにつながらなかった。
- エビデンスを優先する印付け([観察]/[考察])が、構造についての推論より、小さく確認しやすい項目を優先させた。
- 「銀行を使わない」はステーブルコインの決定以来の設計の前提だったので、今との違いではなく背景として読んでしまった。
- 一覧を影響の大きさではなく登場人物の順に並べたので、構造的な項目があっても埋もれていた。

**進捗:** 第1段階の1回目の実行(2026-12-05) — [`story-01-findings.md`](story-01-findings.md)。第2段階の1回目の実行(2026-12-20) — [`story-02-findings.md`](story-02-findings.md)。段階2bの1回目の実行(2026-12-23) — [`story-02b-findings.md`](story-02b-findings.md)。第3段階(政治家)の1回目の実行(2026-12-26) — [`story-03-findings.md`](story-03-findings.md)。第3段階(貧困層)の1回目の実行(2026-12-26) — [`story-04-findings.md`](story-04-findings.md)。第3段階(富裕層)の1回目の実行(2026-12-26) — [`story-05-findings.md`](story-05-findings.md)。残りの場合(鍵の盗難、争いのある相続) — [`story-05b-findings.md`](story-05b-findings.md)。第4段階の場面5(国境を越える人々)の1回目の実行(2026-12-26) — [`story-06-findings.md`](story-06-findings.md)。

**第2段階の範囲(2026-12-20に合意):** ひまわりスーパーは、商品番号を記録する設定のレジのコントラクトで支払いを受ける(比べるため、もう1つの店のコントラクトは記録しない)。架空のメーカーが、チェーンのデータからロイヤルカスタマーのアドレスをチェーンの外で見つける。メーカーはそのアドレスに新商品のサンプルの案内を送る(送り先の住所はチェーンの外でやり取りする)。佐藤さんは、自分のアドレスがロイヤルカスタマーであることを署名で証明する。商品番号を記録するかどうかは、コントラクトの設定で決まる。ロイヤルカスタマーに何をするかは企業が考えることで、国の設計の問いではない。

*後のための備考(ユーザー、2026-12-20): 顧客の声と株主。* 1980年代から1990年代の日本には「ソニー信者」という言葉があった。チェーンの上なら、そのような状態は即座に判断できる。ロイヤルカスタマーを大切にすることで、企業とユーザーの関係は大きく変わる。企業は顧客をもっと大切にする方向に動くと予想され、顧客の声が大きくなる。今、企業の動きを変えられるのは株主だが、株主が顧客とは限らない。株主が考えるのは収益性であり、その企業の製品のことを本当に考えているのかには疑問がある。この仕組みは、その矛盾をも変える可能性があり、非常に大きなパラダイムシフトになりうる。ユーザーは、この変革が起こりうることもPoCで示したいと考えている(第2段階でなくてもよい)。

**決定(2026-12-20): (b)。** ロイヤルカスタマーのアドレスを見つけることが前提になるので、第2段階の後に別の段階2bとして実行する。形の候補: メーカーの株主(ShareToken、ADR 0030)と顧客の重なりをチェーン上で数え、購入の実績を証明したアドレスだけが参加できる投票を開く。*生協は先例にならない(生協の利用者であるユーザーの指摘):* 組合員は形式上、総代会を通じて1人1票を持つが、実際には自分の声を運営や商品に反映させる方法が見つからない。形式上の所有は、顧客に声を与えていない。

**段階2bの筋書き(ユーザーが決定、2026-12-23。上の形の候補に代わる):** 佐藤さんはスーパーとコンビニで買い物をする。自分の基準(天然素材、企業が利益を取りすぎていない、気候変動対策をきちんとやっている)で製品を選び、そのため毎回同じ企業の製品を買う。今は、企業はそのような人に気づけず、佐藤さんもそういう買い方をしていると証明できない。web3stateではどちらもできることを示す(前提: チェーン上のCBDCで払うのが当たり前で、品番を記録して払えるアプリケーションがある)。これが当たり前になれば、企業はそうした購買行動を持つ人にアプローチでき(意見を求める、新商品のサンプルを評価してもらう)、購買者も長く使っていることを示せる。今は存在し得ない企業とユーザーの関係が出現する可能性がある。購買者の理由が見える必要はない。見えて証明されるのは、買ってきたという事実である。株主との重なりは後に回す(BACKLOG)。

**第3段階の順番(2026-12-26に決定):** 政治家 → 貧困層 → 富裕層。公務員は独立した段階にしない: 給与は払う側が公金になるだけで第1段階と同じ仕組みであり、公金の流れは政治家の段階で示す(備考として残す)。富裕層は、論文の仮説の弱い側(大きな金額、不動産、相続)を検証し、貧困層と対になるので扱う。

**政治家(2026-12-26に合意): 案(B)。** 国会議員の政治資金のふつうの1年に、2023〜24年の派閥の裏金の手口の再現を加える。途中でユーザーが、なぜ政治団体は法人ではないのかを問うた。web3stateでは政治団体は届け出で法人になり、政治団体の間のお金は記録された支出と収入としてだけ動くと決めた。仕組みの違いだけを比べるため、ルールは今と同じにする([ADR 0040](../decisions/0040-political-organizations-as-legal-persons.md))。

**貧困層(2026-12-26に合意): 案(b)。** 生活保護: 国が公開の給与のデータから、住民が最低生活費を下回ったことに気づき、本人に知らせ、本人の署名付きの同意(世帯の人数と貯金のアドレスを含む)で支給する。申請は要らない。同意なしの自動支給(a)は選ばなかった。本人が決め、国に見えないものを申告するためである。

**第4段階: ほかの国(2026-12-26に開始)。** 場面の候補: (1) 外国人労働者の送金、(2) 貿易の決済、(3) 2つの国で働く人の税、(4) 国境を越える支援、(5) **ユーザーが追加:** 人々がDAOのような形で作る、国境を越えた課題解決のプロジェクト。政治主導ではなく民衆主導での外交の可能性を検証する(気候変動、グローバルサウス)。場面5から始める。決定: 支援を受ける国Bはweb3stateの仕組みを**持たない**(案(b))。金額は**民衆レベル**なので、上限はそのまま(案(3)): たとえば国Aの1万人がそれぞれ月1,000円、合計で月1,000万円を今のルールのまま送る。支援は集約せず、一人一人のアドレスから送る([ADR 0042](../decisions/0042-standing-gifts-from-each-person.md))。国B側には、それに代わる小さな仕組み(オンチェーンのDAOのようなもの)が要る。PoCでは代わりの印で置き、その設計は、web3stateが実装されるまでの橋渡し役となるユーザーの次の取り組み**community network**の起点にする(別プロジェクト)。

**富裕層(2026-12-26に合意): 案(B)。** 資産家の創業者の1年: 土地の売却(同時決済)、国外へのお金(上限と、申告付きの免許を受けた両替業者)、死亡と重い手続きによる相続、公開データからの相続税、そのアドレスが見せるもの。論文の仮説の弱い側を検証する。
