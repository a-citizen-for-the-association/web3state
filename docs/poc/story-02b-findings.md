# Story 02b findings: a maker and its long-time users — a relationship that cannot exist today

**Status:** first run, 2026-12-23. Evidence: [`evidence/story-02b-customer-relationship/`](evidence/story-02b-customer-relationship/README.md). Storyline set by the user the same day ([`story-direction.md`](story-direction.md), step 2b). Builds on story 02 ([`story-02-findings.md`](story-02-findings.md)). Items are marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration, not tested).

## The claim

Sato shops at a supermarket and a convenience store. Sato chooses products by their own standards, for example natural ingredients, a company that does not take too much profit, or serious climate action, and so keeps buying the same company's products.

- **Today** the company cannot notice that such a person exists, and Sato cannot prove that they buy this way.
- **In web3state** both become possible. The company can approach people with this buying behaviour, to ask for advice or to have a new product's sample evaluated. The buyer can show that they are a long-time user of the company's products.
- **When this is normal**, it may bring a relationship between companies and users that cannot exist today.

**Premises:** payments are made in a CBDC on a blockchain as a matter of course, and there are applications that pay with item codes recorded (in this PoC, a till contract set to record items; story 02, S1).

Sato's reason for choosing stays Sato's own. It is not on the chain and does not need to be: what the company sees, and what Sato proves, is the buying.

## A. Today's version

| Step | Today | Who can do it |
|---|---|---|
| Notice the person who keeps buying | A retailer's point programme sees repeat buying at its own shops; a maker sees processed ID-POS data, without a way to reach the person | No maker can find its own long-time users across shops |
| Ask them for advice or a sample evaluation | Makers recruit monitors through sampling and research companies; whether a monitor really uses the product is self-reported | The intermediary chooses the people |
| Know the voice comes from real users | Reviews cannot be checked against purchases, except inside one platform's own "verified purchase" mark; stealth marketing became regulated in Japan in October 2023 | Nobody outside the platform |
| Show "I am a long-time user" | Not possible beyond one shop's membership status | — |

## 1. Observed in the run

B1. [O] **The maker found its long-time users across two shops from public data alone.** Sato bought Kogane products in 12 of 12 months: 76 items at Himawari Supermarket and 24 cup soups at the convenience store, 100 items and 27,680 yen in all. The maker's count reads every recording till, so the two shops add up without either shop sharing data (`loyal_customers.md`, `relationship_sato.md`).
B2. [O] **The maker reached them and asked for their advice.** One notice to the 3 addresses asked them to evaluate a new product's sample before launch (33,483 gas). Each wallet checked that the sender is a registered corporation and that the text matches the hash on the chain (`request.json`, `sato_wallet.json`).
B3. [O] **The maker knows the voice comes from its long-time users.** Four signed evaluations came back: three from the invited addresses (11–12 months of purchases each) and one, unasked, from an address with no Kogane purchase on record. All signatures are valid; the maker told them apart by recomputing purchases from the chain, not by trusting anyone (`feedback_review.md`).
B4. [O] **The maker answered back, on the record.** A second notice (33,471 gas) told the evaluators what it heard (average 4.00 from verified long-time users) and what it changes before launch: less vinegar, the yuzu's origin on the label, a smaller bottle. These three changes answer the three users' comments (`answer.json`).
B5. [O] **Sato can show the whole relationship to anyone.** Sato's signed claim of being a long-time user verifies, an altered claim is rejected, and the purchases recomputed by anyone match. The relationship of Sato's address — buying, the request, Sato's answer, the maker's answer — reads from public data and Sato's own signatures (`relationship_proof.json`, `relationship_sato.md`).
B6. [O] **Nothing new had to be built on the chain.** Story 02's till and notice board were enough; finding, checking and answering are off-chain work on public data. Sato's reason for choosing and the delivery address never touched the chain.

## 2. What this makes possible [C]

B7. **The relationship moves from "a market" to "these people".** Today a maker meets its users as sales figures and panels chosen by intermediaries. Here it meets the actual addresses that have chosen it month after month, at every shop, and can talk to them directly. Users with standards of their own become visible to the companies they choose, without giving up their names.
B8. **A user's voice carries proof of being a user.** Today a company cannot tell a real user's opinion from a stranger's or a paid one. Here every opinion can come with its sender's purchase record, checked by the company itself. The company decides how to weigh it; the point is that it can know.
B9. **Standing becomes the user's own.** Being a long-time user is today a status inside one shop's programme. Here it is a fact anyone can check, carried by the user across shops and makers, and shown only when the user chooses.
B10. **The relationship is two-way and on the record.** The company's request and its answer are public notices; what it promised (a new bottle size, a label) will show up in future till records as new item codes. Users, and anyone else, can see whether a company listens to its users. Companies can then compete on how they treat the people who choose them.
B11. **This may reach how companies are steered.** If the users who keep a company alive are visible and can speak with proof, their voice gains weight beside that of shareholders, who are not necessarily users (the user's note; [`story-direction.md`](story-direction.md)). Not run here; kept in the backlog.

## 3. New challenges, in three kinds

**(1) Premises chosen by this project**
- The relationship rests on public, item-level records at recording tills (story 02, ADR 0039). *Today:* the same purchase history is held by point programmes, linked to names.

**(2) Design tasks with known patterns**
- **Where feedback goes:** here it is signed and sent off-chain to the maker; a user who wants it public can post it. Either is an application choice.
- **Crediting evaluators:** the maker offers to credit evaluators by address on the product page, with their agreement; a signed consent is enough.

**(3) Genuinely open risks**
- **Buying looks the same whatever the reason.** A long purchase record shows a user, not a sincere one; someone could buy to be invited. The company sees records and decides what to trust. *Today:* monitors are chosen on self-reported use.

## 4. Not covered by this run

- Customers' voice and shareholders (overlap of shareholders and users; B11).
- Several makers approaching the same user; a user choosing which makers may reach them.
- Following up after launch: checking in the till records that the promised changes shipped.

---

# ストーリー02bの気づき: メーカーと長く使ってくれる人たち — 今は存在し得ない関係(日本語)

**ステータス:** 最初の実行、2026-12-23。エビデンス: [`evidence/story-02b-customer-relationship/`](evidence/story-02b-customer-relationship/README.md)。筋書きは同日にユーザーが決めた([`story-direction.md`](story-direction.md)、段階2b)。ストーリー02([`story-02-findings.md`](story-02-findings.md))の上に組み立てている。各項目には**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(検証していないもの)の印を付ける。

## 主張

佐藤さんは、スーパーとコンビニで買い物をする。佐藤さんは、自分の基準で製品を選ぶ。たとえば天然素材を使っている、企業が利益を取りすぎていない、気候変動対策をきちんとやっている、といった点で選び、そのため毎回同じ企業の製品を買う。

- **今は**、企業はそのような人がいることに気づけない。佐藤さんも、自分がそういう買い方をする人間だと証明できない。
- **web3stateでは**、どちらもできる。企業は、そうした購買行動を持つ人にアプローチできる(意見を求める、新商品のサンプルを評価してもらう)。購買者も、自分がその企業の製品を愛用していることを示せる。
- **これが当たり前になると**、今は存在し得ない企業とユーザーの関係が出現する可能性がある。

**前提:** ブロックチェーン上のCBDCで支払うのが当たり前の世界であること。品番を記録して支払えるアプリケーションがあること(このPoCでは、品目を記録する設定のレジのコントラクト。ストーリー02、S1)。

佐藤さんが選ぶ理由は、佐藤さん自身のものである。チェーンには載らないし、載る必要もない。企業が見るもの、佐藤さんが証明するものは、買ってきたという事実である。

## A. 今の社会では

| 段階 | 今 | 誰ができるか |
|---|---|---|
| 買い続ける人に気づく | 小売のポイントの仕組みは、自社の店での繰り返しの購入を見る。メーカーは加工されたID-POSデータを見るが、その人に届く手段はない | どのメーカーも、店をまたいで自社の製品を長く使う人を見つけられない |
| その人に意見やサンプルの評価を頼む | メーカーは、サンプリングや調査の会社を通じてモニターを集める。モニターが本当にその製品を使っているかは自己申告 | 仲介者が人を選ぶ |
| 声が本当の利用者のものか知る | レビューは購入と照らし合わせられない。例外は1つのプラットフォームの中の「購入済み」表示だけ。日本ではステルスマーケティングが2023年10月から規制されている | プラットフォームの外では誰も |
| 「自分は長く使っている」と示す | 1つの店の会員ランクを超えては、できない | — |

## 1. 実行で観察したこと

B1. [観察] **メーカーは公開データだけで、2つの店をまたいで、長く使ってくれる人を見つけた。** 佐藤さんは12か月中12か月こがね食品の製品を買った。ひまわりスーパーで76個、コンビニでカップスープを24個、合わせて100個、27,680円。メーカーの集計は品目を記録するすべてのレジを読むので、どちらの店もデータを渡さずに、2つの店の分が合わさる(`loyal_customers.md`、`relationship_sato.md`)。
B2. [観察] **メーカーはその人たちに届き、意見を求めた。** 3つのアドレスへの1回の案内で、発売前の新商品のサンプルの評価を頼んだ(33,483ガス)。それぞれのウォレットは、送り主が登録法人であることと、本文がチェーン上のハッシュと一致することを確かめた(`request.json`、`sato_wallet.json`)。
B3. [観察] **メーカーは、その声が長く使ってくれる人のものだと分かる。** 署名付きの評価が4件届いた。3件は案内したアドレスから(それぞれ11〜12か月の購入あり)、1件は頼んでいないのに、こがね食品の購入の記録がないアドレスから届いた。署名はすべて有効。メーカーは誰かを信用するのではなく、チェーンから購入を計算し直して見分けた(`feedback_review.md`)。
B4. [観察] **メーカーは記録の残る形で答えを返した。** 2回目の案内(33,471ガス)で、評価した人たちに、聞いたこと(長く使ってくれる人の確かな評価の平均4.00)と、発売前に変えること(酢を減らす、柚子の産地をラベルに書く、小さい瓶を出す)を伝えた。この3つの変更は、3人の利用者の意見に応えたものである(`answer.json`)。
B5. [観察] **佐藤さんは、関係の全体を誰にでも示せる。** 長く使っているという佐藤さんの署名付きの主張は有効で、書き換えた主張は拒否され、誰が購入を計算し直しても一致する。佐藤さんのアドレスとメーカーの関係(購入、依頼、佐藤さんの答え、メーカーの答え)は、公開データと佐藤さん自身の署名から読める(`relationship_proof.json`、`relationship_sato.md`)。
B6. [観察] **チェーン上に新しく作るものはなかった。** ストーリー02のレジと掲示板で足りた。見つける、確かめる、答えるのは、公開データを使うチェーンの外の作業である。佐藤さんが選ぶ理由も、送り先の住所も、チェーンには一度も載らなかった。

## 2. これで可能になること [考察]

B7. **関係が「市場」から「この人たち」に変わる。** 今、メーカーが利用者に出会うのは、売上の数字や、仲介者が選んだパネルとしてである。ここでは、毎月、どの店でも自社を選んでくれたアドレスそのものに出会い、直接話せる。自分の基準を持つ利用者が、名前を明かさないまま、自分が選んだ企業に見えるようになる。
B8. **利用者の声が、利用者である証明を伴う。** 今、企業は本当の利用者の意見と、見知らぬ人やお金をもらった人の意見を区別できない。ここでは、どの意見にも送り主の購入の記録を添えられ、企業自身が確かめられる。どう重みを付けるかは企業が決める。大事なのは、知ることができる点である。
B9. **立場が利用者自身のものになる。** 長く使っていることは、今は1つの店の仕組みの中の会員ランクにすぎない。ここでは、誰でも確かめられる事実になり、利用者が店やメーカーをまたいで持ち運び、自分が選んだときだけ示す。
B10. **関係が双方向になり、記録に残る。** 企業の依頼も答えも公開の案内である。約束したこと(新しい瓶のサイズ、ラベル)は、今後のレジの記録に新しい品目コードとして現れる。利用者も、ほかの誰でも、企業が利用者の声を聞いているかを見られる。そうなれば、企業は自社を選んでくれる人をどう大切にするかで競うようになる。
B11. **企業の舵取りにまで及ぶかもしれない。** 企業を支え続ける利用者が見え、証明付きで話せるなら、その声は、利用者とは限らない株主の声と並ぶ重みを持ちうる(ユーザーの備考。[`story-direction.md`](story-direction.md))。今回は実行しておらず、BACKLOGに残す。

## 3. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- この関係は、品目を記録するレジでの、品目ごとの公開の記録の上に成り立つ(ストーリー02、ADR 0039)。*今は:* 同じ購買履歴を、ポイントの仕組みが名前と結びつけて持っている。

**(2) 既知のやり方がある設計の課題**
- **意見の送り先:** ここでは署名してチェーンの外でメーカーに送った。公開したい利用者は掲示板に出せる。どちらもアプリケーションの選択である。
- **評価した人の紹介:** メーカーは、同意があれば評価した人を製品のページでアドレスにより紹介すると申し出た。署名付きの同意で足りる。

**(3) 本当に開かれたリスク**
- **どんな理由でも、買った記録は同じに見える。** 長い購入の記録が示すのは利用者であることで、誠実さではない。招待されるために買う人もありうる。企業は記録を見て、何を信じるかを決める。*今は:* モニターは自己申告の利用状況で選ばれている。

## 4. 今回の範囲外

- 顧客の声と株主(株主と利用者の重なり。B11)。
- 複数のメーカーが同じ利用者にアプローチすること。利用者が、どのメーカーなら届いてよいかを選ぶこと。
- 発売後の確認: 約束した変更が出荷されたかを、レジの記録で確かめること。
