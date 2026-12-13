# 0039. Addresses and transactions are public by premise; misuse of a known link between an address and a person is punished by law

**Date:** 2026-12-13
**Status:** Accepted. Follows story 01 findings P17, [ADR 0031](0031-registered-address-transfer-rule.md) (the cash-like zone), [ADR 0036](0036-no-yen-cash.md) (no yen cash) and [ADR 0037](0037-programmable-money-limits.md).

## Context

Story 01 finding P17 said that privacy turns around: today salary is hidden from the public but family details are exposed to the employer; in web3state salary is visible at the address level but family details stay hidden from the employer.

On re-examination, Claude judged that this understated the change:
- **Every counterparty learns the other party's address.** The employer pays A's salary, so it knows A's address, and with it A's whole history: rent, shopping, medical payments, donations, transfers to family. A landlord and every shop A pays can see the same.
- **Family details are only half hidden.** The employer no longer needs to collect them, but transfers to a spouse or children and premiums to an insurer appear in A's history and can be inferred.
- **With no yen cash** ([ADR 0036](0036-no-yen-cash.md)), no unrecorded payment is left except the cash-like zone of [ADR 0031](0031-registered-address-transfer-rule.md).

So the real reversal is not "salary and family swap places". **Today a few institutions each see one slice deeply** (the bank sees the account, the card company purchases, the employer salary and family, the city income). **In web3state no public ledger names anyone, but anyone who has transacted with an address can see its whole history.** Combined with P28 (anyone can analyse) and P29 (the slices merge), this may be one of the strongest social objections to the paper.

Options put to the user:
- (a) accept it as the premise and protect by law;
- (b) protect by technology (several registered addresses per person, or cryptographic hiding), which breaks the one-address cap of [ADR 0031](0031-registered-address-transfer-rule.md) and the transparency premise;
- (c) (a), with small payments left to the cash-like zone. Claude recommended (c).

**The user chose (a)** (2026-12-13): this is a premise for using a blockchain as the base of society. As in the other discussions, it is a matter of choice, and this project chooses it. There are points to take care of, but on a blockchain, addresses and transactions are public. If a third party who can know the link between an address and a person misuses it, punishing that severely is enough to prevent it.

## Decision

- **Addresses and transactions are public.** This is a premise of the project, not a defect to engineer away. No scheme to hide transactions or to split a person over several registered addresses is added.
- **Misuse is punished by law, severely.** A party that knows, or works out, the link between an address and a person (an employer, a landlord, a shop, a wallet provider, an analytics firm) may not use that address's history beyond the transaction it was given for. In particular, it may not use the history for hiring, evaluation, dismissal, tenancy or pricing, and may not disclose or sell the link. Violations are punished severely, checked afterwards ([constrain minimally, check afterwards](0031-registered-address-transfer-rule.md)), not blocked on-chain.
- The cash-like zone of [ADR 0031](0031-registered-address-transfer-rule.md) stays as it is. It is not presented as the privacy answer.

## Consequences

- **Findings P17 is rewritten:** the reversal is from "a few institutions see a slice deeply" to "every counterparty can see the whole history of the addresses it knows", and the stance is (a).
- **The paper states this as a deliberate premise,** like the abolition of cash ([ADR 0036](0036-no-yen-cash.md)) and the zero rate floor (findings P45), with the user's view that it is a matter of choice.
- **Known limits of deterrence by law,** recorded for the paper (Claude's view):
  - **detection:** an employer's analysis of an address leaves no trace, and the reason for a hiring or tenancy decision is rarely stated, so misuse is hard to prove;
  - **irreversibility:** once a link is disclosed or sold, it cannot be withdrawn; punishment comes after the harm;
  - **outside the jurisdiction:** analytics firms abroad are hard to reach.
  Today's comparable rules (Act on the Protection of Personal Information; Employment Security Act limits on collecting applicants' information; credit-information rules) show both that such rules work in part and that enforcement is the weak point.
- **Open design points** (backlog): the scope of the misuse rule (what counts as "beyond the transaction"); whether analytics firms that link addresses to persons are licensed; how a victim can prove misuse (for example, a duty to record the reason for a hiring or tenancy refusal).

---

# 0039. アドレスと取引は前提として公開する。アドレスと個人の結びつきを知る者の悪用は法律で罰する(日本語)

**日付:** 2026-12-13
**ステータス:** Accepted。ストーリー01の気づきP17、[ADR 0031](0031-registered-address-transfer-rule.md)(現金のように使える範囲)、[ADR 0036](0036-no-yen-cash.md)(円の現金なし)、[ADR 0037](0037-programmable-money-limits.md)に続く。

## 背景

ストーリー01の気づきP17は、プライバシーが反転すると書いていた: 今は給与は世間から隠れているが、家族の情報は会社に知られている。web3stateでは給与はアドレス単位で見えるが、家族の情報は会社に知られない。

見直した結果、Claudeは、この書き方は変化を小さく見積もり過ぎていると判断した:
- **取引の相手は、相手のアドレスを必ず知る。** 会社はAに給与を払うのでAのアドレスを知り、それによってAの全履歴を見られる: 家賃、買い物、病院への支払い、寄付、家族への送金。家主も、Aが払ったどの店も、同じものを見られる。
- **家族の情報は半分しか隠れない。** 会社が集める必要はなくなるが、配偶者や子どもへの送金、保険会社への保険料はAの履歴に現れ、推測できる。
- **円の現金がないので**([ADR 0036](0036-no-yen-cash.md))、記録に残らない支払いは、[ADR 0031](0031-registered-address-transfer-rule.md)の現金のように使える範囲しか残らない。

したがって本当の反転は、「給与と家族の入れ替え」ではない。**今は、少数の機関がそれぞれ一部を深く見ている**(銀行は口座、カード会社は購買、会社は給与と家族、市は所得)。**web3stateでは、名前と結びつく公開の台帳はないが、一度でも取引した相手は、そのアドレスの全履歴を見られる。** P28(誰でも分析できる)とP29(情報が一つになる)と組み合わさると、論文への最も強い社会的な反論の一つになりうる。

ユーザーに示した選択肢:
- (a) 前提として受け入れ、法律で守る。
- (b) 技術で守る(一人が複数の登録アドレスを持つ、暗号で秘匿する)。[ADR 0031](0031-registered-address-transfer-rule.md)の一人一つのアドレスに基づく上限と、透明性という前提が崩れる。
- (c) (a)を基本にし、小さな支払いは現金のように使える範囲に任せる。Claudeは(c)を勧めた。

**ユーザーは(a)を選んだ**(2026-12-13): これはブロックチェーンを社会の基盤として使うための前提である。他の議題と同じく選択の問題であり、このプロジェクトはこれを選ぶ。配慮すべき点はあるが、ブロックチェーンである以上、アドレスとトランザクションは公開される。アドレスと個人の結びつきを知りうる第三者が悪用した場合は、厳罰に処せば十分に防げる。

## 決定

- **アドレスと取引は公開する。** これはプロジェクトの前提であり、技術で取り除くべき欠陥ではない。取引を隠す仕組みや、一人を複数の登録アドレスに分ける仕組みは加えない。
- **悪用は法律で厳しく罰する。** アドレスと個人の結びつきを知っている、または突き止めた者(会社、家主、店、ウォレットの事業者、分析会社)は、そのアドレスの履歴を、それを知るもとになった取引を超えて使ってはならない。特に、採用、評価、解雇、入居、価格の決定に使ってはならず、結びつきを開示したり売ったりしてはならない。違反は厳しく罰する。チェーンの上で事前に止めるのではなく、後から確かめる([最小限に縛り、後から確かめる](0031-registered-address-transfer-rule.md))。
- [ADR 0031](0031-registered-address-transfer-rule.md)の現金のように使える範囲は今のまま残す。ただし、それをプライバシーの答えとしては示さない。

## 結果

- **気づきのP17を書き直す:** 反転は「少数の機関が一部を深く見る」から「取引の相手全員が、知っているアドレスの全履歴を見られる」への変化であり、立場は(a)である。
- **論文では意図的な前提として書く。** 現金の廃止([ADR 0036](0036-no-yen-cash.md))や金利の下限0(気づきP45)と同じく、選択の問題だというユーザーの見方とともに書く。
- **法律による抑止の、既知の限界**(Claudeの見方。論文のために記録する):
  - **発見:** 会社がアドレスを分析しても痕跡は残らず、採用や入居の判断の理由が示されることもまれなので、悪用は証明しにくい。
  - **取り返しがつかない:** 結びつきが一度開示されたり売られたりすると、取り消せない。罰は害の後に来る。
  - **国外:** 国外の分析会社には手が届きにくい。
  今の似たルール(個人情報保護法、職業安定法による応募者の情報の収集の制限、信用情報のルール)は、こうしたルールが一定程度は効くことと、執行が弱点であることの両方を示している。
- **未決の設計点**(BACKLOG): 悪用のルールの範囲(何が「取引を超えて」にあたるか)。アドレスと個人を結びつける分析会社を免許制にするか。被害者がどう悪用を証明するか(例: 採用や入居を断るときに理由を記録する義務)。
