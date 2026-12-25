# 0040. Political organizations are legal persons by notification; money between them moves only as recorded spending and income

**Date:** 2026-12-26
**Status:** Accepted. Amends [ADR 0015](0015-political-donations-model.md) (political donations model).

## Context

Story step 3 starts with politicians and re-enacts the 2023–24 faction slush-fund scheme ([`story-direction.md`](../poc/story-direction.md)). Moving money between political organizations is legal in Japan today if it is reported; what made the scheme a crime was that the kickbacks from factions to members were left out of the reports.

The provisional `PoliticalFund` had no accounted way for money to come from another political organization. Only people (`ResidentLink`), registered corporations and treasuries can call `contribute`. Money spent by one fund into another arrived as unaccounted income that can only be forfeited to the treasury. Under that design, a lawful party-to-member grant and a kickback would look the same.

In discussion the user asked why political organizations are not legal persons at all. Today most of them are not: the Political Funds Control Act treats any group whose main purpose is political activity as a political organization, registered by notification to an election board or the Minister of Internal Affairs, not at the Legal Affairs Bureau. There are two reasons:

- **Freedom of association** (Constitution, Art. 21): political groups should not need state permission.
- **History:** before 2008 a non-profit group could become a legal person only with a ministry's permission. Parties can become legal persons under a 1994 law tied to party grants.

Without legal personality, who owns the assets and who is responsible is unclear. In the Rikuzankai case a member's fund management body bought land that it could not register in its own name, and the land was registered in the member's name.

In web3state, registration is one contract and needs no permission or meaningful cost, so the historical reason disappears. Under ADR 0015 a political organization already has, in money terms, what a legal person has: an on-chain registration by the election board, its own address, and public assets and accounts.

## Decision

- **A political organization that collects or spends money becomes a legal person by notification** to the election board, without permission. Freedom of association is kept: notification is not approval. The organization itself owns its assets and bears responsibility for them. On the chain nothing changes from ADR 0015: the election board's registration and the organization's `PoliticalFund` are its legal identity and its only lawful address.
- **Money moves between political organizations only as recorded spending of one and recorded income of the other.** The controller of the sending fund calls `transferToFund(to, amount, purpose)`. The receiving fund records the money as `FromPoliticalOrg` income (category 5) from the sending fund, under a per-year cap set by the election board. A plain transfer between funds stays unaccounted and can only be forfeited to the treasury.
- **The rules are kept as today's law.** Transfers between political organizations are allowed and caps are legal parameters, so the story compares the mechanism alone (as story 01 separated the mechanism effect from the rule effect).
- **Corporations still donate only to parties.** Political organizations are not corporate registrations (`CorporateRegistration`), so this ADR 0015 rule is unaffected.

## Consequences

- An unrecorded kickback between political organizations cannot happen in the mechanism. A transfer between funds is either recorded on both sides, or it cannot be spent at all.
- Every transfer between political organizations is public as it happens, with its purpose code. Whether a recorded transfer is lawful is still judged by law, not by the contract.
- **Provisional limit:** both funds must come from the same `PoliticalFundFactory` (one election board). Transfers across election boards (for example, a party registered with the Minister to a member's body registered with a prefecture) need a shared check, such as the registry recognising every political fund factory. This is recorded in the backlog.
- Disposition of assets on dissolution (ADR 0015 follow-up) now belongs to the legal person's own winding-up, still with no free refund route.

---

# 0040. 政治団体は届け出で法人になる。政治団体の間のお金は、記録された支出と収入としてだけ動く(日本語)

**日付:** 2026-12-26
**ステータス:** Accepted。[ADR 0015](0015-political-donations-model.md)(政治献金モデル)を修正する。

## 背景

ストーリーの第3段階は政治家から始め、2023〜24年の派閥の裏金の手口を再現する([`story-direction.md`](../poc/story-direction.md))。今の日本では、政治団体の間でお金を移すことは、報告すれば合法である。裏金が犯罪になったのは、派閥から議員への還流を報告書に載せなかったからである。

仮実装の`PoliticalFund`には、ほかの政治団体からのお金を記録する入口がなかった。`contribute`を呼べるのは、個人(`ResidentLink`)、登録法人、国庫だけである。ある資金コントラクトが別の資金コントラクトに支出すると、受け取る側では記録のない入金になり、国庫に送ることしかできなかった。この設計では、合法な党から議員への交付と、還流が同じに見えてしまう。

議論の中でユーザーは、そもそもなぜ政治団体は法人ではないのかを問うた。今、政治団体の多くは法人ではない。政治資金規正法は、政治活動を主な目的とする集まりを政治団体として扱う。政治団体は選挙管理委員会か総務大臣への届け出で登録され、法務局には登記されない。理由は2つある。

- **結社の自由**(憲法21条): 政治のための集まりに、国の許可を求めるべきではない。
- **歴史:** 2008年より前は、営利目的でない団体が法人になるには所管の官庁の許可が要った。政党は、政党交付金と結びついた1994年の法律で法人になれる。

法人格がないと、財産の持ち主と責任の主体があいまいになる。陸山会事件では、議員の資金管理団体が買った土地を団体の名前で登記できず、議員の名前で登記した。

web3stateでは、登録はコントラクト1つで済み、許可も意味のある費用も要らないので、歴史的な理由は消える。ADR 0015のもとで、政治団体はすでに、お金の面では法人が持つものを持っている。選挙管理委員会によるオンチェーンの登録、自分のアドレス、公開された財産と収支である。

## 決定

- **お金を集めたり使ったりする政治団体は、選挙管理委員会への届け出で法人になる。** 許可は要らない。届け出は承認ではないので、結社の自由は保たれる。財産は団体自身が持ち、その責任も団体が負う。チェーン上はADR 0015から何も変わらない。選挙管理委員会の登録と団体の`PoliticalFund`が、団体の法的な身元であり、唯一の適法なアドレスである。
- **政治団体の間のお金は、一方の記録された支出と、もう一方の記録された収入としてだけ動く。** 送る側の資金コントラクトの管理者が`transferToFund(to, amount, purpose)`を呼ぶ。受け取る側はそのお金を、送り元の資金コントラクトからの`FromPoliticalOrg`の収入(区分5)として記録する。選挙管理委員会が定める年間上限がかかる。資金コントラクトの間のただの送金は記録されないままで、国庫に送ることしかできない。
- **ルールは今の法律と同じにする。** 政治団体の間の移動は認め、上限は法律で定める値とする。こうすればストーリーは仕組みの違いだけを比べられる(ストーリー01で仕組みの差とルールの差を分けたのと同じ)。
- **法人は引き続き政党にしか献金できない。** 政治団体は法人の登録(`CorporateRegistration`)ではないので、ADR 0015のこの規則には影響しない。

## 結果

- 政治団体の間の、記録されない還流は、仕組みの上で起こせない。資金コントラクトの間の移動は、両側で記録されるか、まったく使えないかのどちらかである。
- 政治団体の間の移動はすべて、起きたその場で、目的のコードとともに公開される。記録された移動が合法かどうかは、コントラクトではなく法律で判断する。
- **仮の制限:** 2つの資金コントラクトは、同じ`PoliticalFundFactory`(1つの選挙管理委員会)から作られていなければならない。選挙管理委員会をまたぐ移動(たとえば総務大臣に届け出た政党から、都道府県に届け出た議員の団体へ)には、共通の確認が要る。たとえば、レジストリがすべての政治資金のファクトリーを認識する仕組みである。これはBACKLOGに記録する。
- 解散時の財産の扱い(ADR 0015の宿題)は、法人自身の清算の問題になる。自由な返金の経路は、引き続き設けない。
