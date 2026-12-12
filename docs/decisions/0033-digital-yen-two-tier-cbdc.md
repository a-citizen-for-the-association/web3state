# 0033. The payment rail is the digital yen: a Bank of Japan retail CBDC distributed in two tiers, not private stablecoins

**Date:** 2026-12-12
**Status:** Accepted. Supersedes the taxation discussion's Issue 4 (["assume existing, externally issued JPY stablecoins … rejects … a CBDC"](../state-design/taxation/discussion-log.md)) and, in [ADR 0004](0004-taxation-payment-rail.md), [ADR 0020](0020-certified-address-stablecoin.md) and [ADR 0031](0031-registered-address-transfer-rule.md), every assumption that the money is a privately issued, FSA-licensed stablecoin. The transfer rule, the registry and the successor paths of those ADRs are unchanged; they now live in the digital yen.

## Context

From the start, the designs assumed "existing, externally issued JPY stablecoins such as JPYC or JPYSC", licensed by the Financial Services Agency, and recorded that the project rejects issuing its own currency "since that would amount to a CBDC". While re-examining story 01 (2026-12-12), the user restated the premise they had always meant:

- the money follows today's yen as closely as possible;
- banks are not allowed to issue their own digital means of payment;
- the Bank of Japan issues it and commercial banks distribute it; exchanges may swap it for cash.

Claude pointed out that this is a **retail central bank digital currency (CBDC) distributed in two tiers**, not a stablecoin, and that the earlier records used the wrong term:

- **Whose liability.** A stablecoin is a private company's liability, pegged to the yen and backed by reserves. Deposit tokens are a commercial bank's liability. A CBDC is the central bank's liability: it is the yen itself, so there is no peg and no reserve.
- **Two tiers.** This is how cash works today: banknotes are the Bank of Japan's liability, banks obtain them against their reserve accounts, and banks hand them out. A two-tier CBDC replaces the banknote with a token. The Bank of Japan's pilot (since 2023), the e-CNY and the digital euro proposals take this form.
- **"Today's yen" is mostly bank money.** About 120 trillion yen is cash, while M2 is about 1,200 trillion, created by banks when they lend. Following today's yen literally would mean bank-issued deposit tokens, which the user rejects. What the user means is "the same as cash".

The user confirmed the two-tier CBDC and made three choices (2026-12-12).

## Decision

- **The payment rail is the digital yen (デジタル円):** a token issued by the Bank of Japan, a liability of the Bank of Japan, and legal tender like cash. It pays no interest, like cash.
- **Two tiers.** The Bank of Japan issues digital yen only to banks, against their reserve accounts, and redeems it the same way. Banks, and licensed exchangers (including licensed crypto-asset exchanges), hand it out to people and corporations in exchange for cash, deposits or foreign currency, under [ADR 0031](0031-registered-address-transfer-rule.md)'s exchange rule. The Bank of Japan does not deal with individual users.
- **No holding cap in the main runs.** Salaries and all other payments land in digital yen. The comparison case, a holding cap with the excess swept into a bank deposit (the approach the ECB and the Bank of Japan assume), is recorded and analysed as the counter-argument, not run first.
- **Private yen stablecoins and bank deposit tokens may not be used for domestic payments**, the same off-chain rule that already applies to foreign stablecoins; holding them triggers enhanced monitoring. The registry's list of accepted tokens therefore holds only the digital yen.
- **The rules are set by law, and the current design is kept.** The Bank of Japan implements the transfer rule (registration check, cap on sending to unregistered addresses, zero for VIPs) in the digital yen as the law requires. `OfficialContractRegistry` stays with 総務省, and the heavy successor path stays with the municipality–court multisig. The Bank of Japan takes no part in individual transactions.
- **Banks remain.** They take deposits (people may deposit digital yen to earn interest), lend, and serve large-value transactions, where supervised bank credit creation may remain (findings P40).

## Consequences

- **The wording changes everywhere:** "stablecoin" means only private or foreign tokens; the project's money is the "digital yen". The contract `RegisteredJPY` keeps its name; the spec folder `docs/state-design/certified-stablecoin/` keeps its path so existing links work.
- **Credit creation (findings P40) no longer depends on reserves.** The conditions "fully backed" and "reserves that are not bank deposits" hold by construction. Without a holding cap, bank credit creation leaves the domain of ordinary people's transactions, and the Bank of Japan must supply base money directly instead.
- **Issuer-failure risk disappears** (findings P10). New risk: a fast "digital bank run", deposits moving into digital yen at once. Banks lose cheap retail funding, which is the main reason real central banks cap holdings.
- **Findings P4 (where the money ends up) and the list of several licensed stablecoins become moot.**
- **Open point: the Bank of Japan's independence.** The digital yen carries a narrowly scoped forced-transfer power (the heavy successor path) and transfer restrictions set by law. How this fits the Bank of Japan Act and central bank independence is recorded in the backlog.
- **Not changed:** story 01's tax and premium figures (they do not depend on the issuer), the transfer rule, the registry, the successor paths, and the contracts' behaviour.
- **Historical records are not rewritten.** Discussion logs and earlier ADRs keep the word "stablecoin" as it was used; their status lines point here.

---

# 0033. 決済レールはデジタル円: 民間のステーブルコインではなく、日本銀行が発行し二層構造で流通させるリテールCBDC(日本語)

**日付:** 2026-12-12
**ステータス:** Accepted。納税の議論の論点4([「JPYCやJPYSCのような既存の外部発行の円建てステーブルコインを前提とする……CBDCにあたるので退ける」](../state-design/taxation/discussion-log.md))を上書きする。[ADR 0004](0004-taxation-payment-rail.md)、[ADR 0020](0020-certified-address-stablecoin.md)、[ADR 0031](0031-registered-address-transfer-rule.md)のうち、お金が民間発行で金融庁認可のステーブルコインであるという前提をすべて上書きする。これらのADRの送金ルール、レジストリ、承継の手続きは変えず、デジタル円の中に置く。

## 背景

設計は当初から「JPYCやJPYSCのような、既存の外部発行の円建てステーブルコイン」(金融庁が認可)を前提にし、自前の通貨の発行は「CBDCにあたる」として退けると記録していた。ストーリー01を見直す中で(2026-12-12)、ユーザーはもともと意図していた前提を次のように言い直した:

- お金は、可能な限り今の円と同じ仕組みに従う。
- 銀行に独自のデジタルな決済手段の発行を許さない。
- 日本銀行が発行し、商業銀行が流通させる。取引所が現金と交換してもよい。

Claudeは、これはステーブルコインではなく**二層構造で流通させるリテールの中央銀行デジタル通貨(CBDC)**であり、これまでの記録は用語を誤っていたと指摘した:

- **誰の負債か。** ステーブルコインは民間の会社の負債で、円に連動し、裏付け資産を持つ。預金トークンは商業銀行の負債。CBDCは中央銀行の負債であり、円そのものなので、連動も裏付けもない。
- **二層構造。** 今の現金の仕組みと同じである。日本銀行券は日本銀行の負債で、銀行は日本銀行の当座預金と引き換えに受け取り、利用者に配る。二層構造のCBDCは、この札をトークンに置き換える。日本銀行の実証(2023年から)、デジタル人民元、デジタルユーロの案がこの形をとる。
- **「今の円」の大部分は銀行のお金である。** 現金は約120兆円、M2は約1,200兆円で、後者は銀行が貸し出すときに作る。今の円を文字どおり踏襲すると、銀行が発行する預金トークンになり、ユーザーはそれを退けている。ユーザーの意図は「現金と同じ」である。

ユーザーは二層構造のCBDCであることを確認し、3つを選んだ(2026-12-12)。

## 決定

- **決済レールはデジタル円とする:** 日本銀行が発行するトークンで、日本銀行の負債であり、現金と同じく法定通貨である。現金と同じく利子は付かない。
- **二層構造。** 日本銀行は、デジタル円を銀行にだけ、その当座預金と引き換えに発行し、償還も同じ形で行う。銀行と免許を受けた両替業者(登録を受けた暗号資産交換業者を含む)が、現金、預金、外貨と引き換えに人や法人に渡す。これは[ADR 0031](0031-registered-address-transfer-rule.md)の両替のルールに従う。日本銀行は個々の利用者とは取引しない。
- **主な実行では保有上限を設けない。** 給与もその他の支払いも、すべてデジタル円で受け取る。保有に上限を設け、超えた分を銀行預金に移す場合(欧州中央銀行や日本銀行が前提とする方式)は比較対象として記録し、反論として分析する。最初には実行しない。
- **民間の円建てステーブルコインと銀行の預金トークンは、国内の支払いに使えない。** すでに外国のステーブルコインに適用しているオフチェーンのルールと同じで、その保有は監視強化の対象とする。したがって、レジストリの受け入れるトークンの一覧にはデジタル円だけが載る。
- **ルールは法律で定め、今の設計を維持する。** 日本銀行は、法律のとおりに送金ルール(登録の照合、未登録アドレスへの送金の上限、要人は0)をデジタル円に実装する。`OfficialContractRegistry`は引き続き総務省が、重い承継の手続きは役所と裁判所のマルチシグが担う。日本銀行は個々の取引に関わらない。
- **銀行は残る。** 預金を受け入れ(人はデジタル円を預けて利子を得られる)、貸し出し、巨額の取引を担う。巨額の取引の領域では、監督された銀行の信用創造が残りうる(気づきP40)。

## 結果

- **あらゆる記述の用語が変わる:** 「ステーブルコイン」は民間や外国のトークンだけを指し、このプロジェクトのお金は「デジタル円」と呼ぶ。コントラクト`RegisteredJPY`の名前は変えない。仕様のフォルダ`docs/state-design/certified-stablecoin/`も、既存のリンクが切れないようパスを変えない。
- **信用創造(気づきP40)は、もう裏付け資産に左右されない。** 「完全な裏付け」と「銀行預金ではない裏付け資産」という条件は、仕組み上自動的に満たされる。保有上限がなければ、銀行の信用創造は普通の人の取引の領域から外れ、代わりに日本銀行が元のお金を直接供給する必要がある。
- **発行者の破綻リスクはなくなる**(気づきP10)。新しいリスクは、預金が一斉にデジタル円へ移る、速い「デジタルな取り付け騒ぎ」である。銀行は安定した安い個人預金を失う。現実の中央銀行が保有に上限をかける主な理由はこれである。
- **気づきP4(お金の行き先)と、認可された複数のステーブルコインの一覧は意味がなくなる。**
- **未決の論点: 日本銀行の独立性。** デジタル円は、範囲を絞った強制移転の権限(重い承継の手続き)と、法律で定める送金の制限を持つ。これが日本銀行法と中央銀行の独立性とどう両立するかは、BACKLOGに記録する。
- **変わらないもの:** ストーリー01の税と保険料の数字(発行者に依存しない)、送金ルール、レジストリ、承継の手続き、コントラクトの動作。
- **過去の記録は書き換えない。** 議論ログと過去のADRは、当時使った「ステーブルコイン」の語をそのまま残し、ステータス欄でこのADRを指す。
