# 0034. Chain premise: a globally shared security layer with a national rule layer on top; no national L1

**Date:** 2026-12-12
**Status:** Accepted. Refines [ADR 0002](0002-initial-stack-and-structure.md) and [`architecture/blockchain.md`](../architecture/blockchain.md): the mainnet choice stays deferred, but the paper's premise is now a structure, not a specific chain. Follows from [ADR 0033](0033-digital-yen-two-tier-cbdc.md).

## Context

Once the money became the digital yen, a Bank of Japan liability ([ADR 0033](0033-digital-yen-two-tier-cbdc.md)), the chain it runs on stopped being a private issuer's business choice and became a question about the national currency. The discussion with the user (2026-12-12) went as follows.

**Running directly on Ethereum or Polkadot Hub.** Claude listed five problems. After the user's review, two remain:
- (3) fees can spike when the chain is congested anywhere in the world;
- (4) Japan cannot set the chain's rules; protocol changes are decided by its global community.

The other three were dropped:
- (1) Users must hold a separate crypto-asset for gas. The user accepts this.
- (2) "Fee revenue flows abroad." This is a cost inherent in using any chain. The right comparison is with today's bank fees, which P2 already makes. The wording was loaded.
- (5) "Foreign law can stop payments." It is overstated. During the 2022 OFAC episode, validators that followed sanctions only delayed the affected transactions; other validators included them. A well-decentralized validator set makes this a delay, not a stop.

**A national L1.** Rejected. It solves (3) and (4), but the state, the party that web3state's public records are meant to watch, would choose the validators and so control the record. Nothing outside the state could stop it rewriting or censoring. It is also easier to capture (few, known validators), puts the burden of running a blockchain on the state, and isolates Japan from wallets, tools and other countries' assets; bridges have been the most attacked component.

**A chain run by an idealized international body** (the user's proposal, then withdrawn). It is closest to real BIS projects (mBridge, Agorá), which are wholesale only.

**Regional or bloc L1s** (Asia, "the capitalist camp"). The user saw no clear benefit, and Claude agreed.

**L2 on Ethereum.** The user first judged that it differs little from using Ethereum directly. Claude agreed that it is the same in trust and rule changes from L1, and that this is the point. It differs in three ways:
- fees on the L2 are low and stable (L1 congestion affects only the batched data cost, and since 2024 that has its own blob market);
- a sequencer run by Japan cannot rewrite history settled on Ethereum;
- users can bypass a censoring sequencer by forced inclusion through L1.
The caveat is who holds the L2's upgrade keys.

**Polkadot parachain.** The user observed that Polkadot runs the "L0" and lets anyone build an L1. Claude clarified that a parachain is not an independent chain in the trust sense. Japan would run its collators (block producers), but the relay chain's global validators check and finalize its blocks (shared security). This separates two scopes:
- the scope of security (the world);
- the scope of rules (one nation).
The "which scope between nation and world?" question therefore disappears, and the international-body idea is realized without an international body. Parachains connect natively (XCM), which matters for the "other countries" stage. Weaknesses:
- (a) Claude's understanding is that Polkadot's top-level governance (DOT holders' vote) can force-replace a parachain's code, a more realistic override path than anything Ethereum's community has over an L2. To be verified.
- (b) To Claude's knowledge, there is no standard equivalent of forced inclusion: if only the state runs collators, the state can censor. The mitigation is permissionless collators.
- (c) Polkadot's economic security and ecosystem are much smaller than Ethereum's.

**Is Ethereum a necessary evil?** The user asked whether Ethereum's defects are a necessary evil that makes up for today's divided nation-states. Claude largely agreed. In a divided world, no state trusts a ledger run by another; only a validator set that no state alone controls is neutral to all. The price of that neutrality is (3) and (4), the same structure as Japan using internet standards it does not set. Ethereum's neutrality is imperfect too (concentration in a few staking providers and US firms), so "the least bad available" is a fair description.

## Decision

- **The premise is a layered structure, not a chain:** a **globally shared security layer** that no single state controls, with a **national rule layer** on top. Each nation's layer holds its rules: the registry, the digital yen's transfer rule, fees payable in its own currency, and its upgrade process.
- **Two implementations are compared in the paper:** an **L2 on Ethereum** run by Japan, and a **Polkadot parachain** run by Japan. They do essentially the same thing.
- **A national L1 is excluded.** Regional or bloc L1s are not pursued.
- **The mainnet choice stays deferred.** Contracts stay chain-agnostic (EVM). The PoC runs on a local chain, so story results do not depend on this choice.

## Consequences

- **Findings P7 is rewritten:** the question is who sets the rules and how fees behave, not where fee revenue goes.
- **To verify before the paper:**
  - Polkadot governance's power to force-set a parachain's code;
  - forced-inclusion equivalents for parachains;
  - the upgrade-key arrangements of mature L2s (L2BEAT stages);
  - the 2022 OFAC-compliant block share and its effect on inclusion delay;
  - BIS mBridge and Agorá.
- **Open design points** (backlog):
  - who holds the national layer's upgrade keys, so that the state cannot rewrite rules unilaterally;
  - whether collators or sequencers are permissionless.
- **Ties to the "other countries" stage:** cross-border payments between national layers, and foreign holding of the digital yen (the pending point 2), are discussed there.

---

# 0034. チェーンの前提: 世界で共有する安全性の層の上に、国のルールの層を置く。国独自のL1は持たない(日本語)

**日付:** 2026-12-12
**ステータス:** Accepted。[ADR 0002](0002-initial-stack-and-structure.md)と[`architecture/blockchain.md`](../architecture/blockchain.md)を補う: メインネットの選択は引き続き延期するが、論文の前提は特定のチェーンではなく構造とする。[ADR 0033](0033-digital-yen-two-tier-cbdc.md)から続く。

## 背景

お金が日本銀行の負債であるデジタル円になったことで([ADR 0033](0033-digital-yen-two-tier-cbdc.md))、それを動かすチェーンの選択は、民間の発行者の商売上の判断ではなく、国の通貨の問題になった。ユーザーとの議論(2026-12-12)は次のとおり。

**EthereumやPolkadot Hubを直接使う場合。** Claudeは5つの問題を挙げた。ユーザーの検討の結果、残ったのは2つ:
- (3) 世界のどこかで混雑すると、手数料が跳ね上がる。
- (4) チェーンのルールを日本が決められない。仕様の変更は世界のコミュニティが決める。

残りの3つは外した:
- (1) ガス代のために別の暗号資産を持つ必要がある。ユーザーはこれを受け入れる。
- (2) 「手数料収入が海外へ流れる」。チェーンを使う以上、手数料は前提であり、比べるべきは今の銀行の手数料で、それはP2ですでに比べている。言い方が偏っていた。
- (5) 「外国の法律で支払いが止まる」。誇張だった。2022年のOFACの件では、制裁に従うバリデーターは対象の取引を遅らせただけで、ほかのバリデーターが取り込んだ。分散したバリデーターがいれば、止まるのではなく遅れるだけである。

**国独自のL1。** 退けた。(3)と(4)は解決するが、web3stateの公開の記録が見張るはずの国家がバリデーターを選び、記録を握ることになる。国が書き換えや検閲をしても、外から止める力がない。さらに、バリデーターが少なく身元も分かるので買収や圧力に弱く、国がブロックチェーンの運営を担い続ける必要があり、ウォレット、道具、他国の資産から切り離される。それらとつなぐブリッジは、最も攻撃されてきた部分である。

**理想化した国際機関が運営するチェーン**(ユーザーの提案、のちに撤回)。現実の例として最も近いのはBISの実験(mBridge、Agorá)だが、どちらも銀行間のものに限られる。

**地域や陣営ごとのL1**(アジア、「資本主義陣営」)。ユーザーは明確な利点を見いださず、Claudeも同意した。

**EthereumのL2。** ユーザーは当初、Ethereumを直接使うのと大差ないと判断した。Claudeは、信頼の面とL1のルール変更の面では同じであり、それこそが狙いだと応じた。違いは3つある:
- L2の手数料は安く安定している(L1の混雑が効くのはまとめて送る記録の費用だけで、2024年からはその専用枠blobがある)。
- 日本が運営するシーケンサーでも、Ethereumに確定した記録は書き換えられない。
- シーケンサーが取引を拒んでも、利用者はL1からの強制取り込みで回り込める。
注意点は、L2の更新の鍵を誰が持つかである。

**Polkadotのパラチェーン。** ユーザーは、PolkadotはL0を運営し、L1は自由に作れると指摘した。Claudeは、パラチェーンは信頼の面で独立したチェーンではないと補った。日本はコレーター(ブロックを作る役)を運営するが、そのブロックを検証して確定させるのは、リレーチェーンの世界のバリデーターである(共有セキュリティ)。これにより、2つの範囲が分かれる:
- 安全性の範囲(世界)
- ルールの範囲(1つの国)
そのため「国と世界の間のどの範囲か」という問いは消え、国際機関の案は国際機関なしで実現する。パラチェーンどうしは標準のメッセージ(XCM)でつながり、これは「ほかの国」の段階で意味を持つ。弱点:
- (a) Claudeの理解では、Polkadotの最上位のガバナンス(DOTの保有者の投票)は、パラチェーンのコードを強制的に置き換えられる。これは、Ethereumのコミュニティが持つL2への影響力のどれよりも現実的な上書きの経路である。要確認。
- (b) Claudeの知る限り、強制取り込みにあたる標準の仕組みがない。コレーターを国だけにすると、国が取引を止められる。対策は、誰でもコレーターを運営できるようにすることである。
- (c) 守っている担保の総額も生態系の規模も、Ethereumよりずっと小さい。

**Ethereumは必要悪か。** ユーザーは、Ethereumの欠点は、今の分断された国家の欠点を補う必要悪ではないかと問うた。Claudeはほぼ同意した。分断された世界では、ある国が運営する台帳を他の国は信用しない。どの国も単独では支配できないバリデーターだけが、すべての国から中立でいられる。その中立の代償が(3)と(4)であり、日本が自分で決めていないインターネットの規格を使うのと同じ構造である。Ethereumの中立も完全ではない(少数の大手のステーキング事業者や米国の企業への集中)ので、「ほかに選びようのない、いちばんましなもの」という表現が当たっている。

## 決定

- **前提はチェーンではなく層の構造とする:** どの国も単独では支配できない**世界で共有する安全性の層**の上に、**国のルールの層**を置く。国の層は、その国のルールを持つ: 登録簿、デジタル円の送金ルール、自国の通貨で払える手数料、更新の手続き。
- **論文では2つの実装を比べる:** 日本が運営する**EthereumのL2**と、日本が運営する**Polkadotのパラチェーン**。両者がしていることは本質的に同じである。
- **国独自のL1は除外する。** 地域や陣営ごとのL1も追わない。
- **メインネットの選択は引き続き延期する。** コントラクトはチェーンに依存しない形(EVM)を保つ。PoCはローカルのチェーンで実行するので、ストーリーの結果はこの選択に左右されない。

## 結果

- **気づきのP7を書き直す:** 問題は手数料の収入がどこへ行くかではなく、誰がルールを決め、手数料がどう振る舞うかである。
- **論文の前に確かめること:**
  - パラチェーンのコードを強制的に置き換えるPolkadotのガバナンスの権限
  - パラチェーンで強制取り込みにあたる仕組み
  - 成熟したL2の更新の鍵の扱い(L2BEATの段階)
  - 2022年のOFACに従ったブロックの割合と、取り込みの遅れへの影響
  - BISのmBridgeとAgorá
- **未決の設計点**(BACKLOG):
  - 国が一方的にルールを書き換えられないよう、国の層の更新の鍵を誰が持つか
  - コレーターやシーケンサーを誰でも運営できるようにするか
- **「ほかの国」の段階につながる:** 国の層どうしの送金と、デジタル円の外国人による保有(保留中の論点2)は、その段階で議論する。
