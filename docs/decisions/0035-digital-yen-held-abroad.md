# 0035. Digital yen held at unregistered addresses (including abroad): no holding cap; a declaration threshold at the exchange gate; public monitoring of the total

**Date:** 2026-12-12
**Status:** Accepted. Extends [ADR 0031](0031-registered-address-transfer-rule.md)'s exchange rule. Follows [ADR 0033](0033-digital-yen-two-tier-cbdc.md) (the digital yen) and [ADR 0034](0034-layered-chain-premise.md) (chain premise). In this project, "CBDC" means the two-tier model ([glossary](../glossary.md)).

## Context

Once the money is the Bank of Japan's own liability, anyone abroad who obtains digital yen holds central bank money. Today's cash is already like this: anyone in the world may hold yen banknotes without limit, and Japan has no standing capital controls (foreign exchange liberalized in 1998). Two limits apply:
- **at the border:** carrying more than one million yen equivalent in or out must be declared to customs; it is not prohibited;
- **physical friction:** banknotes cannot be sent abroad electronically, and holding many is costly and risky, so cash held abroad stays relatively small. Most foreign yen holdings are bank deposits and government bonds, where banks do the identity checks.

The digital yen removes the physical friction: once obtained, it moves between unregistered addresses worldwide, instantly and without limit.

Claude's analysis (2026-12-12):
- **A holding cap per address does not work.** Anyone can create unregistered addresses for free, so a cap per address is defeated by splitting. This is the same reason [ADR 0031](0031-registered-address-transfer-rule.md) caps a registered sender's cumulative total rather than each transfer: a cap binds only where there is an identity.
- **The entry is already gated.** Digital yen reaches unregistered addresses in only two ways: (1) a licensed exchanger (or bank) exchanges the recipient's own foreign currency or cash after an identity check, with records; (2) a resident or corporation sends it within their cumulative cap (zero for VIPs). Larger payments to foreign parties go through banks or exchangers. So the inflow into the unregistered space passes through gates where identity is known. What is not limited is circulation after entry, as with cash abroad.
- **An advantage cash lacks:** because the list of registered addresses is public, the total digital yen at unregistered addresses can be computed exactly and in real time from public data. A central bank can only estimate its cash held abroad.

The user chose the declaration type (a) over a hard cap at the gate (b). A hard cap would also block tourists' and foreign firms' legitimate dealings, and it can be bypassed by buying from other foreigners.

## Decision

- **No holding cap** on unregistered addresses.
- **A declaration threshold at the exchange gate.** For each identified person, a licensed exchanger or bank records the cumulative amount of digital yen it sends to unregistered addresses in exchange for that person's own foreign currency or cash. Above a threshold per period (a legal parameter, like customs' one million yen), the exchange requires a declaration (purpose and source) and a report to the authorities. **It is not blocked.**
- **Public monitoring of the total.** The total held at unregistered addresses, and its growth, is published as an indicator computed from public chain data. If it grows too much, the legal parameters (the exchange threshold, residents' cap on sending to unregistered addresses) are revised by law.

## Consequences

- This applies the project's principle: what public data can show is checked afterwards, not blocked beforehand ([ADR 0031](0031-registered-address-transfer-rule.md)).
- Exchangers gain a duty: a cumulative record per identified person, and declarations and reports above the threshold. The identity check and records were already required.
- A gap remains: digital yen circulating among unregistered addresses abroad is unlimited after entry, as cash abroad is today. It is visible in aggregate but not tied to identities.
- Other countries' monetary sovereignty (the yen used abroad in place of a local currency) and cross-border payments between national layers are left to the "other countries" story stage.
- The holding of digital yen abroad is seigniorage for the Bank of Japan, as dollar cash abroad is for the United States. This is to be examined with the non-bank findings.

---

# 0035. 未登録のアドレス(国外を含む)が持つデジタル円: 保有上限なし。両替の入口で申告の基準額。総額を公開で監視(日本語)

**日付:** 2026-12-12
**ステータス:** Accepted。[ADR 0031](0031-registered-address-transfer-rule.md)の両替のルールを拡張する。[ADR 0033](0033-digital-yen-two-tier-cbdc.md)(デジタル円)と[ADR 0034](0034-layered-chain-premise.md)(チェーンの前提)に続く。このプロジェクトで「CBDC」は二層構造のものを指す([用語集](../glossary.md))。

## 背景

お金が日本銀行自身の負債になると、デジタル円を手に入れた国外の人は、中央銀行のお金を持つことになる。今の現金もすでにそうなっている: 世界の誰もが円の銀行券を無制限に持てるし、日本には恒常的な資本規制もない(1998年に外為取引を自由化)。かかる制限は2つある:
- **国境で:** 100万円相当を超える現金を持ち出す・持ち込むときは、税関への申告が必要。禁止ではない。
- **物理的な手間:** 銀行券は電子的に海外へ送れず、大量に持てば費用と危険がかかる。そのため国外で持たれる現金は比較的小さい。外国人が持つ円の大部分は、銀行預金と国債であり、本人確認は銀行が担っている。

デジタル円は、この物理的な手間をなくす。一度手に入れれば、未登録のアドレスどうしで、世界中を一瞬で、無制限に動く。

Claudeの分析(2026-12-12):
- **アドレスごとの保有上限は効かない。** 未登録のアドレスは誰でも無料で作れるので、アドレスごとの上限は分割で回り込める。これは、[ADR 0031](0031-registered-address-transfer-rule.md)が送金1回ごとではなく、登録済みの送り手の累計に上限をかけたのと同じ理由である。上限が効くのは、身元がある相手に対してだけである。
- **入口はすでに絞られている。** デジタル円が未登録のアドレスに入る経路は2つしかない: (1) 免許を受けた両替業者(または銀行)が、本人確認と記録のうえで、受取人本人の外貨や現金と交換する。(2) 住民や法人が、累計の上限(要人は0)の範囲で送る。外国の相手への大きな支払いは、銀行や両替業者を通る。したがって、未登録の世界へ流れ込むお金は、身元の分かる入口を通る。制限されていないのは入った後の流通であり、国外の現金と同じである。
- **現金にはない強み:** 登録済みのアドレスの一覧は公開されているので、未登録のアドレスにあるデジタル円の総額は、公開データから正確に、リアルタイムで計算できる。中央銀行は、国外にある自国の現金の量を推計することしかできない。

ユーザーは、入口での上限型(b)ではなく申告型(a)を選んだ。上限型は観光客や外国企業の正当な取引も止め、ほかの外国人から買えば回り込めるためである。

## 決定

- 未登録のアドレスに**保有上限を設けない**。
- **両替の入口に申告の基準額を設ける。** 免許を受けた両替業者や銀行は、本人確認した人ごとに、その人自身の外貨や現金と引き換えに未登録のアドレスへ送ったデジタル円の累計を記録する。期間ごとの基準額(法律で定める値。税関の100万円にあたる)を超えたら、申告(目的と出所)と当局への報告を求める。**止めはしない。**
- **総額を公開で監視する。** 未登録のアドレスにある総額とその増え方を、公開されたチェーンのデータから計算する指標として公表する。増えすぎたら、法律で定めた値(両替の基準額、住民の未登録のアドレスへの送金の上限)を法律で見直す。

## 結果

- 「公開データで分かることは事前に止めず、後から確認する」というこのプロジェクトの原則を当てはめたものである([ADR 0031](0031-registered-address-transfer-rule.md))。
- 両替業者に義務が加わる: 本人確認した人ごとの累計の記録と、基準を超えたときの申告と報告。本人確認と記録は、すでに求められていた。
- 残る隙間: 国外の未登録のアドレスどうしで出回るデジタル円は、入った後は無制限である。今の国外の現金と同じであり、総額では見えるが、身元とは結びつかない。
- 他国の通貨主権(円が現地の通貨の代わりに使われること)と、国の層どうしの送金は、ストーリーの「ほかの国」の段階に回す。
- 国外で持たれるデジタル円は、米国にとっての国外のドル現金と同じく、日本銀行の通貨発行益になる。銀行以外の仕組みの気づきの中で検討する。
