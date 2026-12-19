# Story 02 findings: shopping with item records, a maker finds its loyal customers

**Status:** first run, 2026-12-20. Evidence: [`evidence/story-02-shopping/`](evidence/story-02-shopping/README.md). Scope agreed with the user ([`story-direction.md`](story-direction.md), step 2): whether item codes are recorded is a setting of the till contract; what a company does for its loyal customers is the company's own choice. Like the story 01 findings, this list collects differences and insights for the dialogue; it does not draw conclusions.

Each item is marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration: inferred, not tested). New challenges are sorted into three kinds and compared with today (see [`story-direction.md`](story-direction.md)).

## A. Today's version of the same purchases

| Flow | Today: who stands in between | Who knows what |
|---|---|---|
| Payment | Card issuer, acquirer, international brand, banks (story 01, P12–P13) | The card company: when, where and how much |
| Items | The shop's till (POS) | The shop: what was bought |
| Points | Point-programme operators (shop or common points) | Name, age and address linked to item-level purchase history |
| To makers | ID-POS data sold by retailers or data companies; market-research panels | Makers pay for processed data, seen indirectly and late |
| Reaching customers | Direct mail and apps of the retailer or the point programme; the maker usually cannot reach its own buyers | The intermediary holds the contact details |

## 1. Observed in the run

S1. [O] **Item recording is a setting of the till.** Himawari's till records items; the drugstore's does not. The same address shows 48 Himawari purchases by product (for example Kogane curry roux × 48) and 12 drugstore payments as amounts only (12 × 3,000 yen) (`public_view_sato.md`).
S2. [O] **The maker found its loyal customers from public data alone.** Kogane Foods read the till records, counted its JAN prefix per address, and found 10 buying addresses and 3 loyal ones by its own rule; Sato was first with 12 of 12 months, 76 items, 23,648 yen (`loyal_customers.md`). It needed no data from Himawari, no purchase of ID-POS data, and no names.
S3. [O] **One transaction reached the loyal customers.** The invitation to the 3 addresses was one notice transaction (33,447 gas). Sato's wallet kept it because the sender is a registered corporation and the text matched the hash on the chain (`sato_wallet.json`).
S4. [O] **Loyalty is provable by anyone.** Sato's signed claim verified, the same signature on an altered message was rejected, and anyone recomputing the address's Kogane purchases from the chain gets the same 12 months and 76 items (`loyalty_proof.json`).
S5. [O] **No personal data moved on the chain.** The maker saw addresses only; the sample's delivery address goes to the carrier off-chain (ADR 0028).
S6. [O] **Cost per purchase.** Opening a bill used about 58,000 gas with items and about 53,000 without; paying used about 84,000. A purchase through the till costs about three times a plain transfer (48,580 in story 01), still on the order of a yen on today's low-cost chains (`actions.jsonl`).
S7. [O] **Tax is unaffected.** Each payment is still a transfer from the resident to the registered shop, as in story 01.

## 2. Paradigm shifts [C]

Ordered by impact.

S8. **Purchase data stops being an intermediary's asset.** Today the retailer and the point-programme operator own item-level data and sell it in processed form. Here, where tills record items, the data is a public good at the address level: any maker, large or small, sees the same data at the same time, free (P50).
S9. **Makers and customers meet directly, without personal data.** Today a maker can rarely reach its own buyers; the retailer or the point programme stands between them and holds the contact details. Here the maker reaches the address, and the customer decides whether to answer. Combined with ADR 0028, the maker never needs names to build the relationship.
S10. **Loyalty becomes the customer's own, portable proof.** Today a purchase history stays with each retailer and is lost when the customer changes shops. Here the customer can show "I am a loyal customer of this maker" to anyone, with a signature, across every recording shop.
S11. **What a till records becomes a shop's visible choice, and customers choose shops.** The drugstore chose not to record items, and anyone can see which tills record (the factory's public events). Shops can compete on this: a shop selling sensitive goods may attract customers by not recording; a supermarket may record because makers' benefits attract customers. Customers decide by where they pay.
S12. **The market-research and point industries change.** ID-POS sales and panels lose their scarcity value; their work moves to analysis of public data. Points funded by card fees (story 01, P13) give way to benefits that makers give directly, in any form they choose (samples, discounts, invitations).
S13. **Customers' voice can grow (the user's note).** Loyalty that was a vague feeling (the "Sony believers" of the 1980s–90s) becomes measurable at once. Companies that value their loyal customers can be expected to treat customers better, and customers' voice grows; this may even touch the gap between shareholders, who move companies today, and customers, who may not be shareholders. To be shown in step 2b ([`story-direction.md`](story-direction.md)).

## 3. New challenges, in three kinds

**(1) Premises chosen by this project**
- At a recording till, item-level purchases are public at the address level and cannot be withdrawn (ADR 0039). *Today:* point programmes link items to names and addresses inside companies, which leak (ADR 0028).

**(2) Design tasks with known patterns** ("next things to build")
- **Cost:** a bill is two transactions. The shop can sign the bill off-chain and the customer can pay it in one transaction (typed signatures, EIP-712), bringing a purchase near one transfer.
- **Choice within a shop:** the factory allows one till per shop. A shop that wants to offer both (recorded and not) needs two tills, or a till with a per-bill choice.
- **Refunds:** the refund contract (story 01, P49) can cite the bill, linking a return to the recorded items.
- **Notices:** anyone can post; wallets filter by registered senders and by the customer's own rules.
- **Delivery:** the carrier's one-time order code (ADR 0032, R5.4) keeps the maker from learning the address.

**(3) Genuinely open risks**
- **Inference from ordinary goods.** Even at a food shop, items can suggest diet, religion, allergies or family size. *Today:* the same inferences are made from point-card data, out of the customer's sight.
- **Competitors see a maker's loyal customers too** (P50), and can target them. *Today:* competitors buy the same ID-POS data.
- **Price discrimination by address history** without knowing the person (P50; ADR 0039 targets those who know the link). Not run here.
- **How customers handle addresses changes the picture.** One person with several addresses splits their history; a family sharing one address merges theirs. This affects every analysis of public data, not only loyalty.

## 4. Not covered by this run

- Step 2b: customers' voice and shareholders (overlap of shareholders and customers; a poll for proven customers).
- The one-transaction bill, refunds citing bills, and the per-bill choice.
- Price discrimination by address history.
- Loyalty across several shops and makers; shops that sell under their own brands.

---

# ストーリー02の気づき: 品目を記録する買い物と、ロイヤルカスタマーを見つけるメーカー(日本語)

**ステータス:** 最初の実行、2026-12-20。エビデンス: [`evidence/story-02-shopping/`](evidence/story-02-shopping/README.md)。範囲はユーザーと合意した([`story-direction.md`](story-direction.md)、第2段階): 品目を記録するかはレジのコントラクトの設定で決まる。ロイヤルカスタマーに何をするかは企業が考えること。ストーリー01の気づきと同じく、対話のために違いと気づきを集めたもので、結論は出さない。

各項目には、**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(推論で、検証していないもの)の印を付ける。新たに発生する課題は3種類に分け、今の仕組みと比べる([`story-direction.md`](story-direction.md)を参照)。

## A. 今の社会で同じ買い物をすると

| 流れ | 今: 間に入る者 | 誰が何を知るか |
|---|---|---|
| 支払い | カード会社、加盟店側のカード会社、国際ブランド、銀行(ストーリー01、P12〜P13) | カード会社: いつ、どこで、いくら |
| 品目 | 店のレジ(POS) | 店: 何を買ったか |
| ポイント | ポイントの運営会社(店のポイントや共通ポイント) | 名前、年齢、住所と、品目ごとの購買履歴が結びつく |
| メーカーへ | 小売やデータ会社が売るID-POSデータ、市場調査のパネル | メーカーはお金を払い、加工されたデータを間接的に、遅れて見る |
| 客に届く手段 | 小売やポイントの運営会社のダイレクトメールやアプリ。メーカーはふつう、自社の商品を買った人に届けられない | 連絡先は仲介者が持つ |

## 1. 実行で観察したこと

S1. [観察] **品目を記録するかは、レジの設定で決まる。** ひまわりのレジは品目を記録し、ドラッグストアのレジは記録しない。同じアドレスで、ひまわりでの48回の購入は商品ごとに見え(例: こがねカレールウ×48)、ドラッグストアでの12回は金額だけが見える(3,000円×12)(`public_view_sato.md`)。
S2. [観察] **メーカーは公開データだけでロイヤルカスタマーを見つけた。** こがね食品はレジの記録を読み、アドレスごとに自社のJANコードの先頭番号を数え、買ったアドレス10と、自社のルールでのロイヤルカスタマー3を見つけた。1位は佐藤さんで、12か月中12か月、76個、23,648円(`loyal_customers.md`)。ひまわりからのデータも、ID-POSデータの購入も、名前も要らなかった。
S3. [観察] **1回の取引でロイヤルカスタマーに届いた。** 3つのアドレスへの案内は、1回の取引だった(33,447ガス)。佐藤さんのウォレットは、送り主が登録法人で、本文がチェーン上のハッシュと一致したので、これを表示した(`sato_wallet.json`)。
S4. [観察] **ロイヤルであることは誰でも確かめられる。** 佐藤さんの署名付きの主張は有効で、同じ署名を書き換えたメッセージに使うと拒否された。誰がチェーンからこのアドレスのこがね食品の購入を計算し直しても、同じ12か月、76個になる(`loyalty_proof.json`)。
S5. [観察] **チェーン上を個人情報は動かなかった。** メーカーが見たのはアドレスだけ。サンプルの送り先の住所は、チェーンの外で配送業者に渡す(ADR 0028)。
S6. [観察] **1回の買い物の費用。** 請求を出すのに品目ありで約58,000ガス、品目なしで約53,000ガス、支払いに約84,000ガスを使った。レジを通した買い物は、ただの送金(ストーリー01で48,580)の約3倍だが、今の手数料の安いチェーンなら1円程度の桁にとどまる(`actions.jsonl`)。
S7. [観察] **税には影響しない。** 支払いは、ストーリー01と同じく、住民から登録された店への送金のままである。

## 2. パラダイムシフト [考察]

影響の大きい順に並べる。

S8. **購買データが、仲介者の資産でなくなる。** 今は、小売とポイントの運営会社が品目ごとのデータを持ち、加工して売っている。ここでは、品目を記録するレジがある限り、データはアドレス単位の公共財になる。大きなメーカーも小さなメーカーも、同じデータを同時に、無料で見られる(P50)。
S9. **メーカーと客が、個人情報なしに直接出会う。** 今、メーカーが自社の商品を買った人に届くことはまれで、間に小売やポイントの運営会社が立ち、連絡先を持っている。ここでは、メーカーはアドレスに届き、応じるかどうかは客が決める。ADR 0028と合わせると、メーカーは関係を作るのに名前を必要としない。
S10. **ロイヤルであることが、客自身の持ち運べる証明になる。** 今、購買履歴は小売ごとに残り、店を変えれば失われる。ここでは、客は「自分はこのメーカーのロイヤルカスタマーだ」と、記録するすべての店をまたいで、署名で誰にでも示せる。
S11. **レジが何を記録するかが店の見える選択になり、客が店を選ぶ。** ドラッグストアは品目を記録しないことを選び、どのレジが記録するかは誰でも分かる(工場の公開イベント)。店はこの点で競える: 機微な商品を売る店は記録しないことで客を集め、スーパーはメーカーの特典が客を呼ぶので記録する、ということがありうる。客はどこで払うかで決める。
S12. **市場調査とポイントの業界が変わる。** ID-POSデータの販売やパネルは希少性の価値を失い、仕事は公開データの分析に移る。カードの手数料で賄われていたポイント(ストーリー01、P13)に代わり、メーカーが直接、自分で選んだ形(サンプル、値引き、招待)で特典を出すようになる。
S13. **顧客の声が大きくなりうる(ユーザーの備考)。** 漠然とした感覚だった愛着(1980〜90年代の「ソニー信者」)が、即座に測れるものになる。ロイヤルカスタマーを大切にする企業は顧客をもっと大切にすると予想され、顧客の声が大きくなる。これは、今企業を動かしている株主と、株主とは限らない顧客の間のずれにまで及ぶかもしれない。段階2bで示す([`story-direction.md`](story-direction.md))。

## 3. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- 記録するレジでは、品目ごとの購入がアドレス単位で公開され、取り消せない(ADR 0039)。*今は:* ポイントの仕組みが企業の中で品目を名前と住所に結びつけ、それが漏れる(ADR 0028)。

**(2) 既知のやり方がある設計の課題**(「次に作るもの」)
- **費用:** 請求は2回の取引になる。店がチェーンの外で請求に署名し、客が1回の取引で払う形(型付きの署名、EIP-712)にすれば、1回の買い物を送金1回に近づけられる。
- **店の中での選択:** 工場は1つの店に1つのレジしか認めない。記録するものとしないものの両方を用意したい店には、レジを2つにするか、請求ごとに選べるレジが要る。
- **返品:** 返品用のコントラクト(ストーリー01、P49)が請求を示せば、返品と記録された品目を結びつけられる。
- **案内:** 誰でも出せる。ウォレットが、登録された送り主かどうかと、客自身のルールで絞り込む。
- **配送:** 配送業者の1回限りの注文コード(ADR 0032、R5.4)を使えば、メーカーは住所を知らずに済む。

**(3) 本当に開かれたリスク**
- **ふつうの商品からの推測。** 食品の店でも、品目から食生活、宗教、アレルギー、家族の人数が推測されうる。*今は:* 同じ推測が、客の見えないところでポイントカードのデータから行われている。
- **競合も、メーカーのロイヤルカスタマーを見られる**(P50)。そして狙える。*今は:* 競合も同じID-POSデータを買っている。
- **相手が誰かを知らないままの、アドレスの履歴による価格の差別**(P50。ADR 0039は紐付きを知る者を対象にする)。今回は実行していない。
- **客のアドレスの使い方で、見え方が変わる。** 1人が複数のアドレスを使えば履歴は分かれ、家族が1つのアドレスを共有すれば履歴はまとまる。これは、ロイヤルカスタマーに限らず、公開データのあらゆる分析に関わる。

## 4. 今回の範囲外

- 段階2b: 顧客の声と株主(株主と顧客の重なり、購入実績を証明した客の投票)。
- 1回の取引で済む請求、請求を示す返品、請求ごとの選択。
- アドレスの履歴による価格の差別。
- 複数の店やメーカーをまたぐロイヤルカスタマー、自社ブランドの商品を売る店。
