# 0042. Standing monthly gifts are sent from each person's own address

**Date:** 2026-12-26
**Status:** Accepted.

## Context

Story step 4, scene 5 ([`story-direction.md`](../poc/story-direction.md)): residents of a country with web3state's mechanisms support a people's movement in a country without them. The user's model: 10,000 people each give 1,000 yen a month, 10 million yen a month in all, within today's rules. The recipients' addresses are unregistered, so the cap on sending to unregistered addresses applies (ADR 0031, 0035). The cap is per sender, so 1,000 yen a month is far below it.

If the gifts were pooled first (for example in a DAO's treasury) and paid out from there, the pool would become a single sender of everyone's gifts, and the cap would stop it at once. Exempting such pools would add a rule to the digital yen's closed list (ADR 0037).

## Decision

- **`PledgeBook`:** a resident pledges a fixed amount a month to one recipient and approves the contract. Anyone may then collect the gift once per calendar month (JST); the contract moves it by `transferFrom` from the resident's own address. Every gift's sender is the resident, so every rule of the digital yen applies to each person, exactly as if they had sent it themselves.
- **Residents only, one pledge per recipient.** Cancelling stops future collections at once. A failed gift (balance, allowance, cap, suspension) is recorded and does not stop the others.
- **No pooling contract and no exemption** for movements. People-scale support needs neither.

## Consequences

- People-scale cross-border support works under today's rules, and the cap keeps its meaning: a single person cannot send large sums to unregistered addresses, but many people can each give a little.
- The total sent to unregistered addresses grows and is visible as a public indicator (ADR 0035); a law change, not the contract, responds if it ever matters.
- One collection transaction per batch of pledges; the cost per gift is the cost of one transfer plus the batch overhead.
- The same contract serves domestic standing gifts and subscriptions to registered recipients, where the cap does not apply.

---

# 0042. 毎月の定額の支援は、一人一人のアドレスから送る(日本語)

**日付:** 2026-12-26
**ステータス:** Accepted。

## 背景

ストーリーの第4段階、場面5([`story-direction.md`](../poc/story-direction.md)): web3stateの仕組みを持つ国の住民が、仕組みを持たない国の民衆の運動を支える。ユーザーの考え方は、1万人がそれぞれ月1,000円、合計で月1,000万円を、今のルールのまま送るというものである。受け取る側のアドレスは未登録なので、未登録のアドレスへの送金の上限がかかる(ADR 0031、0035)。上限は送り手ごとなので、月1,000円ははるかに下である。

支援をいったん(たとえばDAOの金庫に)集めてからそこで払い出すと、集めた側が全員の支援の1つの送り手になり、上限ですぐに止まる。そうした集める側を例外にすれば、デジタル円の閉じたルールの一覧(ADR 0037)にルールを加えることになる。

## 決定

- **`PledgeBook`:** 住民が、1つの受取先に毎月の定額を約束し、コントラクトに引き出しを許可する。誰でも暦月(日本時間)ごとに1回その支援を集められ、コントラクトは住民自身のアドレスから`transferFrom`で動かす。どの支援も送り手は住民なので、デジタル円のすべてのルールが、本人が自分で送ったのと同じく一人一人にかかる。
- **住民だけ、受取先ごとに1つの約束。** 取り消すと、その後の集金はすぐ止まる。失敗した支援(残高、許可、上限、一時停止)は記録され、ほかの支援を止めない。
- **運動のための集約のコントラクトも、例外も設けない。** 民衆レベルの支援には、どちらも要らない。

## 結果

- 民衆レベルの国境を越える支援が、今のルールのまま成り立ち、上限も意味を保つ。1人が未登録のアドレスに大きな額を送ることはできないが、多くの人がそれぞれ少しずつ出すことはできる。
- 未登録のアドレスへ送られた総額は増え、公開の指標として見える(ADR 0035)。それが問題になれば、対応するのはコントラクトではなく法律の改正である。
- 集金は約束のまとまりごとに1回の取引。支援1件の費用は、送金1回分にまとまりの手間を足したものになる。
- 同じコントラクトは、上限のかからない登録済みの受取先への、国内の定額の寄付や購読にも使える。
