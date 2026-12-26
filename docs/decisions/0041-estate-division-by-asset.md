# 0041. The heavy path can divide an estate by asset

**Date:** 2026-12-26
**Status:** Accepted. Extends [ADR 0020](0020-certified-address-stablecoin.md) (successor migration) and [ADR 0029](0029-real-estate-registry-model.md) (co-ownership on inheritance).

## Context

The heavy path moved every asset of a decertified address (digital yen, land, shares) to the successors by one set of shares. Story 05 checked inheritance with the statutory shares and found it simpler than today, but left open the common case of a division agreement or a family court decision that gives specific assets to specific heirs: the house to one child, the company's shares to another, with money to balance ([`story-05-findings.md`](../poc/story-05-findings.md), section 4). With one ratio for everything, such a division could not be carried out; splitting every asset into co-ownership would contradict the decision.

## Decision

- **`SuccessorMigration.proposeDivided(old, successors, jpyBps, assetBpsFlat, assetData)`**: the same registrar proposal, court approval, waiting period and execution as the heavy path, with the digital yen divided by `jpyBps` and each registered asset contract by its own shares (in `assetContracts` order, one share per successor). Every set must sum to 100%.
- **A zero share skips that successor; a single full share moves the asset whole.** A parcel given entirely to one heir moves as the same token, not as a 100% co-ownership share.
- The uniform `propose` and the light path are unchanged.
- **Provisional limit:** shares are per asset contract, not per token or per share class. Two parcels to two different heirs, or one share class split differently from another, need per-token allocation (backlog).

## Consequences

- A division decided off-chain (by agreement or by the family court, whose decision's hash is the Court judgment's hash) is carried out on-chain in one execution, as the statutory shares were.
- The registrar (the city) writes the shares from the decision; the Court checks them before approving. A wrong proposal is not approved, and a new one is made.
- Money balancing is limited to basis points of the digital yen, so a division can be off by up to 0.01% of the yen balance (in story 05b, 10,000 yen on 300,000,000).

---

# 0041. 重い手続きで、遺産を資産ごとに分けられるようにする(日本語)

**日付:** 2026-12-26
**ステータス:** Accepted。[ADR 0020](0020-certified-address-stablecoin.md)(承継の移行)と[ADR 0029](0029-real-estate-registry-model.md)(相続での共有)を拡張する。

## 背景

重い手続きは、認定を失ったアドレスのすべての資産(デジタル円、土地、株式)を、1組の割合で承継者に移していた。ストーリー05は法定相続分で相続を確かめ、今より単純だと分かったが、よくある場合が残った。遺産分割協議や家庭裁判所の審判が、特定の資産を特定の相続人に与える場合である。家は一方の子に、会社の株式はもう一方の子に、お金で釣り合いを取る、といった分け方である([`story-05-findings.md`](../poc/story-05-findings.md)、4節)。すべてに1つの割合では、こうした分割を実行できず、すべてを共有に分けると決定に反する。

## 決定

- **`SuccessorMigration.proposeDivided(old, successors, jpyBps, assetBpsFlat, assetData)`**: 重い手続きと同じく、登録者の提案、裁判所の承認、待機期間、実行を経る。デジタル円は`jpyBps`で、登録された各資産コントラクトはそれぞれの割合で分ける(`assetContracts`の順に、承継者ごとに1つの割合)。どの組も合計100%でなければならない。
- **割合0の承継者は飛ばし、1人が100%なら資産をそのまま移す。** 1人の相続人にすべてを与える土地は、100%の共有持分ではなく、同じトークンのまま移る。
- 一律の`propose`と軽い手続きは変えない。
- **仮の制限:** 割合は資産コントラクトごとで、トークンごとや株式の種類ごとではない。2つの土地を別々の相続人に与える場合や、種類ごとに分け方を変える場合は、トークンごとの割り当てが要る(BACKLOG)。

## 結果

- チェーンの外で決まった分割(協議、または家庭裁判所の審判。審判の文書のハッシュが裁判所の判決のハッシュになる)を、法定相続分と同じく1回の実行でチェーン上に移せる。
- 割合は登録者(市)が決定から書き、裁判所が承認の前に確かめる。誤った提案は承認されず、作り直す。
- お金での調整はデジタル円の0.01%単位なので、分割はデジタル円の残高の最大0.01%ずれうる(ストーリー05bでは3億円に対して1万円)。
