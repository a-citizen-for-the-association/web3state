# Story 01 findings: an employee's year, tax computed from public data

**Status:** first run done (2026-12-05). Evidence: [`evidence/story-01-salary-year/`](evidence/story-01-salary-year/README.md). Direction: [`story-direction.md`](story-direction.md), step 1.

User decisions for this run: **no withholding** (the employer pays gross), and **(a)**: receipts from registered corporations are presumed income; the resident explains exceptions. The run was kept simple on purpose (one employer, rent, shopping, one refund). This list does not draw conclusions. It collects every difference and insight found, for the dialogue that builds the story.

Each item is marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration: inferred from the run, not tested).

Section 0 comes first because it holds the society-level shifts. It was added after the user pointed out that the first version missed the most important one: **banks drop out of ordinary people's money flows** (see "Why this was missed" in [`story-direction.md`](story-direction.md)).

## 0. Paradigm shifts: banks drop out of the flow

P1. [O] No bank took part in any of the year's 75 transfers: salary, rent, shopping, refund or tax. Each salary transfer cost 48,511 gas, paid to the chain (its validators or operator), not to a bank (`gasUsed` in `actions.jsonl`).
P2. [C] **Fee revenue moves from banks to the chain.** Today companies pay banks for every payroll and supplier transfer (often a few hundred yen per transfer to another bank). Municipalities also pay banks for collecting taxes and for acting as their designated bank (指定金融機関); banks have been raising these fees and some have withdrawn from the role. Here the employer paid salary and the treasury received tax directly. The cost per transfer becomes the chain fee: roughly a yen or less on today's low-cost chains, depending on the chain chosen.
P3. [C] **Bigger than fees: deposits.** The salary account is the base of a bank's cheap, stable retail deposits, which fund its loans, and net interest income is the main revenue of Japanese banks. If salaries land in wallets instead, retail deposits leave banks, their funding shrinks, and so does the credit they can create. Central-bank digital currency debates raise the same concern; holding limits have been proposed for a digital euro for this reason.
P4. [C] **Where the money ends up depends on the stablecoin's reserves.** If reserves are bank deposits (Japan's trust-type stablecoins must hold demand deposits), the money stays in banks, but as large deposits from a few issuers; banks lose the customer, not the funds. If reserves are government bonds, money shifts from bank credit to government finance. Either way, the interest on the reserves goes to the issuer, not to the holder (stablecoins generally pay no interest), so today's deposit margin moves from banks to stablecoin issuers. **Who may issue, and what backs it, becomes a central policy question for web3state.**
P5. [C] **The main bank's information monopoly ends.** Today the bank that receives the salary sees the person's cash flow and uses it for lending (housing loans) and cross-selling (cards, funds, insurance). Here anyone shown the address can see the income (items 18, 48). Any lender can compete, and credit assessment can use public data.
P6. [C] **Identity checks move from banks to the state.** Banks today carry the cost of identity checks and anti-money-laundering on account opening. Here identity is the municipality's `ResidentLink`. Banks' compliance cost falls, and so does their role as gatekeeper.
P7. [C] **Payment revenue may flow abroad.** Chain fees go to whoever runs the chain. If it is run from abroad, the revenue of the national payment infrastructure leaves the country. The choice of chain becomes economic policy, not only technology ([`architecture/blockchain.md`](../architecture/blockchain.md)).
P8. [C] **Payday can disappear.** When a transfer costs almost nothing, wages can be paid daily or continuously; monthly pay is partly a product of batch bank transfers. Combined with the running tax figure (item 7), tax could be settled per payment.
P9. [C] **Industries around bank payments shrink:** the interbank clearing network (全銀システム), payroll outsourcing, ATMs and cash logistics, branch networks, salary-advance services, and bank jobs. Companies' accounting work of matching bank statements to invoices is automated by the chain.
P10. [C] **New risks:** deposit insurance does not cover stablecoins, so holders bear the issuer's failure risk; withdrawals can be instant, so runs can be faster; monetary policy that works through bank lending may weaken.
P11. [C] **Today's precursors:** Japan has allowed salary payment to licensed fund-transfer accounts since April 2023 (給与のデジタル払い), and yen stablecoins began to be issued in 2025. web3state turns an option at the edge into the default.

## 1. How the year ran

1. [O] One ordinary year needed no tax-specific contract. The registry, resident and corporate registrations, the stablecoin and two treasuries were enough.
2. [O] The tax office computed the tax from public logs only: `Registered` events (which addresses are corporations or residents) and `Transfer` events. It did not read the actors' own action log.
3. [O] Paying tax was two plain transfers. The sender address identifies the taxpayer and the treasury address identifies the tax, so no payment slip (納付書) number is needed.
4. [O] The run is deterministic, so anyone, including A, can recompute the assessment from the chain and the published rules file.
5. [O] Ordinary life never touched the transfer cap of ADR 0031, because everyone involved was registered.

## 2. Resident tax and year-end adjustment

6. [O] The resident tax was fixed right after the year ended. The city did not have to wait for employers' salary reports (給与支払報告書, due 31 January today). A paid on 2028-01-15, about half a month after the year. Today resident tax is assessed in June of the following year and paid from June onwards, 6–17 months after the income was earned.
7. [O] The month-by-month view shows, at any month end, the tax on the income earned so far. For example, at the end of June 2027 the figures are income tax 10,200 and resident tax 74,500. Someone leaving their job in June would know exactly what they owe.
8. [C] This removes the root cause of the familiar problem of a heavy resident-tax bill in the year after leaving a job or losing income, as long as payment follows soon after. It also makes monthly pay-as-you-go possible.
9. [C] Income tax and resident tax came from the same data at the same moment. Today they run through separate channels: the tax office (withholding slips, tax returns) and the city (employers' salary reports). The duplicated reporting disappears.
10. [O] The employer did nothing tax-related all year. No withholding calculation, no monthly remittance of withheld tax, no year-end adjustment, no withholding slip (源泉徴収票), no salary report to each city.
11. [C] The real job of today's year-end adjustment is applying deductions (life insurance, dependants, housing loans). The run had none. That data is not on the chain, so deductions still need statements to the tax office, or tokenized insurance and loans (BACKLOG). The paperwork moves from the employer to the resident and the tax office. It does not disappear until that data is on the chain.
12. [C] For a simple employee, the tax return (確定申告) disappears. The tax office sends the result and the resident objects only if it is wrong, so filing becomes "assessed by default".

## 3. Employee A

13. [O] A received the full 300,000 every month, so A had more money to spend during the year than with withholding.
14. [O] A paid 283,100 at once in January, about 0.94 months of salary. A could afford it here because A's spending was modest (1,745,000 balance before paying).
15. [C] Without withholding, saving for tax becomes A's own responsibility. Today withholding works as forced saving. People with little savings risk being unable to pay.
16. [O] A made one statement (the refund). It is a small new burden, but it pointed at a real transaction, so the tax office could check it on the chain without paper receipts.
17. [C] A can check their own tax at any time, and can prove that the employer actually paid the salary. Evidence in unpaid-wage disputes is on the chain.
18. [C] A can prove income to a landlord or lender by showing their address, instead of a withholding slip or tax certificate. In the other direction, anyone who knows A's address can see A's salary (address exposure, noted briefly).

## 4. Employer X

19. [O] X's whole payroll job for the year was 12 transfers.
20. [C] This is a large cut in administrative cost, especially for small businesses.
21. [C] Payroll becomes visible. X's total payroll and each address's salary can be seen. This may push pay transparency forward, and it may also cause friction among employees and with competitors.
22. [C] Employers stop being tax collectors. The state loses one of today's most reliable collection channels: a few dependable withholding agents instead of many individuals.
23. [O] X's and Y's own income (sales) was not assessed. Corporate tax is outside this run.

## 5. Tax office and city

24. [O] Every resident was assessed in one pass. Both A and B appeared automatically, so assessing the whole population in one batch is feasible.
25. [O] Matching payments to taxpayers was automatic, by sender address and treasury.
26. [C] The cost of collecting and matching statutory reports disappears. New work appears: handling residents' statements and maintaining the presumption rule.
27. [C] The assessment can be addressed to the resident's address. The name is needed only for notices and for collecting from someone who does not pay.
28. [C] Wage statistics for the whole population become available monthly, without surveys.
29. [C] The risk of unpaid tax moves from a few employers to many individuals. The balance is visible, so the collectible amount is known, but seizing stablecoin requires a mechanism that has not been designed.

## 6. Other people

30. [O] Landlord B's 960,000 of rent is visible on the chain, but rule (a) did not count it, so B's assessment was 0. The data exists; the rule does not capture it. Today rent income also depends on B filing a return.
31. [C] Regular payments from residents to residents (the same 80,000 every month) are easy to spot afterwards. The tax office could flag them for review, in line with "check afterwards".
32. [O] Anyone can see that A's address pays Y every week. Y's sales from residents can also be seen.
33. [C] From one known address, the addresses of A's employer, landlord and supermarket follow. A person's economic network becomes visible from a single address (address exposure, noted briefly).

## 7. The presumption rule (a)

34. [O] It handled the refund with a one-line statement and a transaction hash.
35. [O] The chain shows that money came from a corporation. It does not show whether it was salary, a fee, a refund, an insurance payout or a loan.
36. [C] Corporate receipts that are not income: refunds, insurance payouts, loans, sales of used goods to a company, expense reimbursements, and cash exchange through a licensed exchanger that is a registered corporation. The exchanger case would make every cash exchange look like income. The registry's existing exempt mark (ADR 0031) would let the tax office exclude those senders.
37. [C] The type of income (salary, business, miscellaneous) cannot be told from the transfer. It matters because the employment income deduction (給与所得控除) applies only to salary. A freelancer paid by companies would wrongly get it.
38. [C] Income not from corporations is not captured: rent or fees from individuals, income from abroad, and cash.
39. [O] The effect was tiny. The 5,000 refund changed income tax by 100 yen and resident tax by 300 yen. [C] A de minimis threshold could save both sides the trouble of a statement.

## 8. The implementation

40. [O] No new contract was needed. The tax office is an off-chain application, consistent with ADR 0004 and "off-chain if possible".
41. [O] The kind of each account was rebuilt from registry events. This was enough.
42. [O] 92 transactions for a whole year ran in about 30 seconds on a local chain.
43. [C] The tax rules are data (`tax_rules.json`). Publishing the rules and the code would make "tax computation as public code": anyone could verify any assessment.

## 9. New good mechanisms that become possible (candidates, not decisions)

44. A running tax figure shown in the wallet.
45. Automatic tax set-aside, or monthly pay-as-you-go.
46. Assessment right after the year ends, for resident tax too.
47. The assessment's hash anchored on the chain (`AnchorRegistry`), so A can verify it was not changed later.
48. Proof of income by address, for renting or borrowing.
49. Real-time wage statistics.
50. Benefits targeted using on-chain income (links to step 3: the poor).
51. Proof of wage payment for unpaid-wage disputes.
52. Review flags for regular resident-to-resident receipts.

## 10. Bad points

53. Without withholding there is a cash shock in January and a risk of unpaid tax.
54. The burden of explaining exceptions moves to residents, and disputes over the presumption become possible.
55. Pay becomes visible, and a person's network becomes visible from one address (noted briefly).
56. Deductions are not on the chain, so paperwork remains.
57. Fairness. Income on the chain is fully visible, but income off the chain (cash, abroad, unregistered) is not. Ordinary employees become the most transparent taxpayers.
58. Tax depends on the registry being correct. An unregistered or wrongly registered company changes the result.
59. The tax rules themselves are as complex as today. Only the data collection changed.

## 11. Not covered by this run (for the next steps)

- Social insurance (pension, health). Without withholding, how are premiums paid and deducted?
- Changing jobs, several employers, side jobs, bonuses.
- Moving to another city during the year (today the city of residence on 1 January taxes the year).
- Dependants and family.
- Refunds or corrections after the assessment.
- Corporate tax for X and Y, and consumption tax on Y's sales.
- Landlord B's tax.
- Handling of unpaid tax.

---

# ストーリー01の気づき: 会社員の1年と、公開データからの税額計算(日本語)

**状況:** 1回目の実行を完了(2026-12-05)。エビデンス: [`evidence/story-01-salary-year/`](evidence/story-01-salary-year/README.md)。方向性: [`story-direction.md`](story-direction.md)の第1段階。

この実行でのユーザーの決定は2つです。**源泉徴収なし**(会社は額面で払う)と、**(a)**: 登録法人からの入金は所得と推定し、例外は本人が説明する。実行内容は、あえて単純にしました(勤務先1社、家賃、買い物、返金1回)。この一覧では結論を出しません。ストーリーを対話で組み立てるために、見つかった違いと気づきをすべて集めています。

各項目には、**[観察]**(実行で確認でき、エビデンスで裏付けられるもの)か、**[考察]**(実行から推し量ったもので、試してはいないもの)の印を付けています。

社会全体に関わる変化を集めた第0節を先頭に置きます。最初の版では最も重要な点が漏れていたと、ユーザーから指摘を受けて追加しました。その点とは、**普通の人のお金の流れから銀行が外れる**ことです(漏れた原因は[`story-direction.md`](story-direction.md)の「見落としの原因」を参照)。

## 0. パラダイムシフト: お金の流れから銀行が外れる

P1. [観察] 1年間の送金75件(給与、家賃、買い物、返金、納税)のどれにも、銀行は関わりませんでした。給与の送金1回にかかったガスは48,511で、手数料は銀行ではなくチェーン(バリデーターや運営者)に払われました(`actions.jsonl` の `gasUsed`)。
P2. [考察] **手数料収入が、銀行からチェーンへ移ります。** 今、企業は給与や取引先への振込のたびに銀行へ手数料を払っています(他行宛てでは1件数百円のことが多い)。市区町村も、税の収納や指定金融機関の業務に対して銀行へ手数料を払っています。この手数料は引き上げが続き、指定金融機関から撤退する銀行も出ています。今回は、会社は給与を直接払い、公金口座は税を直接受け取りました。1件あたりのコストはチェーンの手数料になり、選ぶチェーンにもよりますが、今の低コストなチェーンなら1円程度かそれ以下です。
P3. [考察] **手数料より大きいのは預金です。** 給与口座は、銀行にとって安くて安定した個人預金の基盤です。その預金で貸出をまかない、日本の銀行の主な収益は預金と貸出の利ざやです。給与が銀行ではなくウォレットに入れば、個人預金が銀行から出ていき、資金の調達が細り、銀行が生み出せる信用も縮みます。中央銀行デジタル通貨の議論でも同じ懸念があり、デジタルユーロではこの理由から保有上限が提案されています。
P4. [考察] **お金の行き先は、ステーブルコインの裏付け資産で決まります。** 裏付けが銀行預金なら(日本の信託型ステーブルコインは要求払預金で保有する必要がある)、お金は銀行に残りますが、少数の発行体からの大口預金という形になります。銀行が失うのは資金ではなく顧客です。裏付けが国債なら、お金は銀行の信用から国の財政へ移ります。どちらの場合も、裏付け資産の利息は保有者ではなく発行体が受け取るので(ステーブルコインは一般に利息を払わない)、今の預金の利ざやは銀行からステーブルコインの発行体へ移ります。**誰が発行してよいか、何で裏付けるかが、web3stateの中心的な政策課題になります。**
P5. [考察] **メインバンクの情報の独占が終わります。** 今は、給与を受け取る銀行がその人のお金の流れを見て、貸出(住宅ローン)や他の商品(カード、投資信託、保険)の販売に使っています。ここでは、アドレスを示された人なら誰でも収入が分かります(項目18、48)。どの貸し手でも競争に加われ、審査に公開データを使えます。
P6. [考察] **本人確認が、銀行から国へ移ります。** 今は、口座開設時の本人確認とマネーロンダリング対策の費用を銀行が負っています。ここでは、本人確認は市区町村の `ResidentLink` です。銀行の管理コストは下がりますが、門番としての役割もなくなります。
P7. [考察] **決済の収益が海外へ流れるおそれがあります。** チェーンの手数料は、チェーンを運営する者に入ります。海外で運営されていれば、国の決済インフラの収益が国外へ出ていきます。チェーンの選択は、技術だけでなく経済政策の問題になります([`architecture/blockchain.md`](../architecture/blockchain.md))。
P8. [考察] **給料日がなくなりえます。** 送金にほとんど費用がかからなければ、給与を毎日、あるいは連続的に払えます。月1回の給与は、銀行の一括振込の産物という面もあります。その時点の税額の表示(項目7)と組み合わせれば、支払いのたびに税を精算することもできます。
P9. [考察] **銀行の決済まわりの産業が縮みます。** 全銀システム、給与計算の代行、ATMと現金の輸送、支店網、給与前払いサービス、銀行の雇用です。企業の経理での、入金と請求の照合作業(消込)も、チェーンで自動化されます。
P10. [考察] **新しいリスク:** 預金保険はステーブルコインを守らないので、発行体が破綻したときのリスクは保有者が負います。引き出しが即時なので、取り付けがより速く起こりえます。銀行の貸出を通じて効く金融政策が弱まるおそれがあります。
P11. [考察] **今の世界での前触れ:** 日本では2023年4月から、資金移動業者の口座への給与の支払い(給与のデジタル払い)が認められ、2025年には円建てステーブルコインの発行が始まりました。web3stateは、今は端にある選択肢を、標準にします。

## 1. 1年の流れ

1. [観察] 普通の1年に、税専用のコントラクトは要りませんでした。登録簿、住民登録、法人登録、ステーブルコイン、2つの公金口座で足りました。
2. [観察] 税務署は公開ログだけで税額を計算しました。使ったのは `Registered` イベント(どのアドレスが法人か住民か)と `Transfer` イベントです。登場人物自身の行動記録は読んでいません。
3. [観察] 納税は、普通の送金2回でした。送金元のアドレスで納税者が分かり、送金先の公金口座で税目が分かるので、納付書の番号は要りません。
4. [観察] 実行は決定的です。そのため、Aを含め誰でも、チェーンと公開された税率表から税額を計算し直せます。
5. [観察] 関係者が全員登録済みなので、普通の暮らしでADR 0031の送金上限に一度も触れませんでした。

## 2. 住民税と年末調整

6. [観察] 住民税は、年が明けた時点で確定しました。市は、会社からの給与支払報告書(今は1月31日が期限)を待つ必要がありません。Aは2028-01-15、年の終わりから約半月後に払いました。今は、住民税は翌年6月に決まって6月から払うので、所得を得てから6〜17か月後になります。
7. [観察] 月ごとの表で、どの月末でも「その時点までの所得にかかる税額」が分かります。たとえば2027年6月末の時点では、所得税10,200円、住民税74,500円です。6月に退職する人は、いくら払えばよいかが正確に分かります。
8. [考察] これで「退職した翌年や収入が減った年に、重い住民税が来る」という問題の根本原因がなくなります。ただし、納付がすぐ後に続くことが条件です。月ごとに払う方式も可能になります。
9. [考察] 所得税と住民税が、同じデータから同じ時点で計算されました。今は、税務署(源泉徴収票・確定申告)と市(給与支払報告書)の別々の経路です。この二重の報告がなくなります。
10. [観察] 会社は1年間、税に関することを何もしませんでした。源泉徴収の計算、毎月の納付、年末調整、源泉徴収票の作成、各市への給与支払報告書の提出が、どれも要りません。
11. [考察] 今の年末調整の本当の役割は、控除(生命保険料、扶養、住宅ローン)を反映することです。今回の実行には控除がありませんでした。そうした情報はチェーン上にないので、控除には税務署への申出か、保険やローンのトークン化(BACKLOG)が必要です。書類の手間は、会社から「本人と税務署の間」へ移るだけです。情報がチェーンに載るまでは、なくなりません。
12. [考察] 単純な会社員なら、確定申告がなくなります。税務署が結果を送り、本人は間違っているときだけ異議を出す。つまり「初めから決まっている申告」になります。

## 3. 会社員A

13. [観察] Aは毎月30万円をそのまま受け取ったので、源泉徴収がある場合より、年の途中で使えるお金が多くなりました。
14. [観察] Aは1月に283,100円を一度に払いました。給与の約0.94か月分です。今回は支出が控えめだったので払えました(納税前の残高は1,745,000円)。
15. [考察] 源泉徴収がないと、税のために貯めておくのはA自身の責任になります。今は源泉徴収が強制的な貯金の役割を果たしています。貯金が少ない人は払えないおそれがあります。
16. [観察] Aは1回だけ申出(返金)をしました。小さな新しい負担ですが、実在する取引を指しているので、税務署は紙の領収書なしでチェーン上で確認できました。
17. [考察] Aはいつでも自分の税額を確かめられ、会社が本当に給与を払ったことも証明できます。未払い賃金の争いでも、証拠はチェーン上にあります。
18. [考察] Aは、源泉徴収票や課税証明書の代わりに、アドレスを示して大家や貸し手に収入を証明できます。逆に、Aのアドレスを知る人には給与が見えます(アドレスが知られる点として、簡単に触れるにとどめます)。

## 4. 勤務先X

19. [観察] Xの1年間の給与事務は、送金12回だけでした。
20. [考察] 事務コストが大きく減ります。特に小さな会社で効果が大きいです。
21. [考察] 給与が見えるようになります。Xの給与総額も、アドレスごとの給与も分かります。給与の透明化が進むかもしれませんし、従業員どうしや競合との間であつれきを生むかもしれません。
22. [考察] 会社が税の徴収役でなくなります。国は、今いちばん確実な徴収の経路(少数の信頼できる源泉徴収義務者)を失い、多数の個人から集めることになります。
23. [観察] XとY自身の所得(売上)には課税していません。法人税は今回の範囲外です。

## 5. 税務署と市

24. [観察] 全住民を1回の処理で計算しました。AもBも自動的に対象になったので、全人口を一括で計算することもできます。
25. [観察] 納付と納税者の照合は、送金元のアドレスと公金口座で自動的にできました。
26. [考察] 法定調書を集めて照合するコストがなくなります。代わりに、住民からの申出への対応と、推定ルールの維持という新しい仕事が生まれます。
27. [考察] 税額の通知は、住民のアドレス宛てにできます。名前が必要なのは、通知の送付と、払わない人からの徴収のときだけです。
28. [考察] 調査をしなくても、全人口の賃金統計が毎月得られます。
29. [考察] 未納のリスクが、少数の会社から多数の個人へ移ります。残高は見えるので徴収できる額は分かりますが、ステーブルコインを差し押さえる仕組みはまだ設計していません。

## 6. ほかの人々

30. [観察] 大家Bの家賃収入96万円はチェーン上で見えますが、ルール(a)では数えないので、Bの税額は0円でした。データはあるのに、ルールが拾っていません。今も、家賃収入はBの確定申告頼みです。
31. [考察] 住民から住民への定期的な入金(毎月同じ8万円)は、あとから簡単に見つかります。「あとから確認する」の方針に沿って、税務署が確認の対象にできます。
32. [観察] Aのアドレスが毎週Yに払っていることは、誰にでも見えます。住民からのYの売上も見えます。
33. [考察] アドレスを1つ知ると、勤務先・大家・スーパーのアドレスまでたどれます。1つのアドレスから、その人の経済的なつながりが見えます(アドレスが知られる点として、簡単に触れるにとどめます)。

## 7. 推定ルール(a)

34. [観察] 返金は、1行の申出と取引ハッシュで処理できました。
35. [観察] チェーンから分かるのは「法人からの入金」ということだけです。給与・報酬・返金・保険金・借入金のどれかは分かりません。
36. [考察] 法人からの入金でも所得でないものには、返金、保険金、借入金、会社への中古品の売却、経費の立替精算、そして登録法人である交換業者を通じた現金の交換があります。交換業者の場合は、現金を交換するたびに所得に見えてしまいます。登録簿にすでにある免除の印(ADR 0031)を使えば、税務署はその送金元を除外できます。
37. [考察] 所得の種類(給与・事業・雑)は、送金からは分かりません。給与所得控除は給与にしか使えないので、この違いは重要です。会社から報酬を受けるフリーランスに、誤って給与所得控除が適用されてしまいます。
38. [考察] 法人以外からの所得は拾えません。個人からの家賃や報酬、海外からの所得、現金がこれに当たります。
39. [観察] 影響はごく小さく、5,000円の返金で変わったのは所得税100円、住民税300円でした。[考察] 少額なら申出を不要にする基準を設ければ、双方の手間が省けます。

## 8. 実装について

40. [観察] 新しいコントラクトは要りませんでした。税務署はチェーン外のアプリで、ADR 0004と「できるだけオフチェーン」の方針に合っています。
41. [観察] 各アドレスの種類は、登録簿のイベントから組み立て直せました。これで足ります。
42. [観察] 1年分の92件の取引は、ローカルのチェーンで約30秒で実行できました。
43. [考察] 税率表はデータ(`tax_rules.json`)です。税率表と計算コードを公開すれば「税額計算を公開コードにする」ことができ、誰でもどの税額でも検証できます。

## 9. 新しく作れる良い仕組み(候補であり、決定ではない)

44. ウォレットに、その時点の税額を常に表示する。
45. 税の自動積立、または毎月の納付。
46. 年が明けたらすぐ税額を確定する。住民税も同じ。
47. 税額通知のハッシュをチェーンに記録し(`AnchorRegistry`)、あとで書き換えられていないことをAが確かめられるようにする。
48. 賃貸や借入のときに、アドレスで収入を証明する。
49. 賃金統計をリアルタイムで得る。
50. チェーン上の所得をもとに、給付を的確に届ける(第3段階の貧困層につながる)。
51. 未払い賃金の争いで、給与を払った証明に使う。
52. 住民から住民への定期的な入金に、確認の印を付ける。

## 10. ダメな点

53. 源泉徴収がないので、1月にまとまった支払いが来て、未納のリスクがある。
54. 例外を説明する負担が住民に移り、推定をめぐる争いが起こりうる。
55. 給与が見え、1つのアドレスからその人のつながりが見える(簡単に触れるにとどめます)。
56. 控除の情報はチェーン上にないので、書類の手間が残る。
57. 公平性。チェーン上の所得はすべて見えるが、チェーン外の所得(現金、海外、未登録)は見えない。普通の会社員が、いちばん透明な納税者になってしまう。
58. 税額が登録簿の正しさに左右される。未登録の会社や誤って登録された会社があると、結果が変わる。
59. 税のルール自体は今と同じくらい複雑なまま。変わったのはデータの集め方だけ。

## 11. 今回の範囲外(次の段階のために)

- 社会保険(年金・健康保険)。源泉徴収がない場合、保険料はどう払い、どう控除するのか。
- 転職、複数の勤務先、副業、賞与。
- 年の途中での転居(今は1月1日に住んでいる市がその年の分を課税する)。
- 扶養家族。
- 税額が決まった後の返金や訂正。
- XとYの法人税、Yの売上にかかる消費税。
- 大家Bの税。
- 未納への対応。
