# 0036. Yen cash is not kept in its current form; offline and disaster substitutes, and today's elderly adopting the chain, are out of scope

**Date:** 2026-12-12
**Status:** Accepted. Follows [ADR 0033](0033-digital-yen-two-tier-cbdc.md) (the digital yen) and [ADR 0035](0035-digital-yen-held-abroad.md).

## Context

Once the money is the digital yen, the question of keeping banknotes and coins arises. Claude raised it as item 7 of the mechanisms changed by the CBDC:
- **If cash is kept,** it is Bank of Japan money outside the registered-address rule. A VIP withdrawing cash at a bank becomes the largest loophole.
- **If cash is abolished,** the problem of people who cannot use the chain becomes heavier.

Claude also raised item 8: during disasters and outages, legal tender depends on the chain and communications, and in an earthquake-prone country cash has served as the resilient fallback.

The user decided (2026-12-12):
- yen cash is **not kept in its current form**;
- the need for a substitute in disasters is acknowledged, but offline and disaster substitutes are **out of this project's scope** for now;
- the objection that it is unrealistic for **today's elderly** to start using crypto is **out of scope**. It is a transition problem, and the project designs a zero-based state with no migration from today.

## Decision

- **No yen banknotes or coins** in web3state. All yen is the digital yen.
- **Out of scope:**
  - offline payment and disaster substitutes for legal tender;
  - today's elderly (or anyone today) learning to use wallets.
  Both are recorded in the backlog as acknowledged gaps.
- In the exchange rule ([ADR 0031](0031-registered-address-transfer-rule.md), [ADR 0035](0035-digital-yen-held-abroad.md)), **"cash" now means foreign-currency cash**, for example what visitors bring.

## Consequences

- **The registered-address rule becomes complete.** The largest channel outside it, yen cash, no longer exists: a VIP can no longer withdraw cash, and income received in cash (story 01 items 38 and 57) disappears as a category. Tax fairness improves. The remaining off-chain channels are foreign currency, assets abroad and barter.
- **Privacy for small payments now rests entirely on the cap on sending to unregistered addresses** ([ADR 0031](0031-registered-address-transfer-rule.md)), the "cash-like zone". There is no anonymous bearer instrument left. This makes the critique of CBDC as surveillance money (item 6, to be discussed next) sharper, and the paper must face it.
- **Many states protect access to cash.** Abolishing it is a deliberate stance of the thought experiment, and the paper should state it as such.
- **Story 01 findings corrected:**
  - banks no longer have a yen cash counter or ATM role (P9, P42);
  - A's opening "cash" exchange is a simplification of an initial balance;
  - the open question of who pays for the second tier shrinks to exchange, wallets and foreign currency.
- **Still open: structural accessibility.** People who cannot operate a wallet in any generation, for example because of dementia, some disabilities or young age, are not a transition problem. Guardians, agents and custodial wallets may be needed. This is recorded in the backlog; whether it is in scope is for the user to decide.

---

# 0036. 円の現金は今の形では残さない。オフラインや災害時の代替と、今の高齢者がチェーンを使い始めることは対象外(日本語)

**日付:** 2026-12-12
**ステータス:** Accepted。[ADR 0033](0033-digital-yen-two-tier-cbdc.md)(デジタル円)と[ADR 0035](0035-digital-yen-held-abroad.md)に続く。

## 背景

お金がデジタル円になると、紙幣と硬貨を残すかどうかが問題になる。Claudeは、CBDCで変わる仕組みの7番目として、これを挙げた:
- **現金を残せば、** それは登録アドレスのルールの外にある日本銀行のお金になる。要人が銀行で現金を引き出す経路が、最大の抜け道になる。
- **現金を廃止すれば、** チェーンを使えない人々の問題が重くなる。

8番目として、災害時や障害時には法定通貨がチェーンと通信に依存し、地震の多い国では現金がその代わりを担ってきた、という点も挙げた。

ユーザーは次のように決めた(2026-12-12):
- 円の現金は**今の形では残さない**。
- 災害時などに代替品が必要だという指摘は認めるが、オフラインや災害時の代替は、ひとまず**このプロジェクトの対象外**とする。
- **今の高齢者**が今から暗号資産を使うのは現実的でない、という指摘は**対象外**とする。これは移行の問題であり、このプロジェクトは、今からの移行を考えないゼロベースの国家を設計する。

## 決定

- web3stateには**円の紙幣も硬貨もない**。円はすべてデジタル円である。
- **対象外とするもの:**
  - 法定通貨のオフラインでの支払いと、災害時の代替
  - 今の高齢者(あるいは今の誰か)がウォレットの使い方を覚えること
  どちらも、認識している隙間としてBACKLOGに記録する。
- 両替のルール([ADR 0031](0031-registered-address-transfer-rule.md)、[ADR 0035](0035-digital-yen-held-abroad.md))でいう**「現金」は、外貨の現金**を指すことになる(例: 訪問者が持ち込むもの)。

## 結果

- **登録アドレスのルールが完結する。** ルールの外にある最大の経路だった円の現金がなくなる。要人はもう現金を引き出せず、現金で受け取る所得(ストーリー01の項目38、57)という区分そのものが消える。税の公平性は高まる。残るチェーン外の経路は、外貨、海外の資産、物々交換である。
- **小さな支払いのプライバシーは、未登録のアドレスへの送金の上限([ADR 0031](0031-registered-address-transfer-rule.md))、つまり「現金のように使える範囲」だけに頼ることになる。** 持ち主を問わない無記名の手段は、もう残っていない。そのため、「CBDCは監視のためのお金だ」という批判(次に議論する6番目)が一段と鋭くなり、論文はそれに正面から向き合う必要がある。
- **多くの国は、現金を使う権利を守ろうとしている。** 現金の廃止は、この思考実験の意図的な立場であり、論文でもそう明記すべきである。
- **ストーリー01の気づきを訂正する:**
  - 銀行の、円の現金の窓口やATMの役割はなくなる(P9、P42)
  - Aの最初の「現金」の交換は、最初の残高を簡略化したものである
  - 二層目の費用を誰が払うかという問いは、両替、ウォレット、外貨に縮む
- **まだ決まっていないこと: 構造的に使えない人。** 認知症、一部の障害、幼さなどの理由で、どの世代にもウォレットを操作できない人はいる。これは移行の問題ではない。後見人、代理人、預かり型のウォレットが必要になりうる。BACKLOGに記録し、対象に含めるかはユーザーが決める。
