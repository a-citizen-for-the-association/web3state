# 0037. Programmable legal tender: a closed list of rules the digital yen may carry, a higher procedure to change it, and the remaining risk stated in the paper

**Date:** 2026-12-13
**Status:** Accepted for now. The user accepts the direction "at this stage" and expects to revisit it. **The two `RegisteredJPY` code fixes were made the same day** (no admin or roles; the issuer burns only its own holding; the migrator is fixed at deployment). Follows [ADR 0033](0033-digital-yen-two-tier-cbdc.md) (the digital yen), [ADR 0034](0034-layered-chain-premise.md) (chain premise) and [ADR 0036](0036-no-yen-cash.md) (no yen cash). In this project, "CBDC" means the two-tier model ([glossary](../glossary.md)).

## Context

Item 6 of the non-bank mechanisms changed by the CBDC is the common critique of programmable legal tender. It has four parts:
1. **surveillance:** the state can see every payment;
2. **control:** uses or expiry can be built into the money itself;
3. **no exit:** with yen cash abolished ([ADR 0036](0036-no-yen-cash.md)), no unrecorded means remains;
4. **future governments:** a later government can rewrite the rules.

Claude's analysis: web3state answers (1) with mutual transparency (the state's spending and VIPs' assets are public too) and (2) with few rules, but had no answer to (4), because the digital yen's upgrade keys and process were undecided ([ADR 0034](0034-layered-chain-premise.md) backlog). Options: (a) accept the critique and argue the trade-off; (b) design limits; (c) both. Claude recommended (c).

**The user chose (c)** (2026-12-13) and gave their view: all four are matters of choice.
- **Surveillance:** not only the state watches; the people can also watch the state's actions that are invisible today. The upside is large.
- **Control:** a choice. It can fix a weakness of today's benefits, which are handed out with no follow-up and may have weak effects.
- **No exit:** it is not clear that one is needed. The people's exit is also the exit of criminals and of those in power.
- **Future governments:** the state need not hold broad powers over the CBDC. A design where changes need, for example, two thirds of a referendum is quite possible, so stressing this risk is a layperson's critique. The user is also concerned that governments today can change major policy without public debate; a chain-based lock could do better than today.

Claude's response, recorded for the paper:
- **Future governments: the critique cannot be dismissed as a layperson's.** A contract locked behind a referendum binds the contract, not the law. Legal tender is defined by law: a government can declare a new token to be the digital yen and order banks and exchangers to switch, bypassing the locked contract. The voter roll is the state's residency registry, and the national layer's upgrade keys and the upper governance of an L2 or parachain ([ADR 0034](0034-layered-chain-premise.md)) are further paths. The honest claim is therefore not "the rules cannot be changed" but **"they cannot be changed silently: every change is public, slow and visible as a migration"**. That is still a large step beyond today. The paper should state the concern about governments in general terms, not by naming a particular cabinet, so that its assessment does not split along reviewers' politics.
- **Control: "unconditional benefits are ineffective" is contested.** Research on cash transfers mostly finds that they do not raise spending on alcohol and tobacco (for example, Evans and Popova's 2017 meta-analysis), and restrictions create resale markets, as US food stamps did. The effect of restrictions is a hypothesis to test, not a premise. Restrictions can still be offered as a choice, **on a separate benefit token (a voucher), not on legal tender**, so the digital yen stays the same money for everyone.
- **No exit: web3state keeps exits.** Holding other crypto-assets ([ADR 0034](0034-layered-chain-premise.md)) and foreign currency is allowed. The exit moved from yen cash to other assets; as the user notes, criminals can use it too, as they use cash today.
- **Surveillance:** agreed. The visibility is symmetric but the capacity to analyse it is not (the state has staff and data). This is closed by fostering NGOs and journalists who analyse public data, not by the design.

While writing this ADR, Claude found two corrections to its own proposal:
- Claude had proposed "freezing and seizure by court order" for the list. [ADR 0018](0018-judiciary-model.md) already decided that the court has no role in the money: seizure is ordered and carried out off-chain. It is left out.
- The provisional contract `RegisteredJPY` holds powers the list does not allow: the issuer can burn from **any** address, and the admin role (the issuer) can grant the migrator role, which moves funds from any address, to anyone. These are exactly the paths critique (4) fears. They are recorded as code fixes.

## Decision

**The closed list: the only rules the digital yen contract may carry.**

| Rule | Source |
|---|---|
| The Bank of Japan issues to banks, and redeems (burns) only from a bank's own holding at that bank's request | [ADR 0033](0033-digital-yen-two-tier-cbdc.md) |
| The cumulative cap on sending from registered to unregistered addresses (zero for VIPs); banks and licensed exchangers exempt | [ADR 0031](0031-registered-address-transfer-rule.md) |
| Suspension of an address whose registration ended, and the successor migration through the heavy or light path (the heavy path signed by the municipality and the court) | [ADR 0031](0031-registered-address-transfer-rule.md) |

**Not in the money:**
- restrictions on use, expiry, negative interest on holdings, and holding caps (the capped case is only a comparison run, [ADR 0033](0033-digital-yen-two-tier-cbdc.md));
- freezing or seizing an individual's funds ([ADR 0018](0018-judiciary-model.md): seizure is off-chain);
- any power for the state to pull funds from a wallet. Tax and premium auto-payment (findings P16 (c)) and a guardian's operation ([ADR 0036](0036-no-yen-cash.md)) are done by the wallet with the holder's or the court's authority, not by the token.

Benefits with restrictions on use, if a benefit scheme chooses them, are paid in a **separate voucher token**, not in digital yen.

**Changing the rules: two levels.**
- **Values** (cap amounts, the period): by a law, then a public timelock (for example six months) before they take effect.
- **The list itself:** requires a referendum. The threshold is open: two thirds of a referendum (the user's example), or the constitutional-amendment form (two thirds of both houses to propose, then a majority in a referendum).

**The paper states the remaining risk** (option (a)): the lock makes changes visible and slow, not impossible; legal tender can be redesignated by law; the registry and upgrade keys sit with the state or the chain's upper governance.

## Consequences

- Critique (4) gets a design answer, and the four critiques are framed in the paper as trade-offs the state chooses, with this project's choices stated.
- **Code fixes for `RegisteredJPY`** (backlog): burn only from a bank's own holding at its request; no admin able to grant roles outside the change procedure; the migrator role fixed to the successor-migration contract.
- **Open points** (backlog): the referendum threshold; who holds the national layer's upgrade keys and how the timelock is enforced (joins the [ADR 0034](0034-layered-chain-premise.md) item); the design of the voucher token for restricted benefits (with [benefits](0025-benefits-model.md)).
- **To verify before the paper:** the cash-transfer evidence (Evans and Popova 2017, and later work) and the food-stamp resale evidence.

---

# 0037. プログラムされた法定通貨: デジタル円にかけてよいルールの閉じた一覧、それを変える上位の手続き、残る危険を論文に明記する(日本語)

**日付:** 2026-12-13
**ステータス:** ひとまずAccepted。ユーザーはこの方向を「今の段階では良い」として受け入れ、後で見直すことを想定している。**`RegisteredJPY`のコードの2つの修正は同日に実施した**(管理者も役割もなし。発行者は自分の保有分だけを焼却する。移転の役割はデプロイ時に固定)。[ADR 0033](0033-digital-yen-two-tier-cbdc.md)(デジタル円)、[ADR 0034](0034-layered-chain-premise.md)(チェーンの前提)、[ADR 0036](0036-no-yen-cash.md)(円の現金なし)に続く。このプロジェクトで「CBDC」は二層構造のものを指す([用語集](../glossary.md))。

## 背景

CBDCで変わる銀行以外の仕組みの6番目は、プログラムされた法定通貨へのよくある批判である。4つの部分からなる:
1. **監視:** 国がすべての支払いを見られる。
2. **制御:** 使い道や期限をお金そのものに組み込める。
3. **逃げ道がない:** 円の現金を廃止したので([ADR 0036](0036-no-yen-cash.md))、記録に残らない手段がもうない。
4. **将来の政府:** 後の政府がルールを書き換えられる。

Claudeの分析: web3stateは、(1)には相互の透明性(国の支出や要人の資産も公開される)で、(2)には少ないルールで答えられるが、(4)には答えがなかった。デジタル円の更新の鍵と手続きが未決だったからである([ADR 0034](0034-layered-chain-premise.md)のBACKLOG)。選択肢は、(a) 批判を受け入れて引き換えを論じる、(b) 設計で歯止めをかける、(c) 両方。Claudeは(c)を勧めた。

**ユーザーは(c)を選び**(2026-12-13)、4つとも選択の問題だという意見を述べた:
- **監視:** 国だけが監視するのではない。今は見えない国の動きを、民衆も監視できる。良い面が大きい。
- **制御:** 選択の問題。今の給付は、配ったらそれきりで効果が薄いことがあり、その欠点を改善できる。
- **逃げ道がない:** 必要かどうか分からない。民衆の逃げ道は、悪人や権力者の逃げ道でもある。
- **将来の政府:** CBDCについて国に大きな権限を持たせる必要はない。例えば国民投票の2/3の賛成がないと変えられない設計は十分に可能で、この危険をことさらに強調するのは素人の指摘である。ユーザーは、今の政府が国民の議論を経ずに重要な方針を変えうることにも懸念を持っており、チェーンによる歯止めは今より良くできる余地がある。

論文のために記録するClaudeの応答:
- **将来の政府: 素人の指摘として退けることはできない。** 国民投票で錠をかけたコントラクトが縛るのはコントラクトであり、法律ではない。法定通貨は法律で定まる。政府は新しいトークンをデジタル円と定め、銀行と両替業者に乗り換えを命じれば、錠のかかったコントラクトを迂回できる。投票の名簿は国の住民登録であり、国の層の更新の鍵や、L2やパラチェーンの上位のガバナンス([ADR 0034](0034-layered-chain-premise.md))も別の経路になる。したがって正直に主張できるのは「ルールは変えられない」ではなく、**「黙っては変えられない。変更はすべて公開され、時間がかかり、乗り換えとして誰にでも見える」**ことである。それでも今より大きな前進である。政府への懸念は、特定の内閣の名前を挙げずに一般的な形で論文に書く。査読者の政治的な立場で評価が割れないようにするためである。
- **制御: 「使い道を縛らない給付は効果が薄い」は争いのある主張である。** 現金給付の研究の多くは、酒やたばこへの支出が増えないことを示している(例: Evans and Popovaの2017年のメタ分析)。使い道を縛ると、米国のフードスタンプのように換金の市場が生まれる。制限の効果は前提ではなく、検証する仮説である。それでも制限は選択肢として用意できる。**法定通貨ではなく、給付専用の別のトークン(引換券)に**かければ、デジタル円は誰にとっても同じお金のままである。
- **逃げ道: web3stateにも逃げ道は残る。** 別の暗号資産([ADR 0034](0034-layered-chain-premise.md))や外貨は持てる。逃げ道は円の現金から他の資産に移った。ユーザーの指摘どおり、今の現金と同じく悪人も使える。
- **監視:** 同意する。見える範囲は対称だが、分析する力(人員とデータ)は対称でない。これは設計ではなく、公開データを分析するNPOや報道機関を育てることで埋める。

このADRを書く途中で、Claudeは自分の提案に2つの訂正を見つけた:
- Claudeは一覧に「裁判所の命令による凍結と差し押さえ」を入れることを提案した。しかし[ADR 0018](0018-judiciary-model.md)で、お金に裁判所の役割を持たせず、差し押さえはチェーンの外で命じて実行すると決めている。一覧から外す。
- 仮のコントラクト`RegisteredJPY`は、一覧が認めない権限を持っている: 発行者は**どのアドレスからでも**焼却でき、管理者の役割(発行者)は、どのアドレスからでも資金を動かせる移転の役割を、誰にでも与えられる。これはまさに批判(4)が恐れる経路である。コードの修正として記録する。

## 決定

**閉じた一覧: デジタル円のコントラクトにかけてよいルールはこれだけとする。**

| ルール | 出典 |
|---|---|
| 日本銀行は銀行に発行し、償還(焼却)は銀行の求めに応じてその銀行自身の保有分からだけ行う | [ADR 0033](0033-digital-yen-two-tier-cbdc.md) |
| 登録済みのアドレスから未登録のアドレスへの送金の累計上限(要人は0)。銀行と免許を受けた両替業者は例外 | [ADR 0031](0031-registered-address-transfer-rule.md) |
| 登録が終わったアドレスの停止と、重い経路か軽い経路による後継者への移転(重い経路は市区町村と裁判所が署名) | [ADR 0031](0031-registered-address-transfer-rule.md) |

**お金にはかけないもの:**
- 使い道の制限、有効期限、保有額へのマイナス金利、保有上限(上限ありは比較用の実行だけ、[ADR 0033](0033-digital-yen-two-tier-cbdc.md))
- 個人の資金の凍結や差し押さえ([ADR 0018](0018-judiciary-model.md): 差し押さえはチェーンの外)
- 国がウォレットから資金を引き出す権限。税と保険料の自動払い(気づきP16 (c))と後見人の操作([ADR 0036](0036-no-yen-cash.md))は、トークンではなく、持ち主か裁判所の権限に基づいてウォレットが行う。

使い道を縛る給付は、給付の制度がそれを選ぶ場合、デジタル円ではなく**別の引換券のトークン**で払う。

**ルールの変更: 2つの段階。**
- **値**(上限額、期間): 法律の成立の後、公開のタイムロック(例: 6か月)を経て反映する。
- **一覧そのもの:** 国民投票を必要とする。賛成の基準は未決: 国民投票の2/3(ユーザーの例)か、憲法改正の形(両院の2/3で発議し、国民投票の過半数)。

**論文に残る危険を明記する**(選択肢(a)): 錠は変更を見えるようにし、遅くするが、不可能にはしない。法定通貨は法律で定め直せる。登録簿と更新の鍵は、国かチェーンの上位のガバナンスにある。

## 結果

- 批判(4)に設計の答えができ、4つの批判は、国が選ぶ引き換えとして、このプロジェクトの選択とともに論文に示される。
- **`RegisteredJPY`のコードの修正**(BACKLOG): 焼却は銀行の求めに応じてその銀行自身の保有分からだけ。変更の手続きの外で役割を与えられる管理者を置かない。移転の役割は後継者の移転のコントラクトに固定する。
- **未決の点**(BACKLOG): 国民投票の基準。国の層の更新の鍵を誰が持ち、タイムロックをどう強制するか([ADR 0034](0034-layered-chain-premise.md)の項目とつながる)。使い道を縛る給付の引換券のトークンの設計([各種手当](0025-benefits-model.md)とともに)。
- **論文の前に確かめること:** 現金給付の研究(Evans and Popova 2017とその後の研究)と、フードスタンプの換金の研究。
