# Architecture Decision Records (ADRs)

This directory records significant, hard-to-reverse decisions, in the order they were made, together with the reasoning at the time.

## Rules

- **Never edit an accepted ADR's decision after the fact.** If circumstances change, write a new ADR that supersedes it, and mark the old one's status as `Superseded by ADR-00NN`.
- Number sequentially: `0001-`, `0002-`, ...
- Use [`template.md`](template.md).
- Not every decision needs one — reserve these for things that are expensive to reverse (chain selection, contract module boundaries, data model, governance model, major dependency choices). Day-to-day implementation choices don't need an ADR.

## Index

| # | Title | Status |
|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted |
| [0002](0002-initial-stack-and-structure.md) | Initial stack and repository structure | Accepted |
| [0003](0003-resident-link-identity-model.md) | Resident-link identity model for citizenship/residency | Accepted |
| [0004](0004-taxation-payment-rail.md) | Taxation payment rail: direct, resident-initiated payments only, no dedicated contract | Accepted |
| [0005](0005-corporate-registration-model.md) | Corporate registration model: authority-issued, on-chain, officer-name-only NFT | Accepted |
| [0006](0006-passport-credential.md) | Passport credential: pure travel document, nationality verified off-chain | Accepted |
| [0007](0007-diploma-credential.md) | Diploma credential: reuses corporate registration, requires ResidentLink | Accepted |
| [0008](0008-license-credential.md) | License credential: single possession-only contract, suspension and revocation both burn | Accepted |
| [0009](0009-health-insurance-credential.md) | Health insurance credential: continuous status, multi-issuer-type trust reuse | Accepted |
| [0010](0010-employee-id-credential.md) | Employee ID credential: corporate-registration reuse, no ResidentLink dependency | Accepted |
| [0011](0011-vaccination-credential.md) | Vaccination credential: stateful coupon, three-party authorization | Accepted |
| [0012](0012-onchain-scope-philosophy.md) | On-chain scope philosophy: what to push on-chain, what to deliberately exclude | Accepted |
| [0013](0013-voting-model.md) | Voting model: threshold-decrypted homomorphic tallying, ResidentLink-based participation, generic election primitive | Accepted |
| [0014](0014-legislative-process-scope.md) | Legislative process scope: exclude the core, carve out petition signatures and roll-call records, adopt an on-chain value test | Accepted (partly superseded by 0015) |
| [0015](0015-political-donations-model.md) | Political donations model: receiving-side fund contracts, traceable donors without names, on-chain official-contract registry | Accepted |
| [0016](0016-direct-demand-petition-model.md) | Direct-demand petition model: per-demand contract, explicit eligible list, public signatures, count certification only | Accepted |
| [0017](0017-executive-document-anchoring-v1.md) | Executive v1: mandatory title-and-hash registration of approval documents; iterate after implementation | Accepted |
| [0018](0018-judiciary-model.md) | Judiciary: evidence and case-record anchoring, address identification for enforcement, token-juror arbitration excluded | Accepted |
| [0019](0019-treasury-model.md) | Treasury model: per-body treasury contracts, identified payees, public off-chain exits; "off-chain if it can be" | Accepted |
| [0020](0020-certified-address-stablecoin.md) | Certified-address JPY stablecoin: transfers only between state-certified addresses; frozen balances leave only to certified successors | Accepted (transfer rule superseded by 0031) |
| [0021](0021-vip-asset-disclosure.md) | VIP asset disclosure: no new contract; published address plus off-chain declarations with severe penalties | Accepted |
| [0022](0022-procurement-model.md) | Procurement model: commit–reveal sealed bidding, committed ceiling price, all bids public, one record per contract | Accepted |
| [0023](0023-subsidies-model.md) | Subsidies model: no new contract; on-chain transactions replace receipts; everything public | Accepted |
| [0024](0024-pension-model.md) | Pension model: no new contract; the contribution transfer is the record; employees pay their whole premium | Accepted |
| [0025](0025-benefits-model.md) | Benefits model: no new contract; one shared social-security budget code; consented income checks only | Accepted |
| [0026](0026-unemployment-insurance-model.md) | Unemployment insurance model: no new contract; pension, benefits and subsidies patterns combined; working while receiving made visible | Accepted |
| [0027](0027-remaining-scope-triage.md) | Remaining scope triage: design only high-value items now, put the rest on hold, add personal-data protection | Accepted |
| [0028](0028-personal-data-model.md) | Personal data model: a "don't hold it" law; prove instead of collect; anchor access logs | Accepted |
| [0029](0029-real-estate-registry-model.md) | Real estate registry model: the token is the right; owner plus agent to transfer; no parcel on-chain; no foreign ownership | Accepted |
| [0030](0030-securities-model.md) | Securities model: shares as tokens at holders' addresses; exchanges off-chain, brokers record the result on-chain; named beneficial owners | Accepted |
| [0031](0031-registered-address-transfer-rule.md) | Transfer rule for registered addresses: one address per resident and corporation; cumulative cap on sending to unregistered addresses; zero for VIPs | Accepted (provisional) |
| [0032](0032-consistency-review-decisions.md) | Cross-feature consistency review: decisions | Accepted |
| [0033](0033-digital-yen-two-tier-cbdc.md) | The payment rail is the digital yen: a Bank of Japan retail CBDC in two tiers, not private stablecoins | Accepted |
| [0034](0034-layered-chain-premise.md) | Chain premise: a globally shared security layer with a national rule layer on top; no national L1 | Accepted |
| [0035](0035-digital-yen-held-abroad.md) | Digital yen at unregistered addresses (incl. abroad): no holding cap; declaration threshold at the exchange gate; public monitoring of the total | Accepted |
| [0036](0036-no-yen-cash.md) | Yen cash is not kept; offline/disaster substitutes and today's elderly adopting the chain are out of scope | Accepted |
| [0037](0037-programmable-money-limits.md) | Programmable legal tender: a closed list of rules the digital yen may carry; values by law + timelock, the list by referendum; remaining risk stated | Accepted (for now) |
| [0038](0038-court-and-diet-contracts.md) | Separation of powers on-chain: Court contract (panel of judges) and Diet contract (majority + timelock) replace grantable court roles and the administrator's parameter power | Accepted (provisional) |
| [0039](0039-public-transactions-premise.md) | Addresses and transactions are public by premise; misuse of a known address-person link is punished by law | Accepted |
| [0040](0040-political-organizations-as-legal-persons.md) | Political organizations are legal persons by notification; money between them moves only as recorded spending and income | Accepted |
| [0041](0041-estate-division-by-asset.md) | The heavy path can divide an estate by asset | Accepted |
| [0042](0042-standing-gifts-from-each-person.md) | Standing monthly gifts are sent from each person's own address | Accepted |

---

# ADR(日本語)

このディレクトリには、後から覆すのにコストがかかる重要な決定を、決定した順番とその時点での理由とともに記録します。

## ルール

- **一度確定(Accepted)したADRの決定内容は後から書き換えない。** 状況が変わった場合は、それを上書き(supersede)する新しいADRを書き、古い方のステータスを `Superseded by ADR-00NN` にする。
- 番号は連番: `0001-`, `0002-`, ...
- [`template.md`](template.md) を使用する。
- 全ての決定にADRが必要なわけではない。後から覆すコストが高いもの(チェーン選定、コントラクトのモジュール境界、データモデル、ガバナンスモデル、主要な依存関係の選定)に限定する。日々の実装上の選択は不要。

## インデックス

上記の英語版のインデックスの表を参照(内容は同一)。
