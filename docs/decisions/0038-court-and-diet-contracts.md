# 0038. Separation of powers on-chain: a Court contract and a Diet contract replace grantable court roles and the administrator's parameter power

**Date:** 2026-12-13
**Status:** Accepted (provisional implementation). Follows [ADR 0037](0037-programmable-money-limits.md). Refines the court's part in [ADR 0031](0031-registered-address-transfer-rule.md) and [ADR 0032](0032-consistency-review-decisions.md) (suspension, the heavy path, corporate signer replacement). [ADR 0018](0018-judiciary-model.md) is unchanged: the court still has no role in the money itself.

## Context

After fixing `RegisteredJPY` ([ADR 0037](0037-programmable-money-limits.md)), Claude reported that the same kind of power remained around it:
- the court's part was a **role** in three contracts (`OfficialContractRegistry`: confirming and lifting suspensions; `SuccessorMigration`: approving the heavy path; `CorporateMultisig`: approving a signer replacement), and the administrators (総務省 for the registry and the migration contract) could grant that role to anyone;
- so 総務省 alone could suspend an address through a registrar, confirm the suspension with a "court" it appointed itself, approve the heavy path, and move the funds after the waiting period, while the suspended owner cannot veto;
- the Legal Affairs Bureau could grant the migrator role of `RealEstateToken` and `ShareToken` to anyone, and could call `forceTransfer` on any parcel by itself, citing a hash nobody checked;
- 総務省 could change the legal parameters (the cap) at will, although [ADR 0037](0037-programmable-money-limits.md) requires a law and a timelock.

The user (2026-12-13): the point is that **power must not concentrate in one holder**. Create a court contract that manages judgments, and let only the court contract make changes, based on those judgments. A structure that goes through the Diet's approval should be built in the same way. Not everything has to be implemented.

Claude proposed three scopes: (A) a Court contract only; (B) a Court contract and a Diet contract, with Diet members fixed at deployment; (C) also seating members from election results. **The user chose (B)**: it is enough that the paper shows the final design is meant to connect to elections.

## Decision

**`Court` contract** (`contracts/src/governance/Court.sol`):
- a judge proposes a judgment: the case reference, the hash of the judgment text, and the one call that carries it out;
- it takes effect when a **panel** (`threshold`) of judges currently in office has approved it; then anyone executes it. A dismissed judge's approval no longer counts;
- judges are appointed and dismissed, and the threshold set, **only by the Diet contract**.

**`Diet` contract** (`contracts/src/governance/Diet.sol`):
- a member proposes a bill: the hash of its text and the one call that carries it out;
- it passes with a **majority of members**, and anyone executes it **only after a public timelock**;
- provisional: members are fixed at deployment, and there is one chamber.

**Who may do what:**

| Action | Before | Now |
|---|---|---|
| Confirm or lift a suspension (registry) | holders of a court role that 総務省 grants | the Court contract only |
| Approve the heavy path (successor migration) | holders of a court role that 総務省 grants | the Court contract only |
| Approve a corporate signer replacement | holders of the registry's court role | the Court contract only |
| Forced transfer of real estate (judgment, auction, foreclosure, expropriation) | the Legal Affairs Bureau alone | the Court contract only |
| Move real estate or shares on a successor migration | holders of a migrator role the bureau grants | the migration contract, fixed at deployment |
| Change legal parameters (the cap, its period, the suspension window) | 総務省 | the Diet contract only, after its timelock |
| Appoint and dismiss judges | (no court contract) | the Diet contract only |

The Court and Diet addresses are fixed in the registry at deployment; other contracts read the court from the registry. No administrator can hand these powers to someone else.

**Result:** moving the funds of someone who has not consented now needs separate parties: a registrar (the municipality) proposes, a panel of judges approves, those judges were appointed by a Diet majority, and the migration's public waiting period passes.

## Consequences

- **A change from today's Japan,** stated in the paper: judges are appointed today by the Cabinet (lower-court judges from the Supreme Court's list), not by the Diet. Diet appointment is closer to US Senate confirmation. Expropriation is decided today by a prefecture's expropriation committee; here it also goes through the Court contract.
- **The final design connects to elections** (backlog): Diet members are seated from election results (the `Election` contract) rather than fixed at deployment, so that no single party seats them. Until then the provisional Diet has fixed members.
- **Remaining concentrations** (backlog):
  - 総務省 can still make any address a registrar, so it can register fake residents and suspend addresses of a kind. A suspension lapses unless the Court confirms it, so this alone moves no funds, but registrars should also be designated by law (the Diet) or by the registrar's own legal basis.
  - The migration contract's administrator lists asset contracts. A listed contract can move nothing by itself, but the list should be fixed or set by the Diet.
  - The VIP and exempt markers are roles 総務省 grants. Marking someone exempt or VIP takes nothing, but it changes the transfer rule for them.
  - One court for the whole state: no instances, no appeals; one Diet chamber.
- **Tests:** `test/utils/Institutions.sol` deploys a Diet (3 members, 7-day timelock) and a Court (3 judges, panel of 2); court actions in the existing tests now go through judgments. New tests: 総務省 cannot act as court or change parameters; one judge alone cannot execute; only the Diet appoints judges; a dismissed judge's approval stops counting; parameters change only after the timelock; non-members cannot propose. 68 tests pass. Story 01 deploys the registry without a Court or Diet (it uses neither).

---

# 0038. オンチェーンの三権分立: 誰にでも与えられる裁判所の役割と、管理者が値を変える権限を、裁判所コントラクトと国会コントラクトで置き換える(日本語)

**日付:** 2026-12-13
**ステータス:** Accepted(仮の実装)。[ADR 0037](0037-programmable-money-limits.md)に続く。[ADR 0031](0031-registered-address-transfer-rule.md)と[ADR 0032](0032-consistency-review-decisions.md)での裁判所の役割(停止、重い経路、会社の署名者の入れ替え)を補う。[ADR 0018](0018-judiciary-model.md)は変えない: 裁判所は、引き続きお金そのものには役割を持たない。

## 背景

`RegisteredJPY`を直した後([ADR 0037](0037-programmable-money-limits.md))、Claudeは、同じ種類の権限がその周りに残っていることを報告した:
- 裁判所の役割は、3つのコントラクトの**役割**だった(`OfficialContractRegistry`: 停止の確定と解除。`SuccessorMigration`: 重い経路の承認。`CorporateMultisig`: 署名者の入れ替えの承認)。管理者(登録簿と移転のコントラクトでは総務省)は、その役割を誰にでも与えられた。
- そのため総務省は単独で、登録者を通じてアドレスを停止し、自分で任命した「裁判所」で停止を確定し、重い経路を承認し、待機期間の後に資金を動かせた。停止された持ち主は拒否できない。
- 法務局は、`RealEstateToken`と`ShareToken`の移転の役割を誰にでも与えられ、誰も確かめないハッシュを示すだけで、単独でどの土地にも`forceTransfer`を実行できた。
- 総務省は法律で定める値(上限)を自由に変えられた。[ADR 0037](0037-programmable-money-limits.md)は法律とタイムロックを求めている。

ユーザー(2026-12-13): ポイントは、**特定の権利者に権限が集中しないこと**である。裁判所用のコントラクトを作って裁判の結果を管理し、その結果に基づいて、裁判所コントラクトだけが変更を加えられるようにする。国会の承認を経る構造も同様に組み込めるとさらに良い。すべてを実装する必要はない。

Claudeは3つの範囲を示した: (A) 裁判所コントラクトだけ。(B) 裁判所と国会のコントラクト。議員はデプロイ時に固定する。(C) 選挙の結果から議員を決めるところまで。**ユーザーは(B)を選んだ**: 最終設計が選挙と接続することまでを視野に入れていることが論文で理解されれば十分である。

## 決定

**`Court`コントラクト**(`contracts/src/governance/Court.sol`):
- 裁判官が判決を提案する: 事件の参照、判決文のハッシュ、それを実行する1つの呼び出し。
- 在任中の裁判官の**合議**(`threshold`人)が承認すると効力を持ち、その後は誰でも実行できる。解任された裁判官の承認は数えない。
- 裁判官の任命と解任、合議の人数の設定は、**国会コントラクトだけ**ができる。

**`Diet`コントラクト**(`contracts/src/governance/Diet.sol`):
- 議員が法案を提案する: 法案の文のハッシュと、それを実行する1つの呼び出し。
- **議員の過半数**で可決し、**公開のタイムロックの後にだけ**誰でも実行できる。
- 仮の形: 議員はデプロイ時に固定し、一院制とする。

**誰が何をできるか:**

| 操作 | 以前 | 今 |
|---|---|---|
| 停止の確定・解除(登録簿) | 総務省が与える裁判所の役割の持ち主 | 裁判所コントラクトだけ |
| 重い経路の承認(後継者への移転) | 総務省が与える裁判所の役割の持ち主 | 裁判所コントラクトだけ |
| 会社の署名者の入れ替えの承認 | 登録簿の裁判所の役割の持ち主 | 裁判所コントラクトだけ |
| 不動産の強制的な移転(判決、競売、抵当権の実行、収用) | 法務局が単独で | 裁判所コントラクトだけ |
| 後継者への移転での不動産・株式の移転 | 法務局が与える移転の役割の持ち主 | デプロイ時に固定した移転のコントラクト |
| 法律で定める値(上限、期間、停止の期限)の変更 | 総務省 | 国会コントラクトだけ。タイムロックの後 |
| 裁判官の任命と解任 | (裁判所コントラクトなし) | 国会コントラクトだけ |

裁判所と国会のアドレスはデプロイ時に登録簿に固定し、他のコントラクトは裁判所を登録簿から読む。どの管理者も、これらの権限を他の誰かに渡せない。

**結果:** 同意していない人の資金を動かすには、別々の主体が必要になった: 登録者(市区町村)が提案し、裁判官の合議が承認し、その裁判官は国会の過半数が任命しており、移転の公開の待機期間が過ぎること。

## 結果

- **今の日本からの変更**として論文に明記する: 今、裁判官を任命するのは国会ではなく内閣である(下級裁判所の裁判官は最高裁判所の名簿から)。国会による任命は、米国の上院の承認に近い。収用は今、都道府県の収用委員会が決めるが、ここでは裁判所コントラクトを通す。
- **最終設計は選挙とつながる**(BACKLOG): 議員はデプロイ時に固定するのではなく、選挙の結果(`Election`コントラクト)から決まり、単独の主体が議員を決めることはない。それまでの仮の国会は議員を固定する。
- **残る集中**(BACKLOG):
  - 総務省は今もどのアドレスでも登録者にできるので、偽の住民を登録し、その種類のアドレスを停止できる。停止は裁判所が確定しなければ失効するので、これだけでは資金は動かないが、登録者も法律(国会)か、登録者自身の法的な根拠で指定すべきである。
  - 移転のコントラクトの管理者は、資産のコントラクトを一覧に加える。一覧のコントラクトは単独では何も動かせないが、一覧は固定するか国会が定めるべきである。
  - 要人と例外の印は、総務省が与える役割である。印をつけても何も奪わないが、その人の送金ルールが変わる。
  - 国全体で裁判所は1つ: 審級も上訴もない。国会は一院。
- **テスト:** `test/utils/Institutions.sol`が国会(議員3人、タイムロック7日)と裁判所(裁判官3人、合議2人)をデプロイし、既存のテストの裁判所の操作は判決を通すようにした。新しいテスト: 総務省は裁判所として振る舞えず値も変えられない。裁判官1人だけでは実行できない。裁判官を任命できるのは国会だけ。解任された裁判官の承認は数えなくなる。値はタイムロックの後にだけ変わる。議員でない者は提案できない。68件のテストが通る。ストーリー01は裁判所も国会も使わないので、それらなしで登録簿をデプロイする。
