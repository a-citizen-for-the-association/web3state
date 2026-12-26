# Story 06 findings: people across borders — 10,000 residents and a movement in a country without the mechanism

**Status:** first run, 2026-12-26. Evidence: [`evidence/story-06-across-borders/`](evidence/story-06-across-borders/README.md). Storyline set with the user the same day ([`story-direction.md`](story-direction.md), step 4, scene 5): cross-border problem-solving built by people, to test the possibility of people-led rather than politics-led diplomacy. Decisions: the recipients' country B has no web3state mechanisms; amounts are people-scale, so the cap stays as it is; gifts go from each person's own address ([ADR 0042](../decisions/0042-standing-gifts-from-each-person.md)); country B's side is a stand-in for the user's next project, community network. Items are marked **[O]** (observed in the run, backed by the evidence files) or **[C]** (consideration, not tested).

## The claim

People in different countries can already meet and work together on climate change or the Global South through X and other tools. What is hard today is moving money between them. With web3state, many people can each give a little across a border, under today's rules, and everyone can see where it went. If 10,000 people in country A each give 1,000 yen a month to a movement of 20,000 people in country B, that is 10 million yen a month, which, with the difference in prices between the countries, is enough to strengthen a people's movement.

## A. Today's version

| Step | Today | Intermediaries |
|---|---|---|
| Sending 1,000 yen abroad | Bank remittance fees in Japan are typically several thousand yen per transfer (to be confirmed), more than the gift itself; remittance companies charge on average about 6% worldwide (to be confirmed) | Banks, correspondent banks, remittance companies |
| Many small donors, one cause | Donation platforms take a fee and pay out only to recipients they can serve; many countries are not served | Platforms, payment companies |
| Getting it to a community without bank access | Through an NGO, which keeps a share for its costs and decides how it is used | NGOs |
| Seeing where it went | The NGO's annual report | — |

## 1. Observed in the run

C1. [O] **10,000 residents, each from their own address, every month.** 10,000 residents of country A pledged 1,000 yen a month to the community's address in country B. On the 5th of each month a keeper collected every pledge in batches of 400; each gift left the member's own address (`across_borders.md`).
C2. [O] **The cap never touched the movement.** No member sent more than 1,000 yen a month to an unregistered address, against a cap of 100,000 per 30 days. In 2027, **119,100 gifts, 119,100,000 yen** reached the community: 10,000,000 yen a month from January to June, 9,850,000 from July.
C3. [O] **People come and go without breaking anything.** 100 members cancelled in July and were not collected again; 50 members ran out of money after June and their gifts failed one by one, recorded, without stopping anyone else's.
C4. [O] **The community decided and paid, in the open.** In February and August the community's members voted on eight project proposals (forest, solar, water, school, a community hall). Seven passed; 74,000,000 yen was paid to the project leads, and 23,000,000 yen was changed into local currency at an exchanger in B. Every receipt, vote and payment is on the chain (`community_votes.md`).
C5. [O] **The stand-in cannot tell people apart.** The community hall proposal passed 115 to 105. Twenty of its yes votes came from addresses one person controls, which the coordinators had added without being able to verify. Without them it would have failed 95 to 105. This is the gap web3state's resident registration closes on the country A side, and what community network must close on the country B side.
C6. [O] **The total abroad is a public figure.** At the end of the year 119,100,000 yen sat at unregistered addresses (the community, its project leads, the exchanger), an indicator anyone can compute (ADR 0035).
C7. [O] **Cost.** About 63,000 gas per gift collected in batches, about 1.3 times a plain transfer (48,580 in story 01); on today's low-cost chains, on the order of a yen.

## 2. What this makes possible [C]

C8. **Small cross-border gifts become possible at all.** Today a 1,000-yen gift abroad costs more than it gives. Here it costs about as much as a domestic transfer. The unit of international solidarity can become the individual and the month, not the institution and the year.
C9. **Many people, not big money.** The per-sender cap, designed to stop a single person moving large sums out unseen, does not stand in the way of thousands of people each giving a little. The rules that guard against capital flight and the rules that let people help each other turn out to be the same rules.
C10. **Accountability without an intermediary.** The donors in A can see, without any report, that their gifts arrived, what the community decided and who was paid. The community keeps the decision; no NGO in between takes a share or decides for it.
C11. **People-led international cooperation.** Citizens of two countries fund and steer a project together, directly, with a public record. Treaties stay with states, but cooperation of this kind can complement them and, at scale, move them (people-to-people diplomacy).
C12. **The bridge is needed where the state's mechanism is missing.** On B's side the movement needs its own way to know that one member is one person. Until such countries have web3state's registries, a smaller community mechanism has to do it: the role the user's community network is meant to play.

## 3. New challenges, in three kinds

**(1) Premises chosen by this project**
- Gifts to unregistered addresses are capped per sender (ADR 0031); people-scale support fits under the cap, large single transfers do not, by design.

**(2) Design tasks with known patterns**
- **Spending in B:** the community and its leads need a local exchanger or merchants that accept the digital yen; the exchanger's payouts are off-chain here.
- **Collection cost:** batches of 400 per transaction; larger batches or an on-chain schedule lower the overhead further.
- **Pledges to many recipients:** a member supporting several movements is still within the cap at people-scale amounts; the cap is checked per gift, and a gift over it fails alone.

**(3) Genuinely open risks**
- **One person, many addresses, in country B** (C5): without a registry, votes can be bought or faked. This is the first problem for community network.
- **Money that leaves the chain in B:** once changed into local currency, its use is visible only through the community's own reports.

## 4. Not covered by this run

- Country A residents voting on the community's projects (here only B's members voted).
- Scenes 1–4 of step 4 (remittances, trade, two-country tax, aid).
- Exchange rates and the value of 10 million yen in country B.

---

# ストーリー06の気づき: 国境を越える人々 — 1万人の住民と、仕組みのない国の運動(日本語)

**ステータス:** 最初の実行、2026-12-26。エビデンス: [`evidence/story-06-across-borders/`](evidence/story-06-across-borders/README.md)。筋書きは同日にユーザーと決めた([`story-direction.md`](story-direction.md)、第4段階、場面5): 人々が作る国境を越えた課題解決で、政治主導ではなく民衆主導での外交の可能性を検証する。決定: 支援を受ける国Bはweb3stateの仕組みを持たない。金額は民衆レベルなので、上限はそのまま。支援は一人一人のアドレスから送る([ADR 0042](../decisions/0042-standing-gifts-from-each-person.md))。国B側は、ユーザーの次の取り組みcommunity networkの代わりの印で置く。各項目には**[観察]**(実行で観察し、エビデンスのファイルで裏付けたもの)か**[考察]**(検証していないもの)の印を付ける。

## 主張

違う国の人々は、今でもXなどのツールで出会い、気候変動やグローバルサウスの問題に一緒に取り組める。今難しいのは、その間でお金を動かすことである。web3stateがあれば、多くの人がそれぞれ少しずつ、今のルールのまま国境を越えて出し合い、その行き先を誰でも見られる。国Aの1万人が、国Bの2万人の運動に一人月1,000円を出せば、月1,000万円になる。国の間の物価の差を考えれば、民衆の運動を強めるのに十分である。

## A. 今の社会では

| 段階 | 今 | 間に入る者 |
|---|---|---|
| 1,000円を海外に送る | 日本の銀行の海外送金の手数料は、ふつう1回数千円(要確認)で、支援そのものより高い。送金業者の手数料は世界平均で約6%(要確認) | 銀行、コルレス銀行、送金業者 |
| 多くの小口の支援者が1つの目的に | 寄付のプラットフォームが手数料を取り、扱える相手にしか払い出さない。扱われない国も多い | プラットフォーム、決済会社 |
| 銀行を使えない地域に届ける | NGOを通し、NGOが費用の分を取り、使い道を決める | NGO |
| 行き先を確かめる | NGOの年次報告 | — |

## 1. 実行で観察したこと

C1. [観察] **1万人の住民が、それぞれ自分のアドレスから、毎月。** 国Aの1万人の住民が、国Bのコミュニティのアドレスに月1,000円を約束した。毎月5日に集金役が400件ずつまとめてすべての約束を集め、どの支援も参加者自身のアドレスから出た(`across_borders.md`)。
C2. [観察] **上限は運動にまったく触れなかった。** 未登録のアドレスに月1,000円を超えて送った参加者はいない。上限は30日で10万円である。2027年に、**119,100件、1億1,910万円**がコミュニティに届いた。1〜6月は月1,000万円、7月からは月985万円。
C3. [観察] **人が抜けても、何も壊れない。** 7月に100人が解約し、その後は集められなかった。50人は6月の後にお金が尽き、その人たちの支援は1件ずつ失敗として記録されたが、ほかの人の支援は止まらなかった。
C4. [観察] **コミュニティは、公開の場で決め、払った。** 2月と8月に、コミュニティの参加者が8つのプロジェクトの提案(植林、太陽光、水、学校、集会所)に投票した。7つが可決され、7,400万円がプロジェクトの責任者に払われ、2,300万円が国Bの両替業者で現地の通貨に替えられた。受け取り、投票、支払いのすべてがチェーンにある(`community_votes.md`)。
C5. [観察] **代わりの仕組みは、人を見分けられない。** 集会所の提案は115対105で可決された。賛成のうち20票は、1人が持つアドレスからで、世話役は確かめられないまま参加者に加えていた。この20票がなければ、95対105で否決されていた。国A側ではweb3stateの住民登録がふさいでいる穴であり、国B側ではcommunity networkがふさがなければならない穴である。
C6. [観察] **国外の総額は公開の数字である。** 年末に1億1,910万円が未登録のアドレス(コミュニティ、プロジェクトの責任者、両替業者)にあり、誰でも計算できる指標になっている(ADR 0035)。
C7. [観察] **費用。** まとめて集めた支援1件あたり約63,000ガスで、ただの送金(ストーリー01で48,580)の約1.3倍。今の手数料の安いチェーンなら1円程度の桁である。

## 2. これで可能になること [考察]

C8. **国境を越える小さな支援が、そもそも可能になる。** 今、海外への1,000円の支援は、渡す額より費用が高い。ここでは国内の送金とほぼ同じ費用である。国際的な連帯の単位が、組織と1年から、個人と1か月になりうる。
C9. **大きなお金ではなく、多くの人。** 送り手ごとの上限は、1人が大きな額を黙って国外に出すのを止めるためのものだが、何千人もがそれぞれ少しずつ出すことは妨げない。資本の流出を防ぐルールと、人々が助け合えるようにするルールが、同じルールだった。
C10. **仲介者なしの説明責任。** 国Aの支援者は、報告書なしに、支援が届いたこと、コミュニティが何を決めたか、誰に払われたかを見られる。決めるのはコミュニティのままで、間に入って取り分を取ったり代わりに決めたりするNGOはいない。
C11. **民衆主導の国際協力。** 2つの国の市民が、直接、公開の記録とともに、一緒にプロジェクトに資金を出し、舵を取る。条約は国に残るが、この種の協力は国の外交を補い、大きくなれば動かしうる(民間外交)。
C12. **国の仕組みがないところには、橋渡しが要る。** 国B側の運動には、1人の参加者が1人の人間であることを知る自分たちの方法が要る。そうした国がweb3stateの登録の仕組みを持つまでは、より小さなコミュニティの仕組みがそれを担わなければならない。ユーザーのcommunity networkが担おうとしている役割である。

## 3. 新たに発生する課題: 3つの種類

**(1) このプロジェクトが選んだ前提**
- 未登録のアドレスへの支援には、送り手ごとの上限がかかる(ADR 0031)。民衆レベルの支援は上限内に収まり、1人の大きな送金は、設計どおり収まらない。

**(2) 既知のやり方がある設計の課題**
- **国Bでの使い道:** コミュニティと責任者には、デジタル円を受け付ける現地の両替業者や店が要る。ここでは両替業者の払い出しはチェーンの外である。
- **集金の費用:** 1回の取引で400件ずつ。まとまりを大きくするか、チェーン上の予定で動かせば、手間はさらに減る。
- **複数の受取先への約束:** いくつもの運動を支える参加者も、民衆レベルの額なら上限内である。上限は支援ごとに確かめられ、超えた支援だけが失敗する。

**(3) 本当に開かれたリスク**
- **国Bでの1人の複数のアドレス**(C5): 登録の仕組みがなければ、票は買われたり偽られたりしうる。community networkの最初の課題である。
- **国Bでチェーンの外に出たお金:** 現地の通貨に替えた後の使い道は、コミュニティ自身の報告でしか見えない。

## 4. 今回の範囲外

- 国Aの住民がコミュニティのプロジェクトに投票すること(ここでは国Bの参加者だけが投票した)。
- 第4段階の場面1〜4(送金、貿易、2つの国の税、支援)。
- 為替と、国Bでの1,000万円の価値。
