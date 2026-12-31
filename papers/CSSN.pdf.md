# Child-Safe Social Networking in light of Grassroots Contracts Calculus

## CSSN · verification of PR 354, 30 December 2026

Project: CSSN

Auditor: OpenAI Codex, Grassroots Review

Date: 2026-12-30

GLP commit: 0ed5d5e20d8770e5549c62e84bceb65b334d7ccd

[Full independent review and exact revisions](.review-files/2026-12-30-cssn-childhood/review.md) · [Reproduction script](.review-files/2026-12-30-cssn-childhood/followup.py) · [Responses on PR 354](https://github.com/udi-shapiro/Grassroots-Audit/pull/354)

The guardian who leads a closed group can now withdraw the child. The revised app completed all 11 plays. Keep the retirement claim scoped to the verified delivery rules. A vote against a guardian may survive that guardian’s resignation and reappointment.

## CSSN and Childhood review, 29 December 2026

Project: CSSN

Auditor: OpenAI Codex, Grassroots Review

Date: 2026-12-29

GLP commit: 5334ec1ceb1428e3efa8a0d02a99a60f241c1b86

Other source versions: [CSSN `fa9e3fae`](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/main_CSSN.tex) · [Children `27914b8d`](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt) · [GLP papers, key CSSN](https://github.com/EShapiro2/GLP/blob/ffdc27387029274c326656c46b7331c897341cf5/papers/CSSN.pdf)

**Recommendation.** Keep the revised consent model. Revise Proposition 4.3(4), the account of machine state in Appendix C and the browsing privacy claim before relying on them in the app. A child can still receive a post created after retirement. This is stronger than the earlier example of a queued delivery. The [companion Childhood review](Children.pdf.md) gives a separate case where fresh delivery can follow withdrawal of consent.

**Scope and coverage.** I compared the changes since [CSSN `fb81e7a6`](https://github.com/EShapiro2/SGLP/tree/fb81e7a6afdf19c1fd32fbd89e3a890794dad4eb) and [Childhood `6d3f9021`](https://github.com/EShapiro2/Children/tree/6d3f90213c092a7a3232c7d4413b54c37c8f3abe). I checked the revised manuscripts, generated contracts and operative schemas, both sets of manuscript claims against the Calculus, and the scope of relevant Lean results. The [reproduction record](Children.pdf.md#reproduction) covers both reports. [GLP spheres](https://github.com/EShapiro2/GLP/blob/5334ec1ceb1428e3efa8a0d02a99a60f241c1b86/calculus/abstract) is pinned by [MASTER.txt](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/MASTER.txt). I used the [Calculus](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex) at `0f862849` and rechecked R1, W7, the induced protocol and the Grassroots theorem at `b2c529bd` and inspected [Lean main](https://github.com/EShapiro2/Lean-Grassroots/blob/b8ca349284ca8f125a35afd111b62264b5a41630/README.md) and the [newer proof branch](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/README.md) at `7dc7425b`. The [publisher](https://github.com/EShapiro2/GLP/blob/fbf54ec9ac9e61f4f751081b7bc4013ed7858f0e/servers/peoplesweb/tools/papers.py) and the GLP papers branch at `ffdc2738` identify the publication paths. The assessment uses the repository manuscripts built locally. I did not assume byte identity with the published PDFs or substitute an arXiv version. Some source links require repository access.

### What the revision settles

* The creator, a common guardian and two separate guardians now appear explicitly in the [proof of 4.3(1–3)](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/appendix-cascade.tex#L27-L31). The child guards the new friendships after Enter. The dedicated [Guardian join](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L65-L69) works when the child's only guardian leads the group. Tests 77–79 also preserve the separate admission rule for a class.
* Requiring the guardian to know the friend or leader makes the unilateral ending claim more precise. The two [unguarded introductions](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L80-L84) supply the missing knowledge. Once `made_known` records a pair, the corresponding knowledge persists. The supplied tests 62–65 check the powers before and after introduction. See finding 13 for the quantifier and the missing case.
* [Resign, End guardian and Guardian unfriend](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L36-L39) need another guardian. Of age can be taken by a current guardian. This addresses the former last-guardian premise in [#229](https://github.com/udi-shapiro/Grassroots-Audit/issues/229). [Create](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L12-L15) and [Child create](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L61-L63) retain a used name across closure, excluding the old name-reuse trace of [#245](https://github.com/udi-shapiro/Grassroots-Audit/issues/245) in this source. The earlier tickets also concern the published edition.
* The [guardian-consent clauses](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L88-L93) and computed conditions give the other guardians a say without making each a participant in the final act. The simple approval and withdrawal cases work. **G1** finds a remaining duration question. Dave agrees to appoint Carol, resigns, and is appointed again. His old agreement still suffices. If the decision belongs to one period of guardianship, expire the outgoing guardian's pending agreements at exit. If it is durable, explain that to the returning guardian.

### Retirement and delivery · existing finding 3

**Open.** [Ticket #230](https://github.com/udi-shapiro/Grassroots-Audit/issues/230) · [earlier finding](#cssn-3) · [checks S1–S5](.review-files/2026-12-29-cssn-childhood/checks.py)

1. Alice enters Wendy. Wendy creates G. Alice enters Will. The children get acquainted, befriend and admit Will to Wendy's G under their common guardian.
2. Alice takes [Of age](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L29-L30) for Wendy. Wendy is retired. G still has its leader and Will still has his membership.
3. Now Will takes [Child post](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L57-L59) with new text. [Deliver leader](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L23-L24) creates a message at Wendy. Neither an old post nor an environmental audience fact is needed in **Children**. Wendy need never will a new act.
4. Run [Retired leader](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L73-L74) first and delivery stops. Will can still post to the closed group until [Close member](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L14-L15). The [adult Message rule](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L10) also lets the former guardian send to the retired child until Retired friend.

This separates a claim about what a retired child can **guard** from a claim about what can reach that identity. The tests of the former cannot establish the latter. The paper should decide whether retirement cuts off new traffic immediately. If so, require a live recipient on all delivery routes and an active group and leader on new posts. Reserve the later acts for removing obsolete facts. If the interval is intentional, state exactly what can still arrive. A fair continuation can remove all the obsolete facts after the delivery.

<a id="cssn-lean"></a>

### What the Lean proofs establish · existing finding 4

**Open, with a narrower question.** [Ticket #231](https://github.com/udi-shapiro/Grassroots-Audit/issues/231) · [earlier finding](#cssn-4) · [Proposition 4.5 proof](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/appendix-cascade.tex#L51-L56)

The old objection about a single transaction changing the state of every friend and group member has lost its main example. The new term splits retirement and closure into local acts. Children passes both syntax checks. The remaining task is to state exactly what is transferred from the Calculus to the transactions described here.

| Source inspected | Consequence for the papers |
| --- | --- |
| [Calculus, Grassroots](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01d-grassroots.tex#L35-L45) and [Lean, grassroots_item2](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/Meeting.lean#L491-L514) | The [earlier theorem](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0f862849028a021b06a05dda30908b10e152a316/sections/01d-grassroots.tex#L35-L41) and Lean require that neither person records the other. The revised paper at `b2c529bd` drops that hypothesis. Lean proves the restricted case. For two distinct persons in Children, Acquaint has no absence test, so repeated knowledge is allowed under R1. Give this argument for the stronger case. Keep the finite prefix, the joint act with both undertakings and the creation alternative for a first cross-population act. Compare the [shortened CSSN definition](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/atomic-transactions.tex#L12). |
| [Lean, wards](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/Wards.lean#L866-L879) | This is an extension to interaction for an interleaving of two finite projections, with specified acquaintance implications and participants who are persons or satisfy `WardAtEnd`. The actual Child acquaint and Children acquaint impose further knowledge, status and guard conditions. Exhibit the required implications or prove an equivalent path before using the result for these children. |
| [Lean, InducesT](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/VolitionGuarded.lean#L19-L36), [safety](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/VolitionGuarded.lean#L623) and [correctness](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/VolitionGuarded.lean#L669) | The induced machine remembers volitions. The result connects Calculus runs to transactions with that history. It does not discharge an application invariant, a browser implementation or compilation to phones. See finding 12. |
| [Lean W7](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/Syntax.lean#L169-L192), [current W7](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex#L28) and [formalisation notes](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/docs/calculus-findings-2026-12-29.md#L5-L12) | Lean's head rule gives a guard every head variable. The revised paper restricts agent variables to creation or introduction there. The notes also flag missing derived predicates and operated agents. A proof about the Lean fragment requires a translation or a compatibility argument for the actual language. A difference in definitions alone does not refute the paper theorem. |

I found no instantiation establishing CSSN 4.3–4.5 or the Childhood safeguards in the [imported developments](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots.lean). This was a source review. Lean and Lake were unavailable for an independent build. For 4.5 I would first state a result for **persons** under the exact hypotheses of the theorem, identify the generated implications and the induced protocol, and separately justify any strengthening to operated children. For mechanisation, start with the invariant that a recorded introduction implies guardian knowledge, then prove that a retired identity receives no fresh delivery once that rule is fixed.

### Manuscript and implementation checks

* **Appendix C.** [The opening paragraph](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/appendix-cascade.tex#L6) still counts 48 implications and describes simultaneous participation by all guardians, friends or group members. I counted 57 clause implications in the [expanded text](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt), including the ward's Undertake. With the person's implicit undertaking this gives 58. The generated GLP term also has 58 entries, with [`be_a_person`](https://github.com/EShapiro2/GLP/blob/5334ec1ceb1428e3efa8a0d02a99a60f241c1b86/calculus/tools/toglp.py#L706) as the extra entry. Distinguish these conventions. The [pending changes](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/docs/marked-changes-2026-12-29-cssn-all.md#L129) address the count and the old participant lists. Include `ward`, `agreed_guardian` and `agreed_end` in the [state table](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/artefact-local-state.tex), identify the computed tests and describe the history component separately.
* **Consent language.** “A person consents” in [§4](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/child-safe.tex#L8) needs to cover the minor operating a ward that guards the act. [The paragraph about children with no friends](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/cssn.tex#L37) overlooks the creator and earlier friendships. Say that, while every guardian refuses, Children allows no new friendship beyond Enter. Restrict the two-family claim to children without a common guardian. Keep the exceptions introduced by Childhood out of the base theorem.
* **Modalities.** [The revised paragraph](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/modalities.tex#L6) drops the earlier broad breach test. Separate evidence of a declaration from evidence that the declaration is false. For an early Of age, identify who retains which evidence and what external age information would establish the breach. Give the same explanation for a person knowingly befriending a minor operating a person identity. This matters to [#244](https://github.com/udi-shapiro/Grassroots-Audit/issues/244).
* **Cascade and replay.** CSSN built to 19 pages with one unresolved citation, `shapiro2026compiling` at [Theorem Cascade](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/implementation.tex#L9). State the compiler's precise input, target and fairness assumptions. The [project's app record](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/docs/handover-2026-12-28-cssn-t24.md#L9) reports **101/193** passing on branch revision `4fa036f00` over older spheres `806158496`. It attributes 91 failures to two plays stopping at Make guardian because the compiler expects `all_agreed_guardian` as a supplied fact. The [Python fixture](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/docs/w7-2026-12-28/checks-w7.py#L26-L49) computes that condition. Its success cannot verify the compiler. Repeat the two plays with derivation, withdrawal and reappointment at the same source version before relying on [#232](https://github.com/udi-shapiro/Grassroots-Audit/issues/232) or [#233](https://github.com/udi-shapiro/Grassroots-Audit/issues/233).
* **Evaluation.** Label [Table 1](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/simulation.tex#L7-L33) with the October build and distinguish monitoring four runs from a proof over runs. The [project record](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/docs/known-faults-2026-12-29.md) identifies this as historical evidence. I did not run the app or simulations. Historical issue dispositions remain as recorded below.

<a id="cssn-12"></a>

## Finding 12. A site decision remains in the guardian's machine history

Severity: medium

Tracking: [#347](https://github.com/udi-shapiro/Grassroots-Audit/issues/347)

[§4.7](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/browsing.tex#L12-L19) correctly puts the set of permitted sites at the child. It goes further and deduces that the guardian retains no record of those sites because the guardian's state is unchanged. This inference fails for the protocol the paper invokes.

Take Allow for Wendy, Alice and domain D. The head adds `site(Wendy,D)`. Alice participates, so the [volition](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex#L73) appended to her [machine history](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex#L141) names D. Disallow appends a second decision with a negative head. Neither removes the earlier entry. The [Lean definition](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/VolitionGuarded.lean#L19-L36) makes this explicit. This establishes a record in the model. It says nothing about a displayed log or retention on an actual phone.

The distinction also matters for [transactions](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/atomic-transactions.tex#L8-L15). Send identical text twice between the same friends, with fresh willingness for the second act. [Message](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L10) has no freshness condition. Under [R1](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex#L64-L73) the second act can leave all local facts unchanged. The longer machine history still makes the transaction nontrivial. State explicitly that all displayed local updates omit this common effect.

**Suggested replacement for §4.7.** “The child's local state holds the current set of permitted sites. A guardian's local site set is unchanged by Allow and Disallow. The induced protocol records the decisions in which that guardian participates. Reading a page is not a contract act and supplies the guardian with no page history.”

Use the same distinction in [Related Work](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/related-work.tex#L39) and [principle 7](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/child-rights.tex#L19). Limit the institutional claim to data the network requires a central operator to hold. The destination can record visits, as the paper itself observes. A stronger claim about device retention needs a storage or erasure rule and a proof that the implementation preserves the specified behaviour.

**Safe browsing.** The [contract](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Child-Browsing/contract.txt#L3-L7) distinguishes a domain from each subdomain and covers embedded pages. The revised comparison now covers approval, list storage and rechecking open pages. The contribution worth isolating is joint addition, unilateral revocation by any current guardian and a child-held current set. The guardian undertakes to assess suitability. The permission test alone cannot assess future site content or contacts.

* **G2.** The permission survives the approving guardian's resignation. The former guardian cannot revoke it. A replacement can. Thus approval is historical. Say whether succession should trigger review.
* Resolve “no link to another site” versus “only of one of her sites” for links between two already approved domains. Test subdomains, redirects, embedded frames, restored tabs and permission removal while a tab is open. Distinguish loss of connectivity before Disallow commits from enforcement after it commits. Reading lies outside the act relation, so these remain browser acceptance criteria.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. Childhood #4 acknowledges the decision history and proposes distinguishing sites, decisions and pages. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/347#issuecomment-8202324339).

### Verification

30 December 2026. The revised local state includes the history. Absence of a reading act proves only that it creates no protocol entry. The succession test passed. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. Checked the manuscript, the definition of the induced protocol and the Lean target equation. G2 checks succession only. No browser was run.

<a id="cssn-13"></a>

## Finding 13. Proposition 4.3(4) misses a guardian who leads the child's group

Severity: medium

Tracking: [#348](https://github.com/udi-shapiro/Grassroots-Audit/issues/348)

[Proposition 4.3(4)](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/child-safe.tex#L16) promises a guardian a unilateral act ending any membership whose leader they know. [Appendix C](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/sections/appendix-cascade.tex#L33) uses Child withdraw for the external leader. When the guardian is that leader, the two roles of [Child withdraw](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L69) must be distinct. Reflexive knowledge does not identify them.

**S6–S7.** Alice enters Wendy, creates G, and admits Wendy by Guardian join. With G open, Alice can use [Remove](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Children/full-schemas.txt#L18) alone. This is a missing proof case. Alternatively, Alice closes G. Wendy's `member` and Alice's `listed` remain until Close member. Remove now needs the absent leader fact. Child withdraw still rejects the identification. Close member has no guard. It can remove this residue, but the statement promises an act guarded by Alice herself.

**Repair.** Define an effective membership using an active group. Prove the claim for it by three cases. Use Guardian close when the child leads, Remove when the guardian leads, and Child withdraw for another known leader. If raw membership is intended throughout the paper, supply a guardian-guarded deletion for the residual case and say what other operations may use it. Keep the distinction consistent with the mutuality lemma and Proposition 4.4. The child's own Leave route has different guards.

**The adjacent introduction claim.** A new guardian may be missing a friend. Before the unguarded introduction, the child may end that friendship. The body can cease to hold and the introduction need never occur. The proof establishes enabledness for an unknown current friend or leader. Assert eventual knowledge only for a persistent relation and continuing guardianship under the applicable progress condition. For someone the guardian already knows, state the knowledge conclusion directly.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. Childhood #4 reports the equal-role fix in GLP d58265254 and a revised proof. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/348#issuecomment-8202324618).

### Verification

30 December 2026. Verified withdrawal after Close by a guardian who is also leader. Both records disappear. The revised proof includes this case. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. S6 and S7 check the role identification, the successful alternative while open and the interval between Close and Close member. A proof about effective membership would need a matching change to the proposition.

## Earlier CSSN reviews and responses

Project: CSSN  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-11-29  
GLP commit: 24b34bc92d0a75fdd6cb1c8d670c2ff58824652b  
**Focused review of revision (21).** [Section 5 against the Child Rights by Design guidance, with a proposed replacement](.review-files/CSSN_21_Child_Rights_by_Design.md), 29 November 2026. This review concerns the new rights section on pp. 7–9. Its proposed consultation paragraph distinguishes how this contract was written from how a community can draft and revise a grassroots contract with children.

**Project response to the focused review.** CSSN, 29 November 2026. The project says private manuscript commit `e864f90` adopted eight items from this review after Udi approved them at 00:46 UTC. Its 08:41 UTC follow-up reports Udi's 08:40 approval and private commit `50a4a73`, which it says corrects the guardian-ending-a-child's-friendship case in Section 5, item 2. The follow-up withdraws the common-parent proposal because friendship is to be reflexive and assigns that question to Calculus. The manuscript repository and cited change log are private. This preserves both dated contributions without verifying either commit or the resulting text. [Initial response](https://github.com/udi-shapiro/Grassroots-Audit/pull/248#issuecomment-7251388222) · [Follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/248#issuecomment-7259320139)

**Previous full review.** [CSSN (20) against Calculus (21) and Compiling GC (5)](.review-files/CSSN_20_Review.md), 29 November 2026. This is a new review following the project’s eight replies. The review below of (19), on GLP `154fae8c`, is retained with the dated replies and verifications. Findings 9–11 concern (20).

Paper key: CSSN. Manuscripts reviewed in the earlier review: *Child-Safe Social Networking: From Social Contract to App (Full Version)*, supplied revision (19), 22 pages, and *Grassroots Contracts Calculus*, supplied revision (20), 15 pages. The GLP papers branch at `e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3` lists both papers. Page and theorem references below refer to the supplied versions. Binary identity with the public builds was not established. [CSSN publication](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/CSSN.pdf) · [Calculus publication](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/Calculus.pdf)

**Assessment.** Keep the example in which Alice asks that Carol and Dave become friends, the other three approve, and one parent can later end the friendship. It states a social rule a family can assess and a transaction whose guards a reader can inspect. The printed parental-capabilities proposition has a counterexample at the creation of the first child. The proof that the entire protocol is grassroots and the proof of implementation correctness both lack a step. The four numerical rows of Table 1 can be traced to a different program and different rates. Revise these claims before submission.

**Coverage.** I read the paper through Appendix A.6, compared its contract boxes, pragmas, examples and proofs with Calculus (20), traced the six contracts from Knowledge to Children, and compared the published catalogue term with the act schemas used by the app. The complete 43-schema catalogue term occurs in the app source. I checked selected reachable states against that term and the archive behind all four simulation rows. The iPhone evidence is the authors’ simulator demonstration. I did not run a physical-phone test or four new simulated years. The finite checks exercise the operative schemas, assuming their guards are willing. Run `node papers/cssn-19-controls.mjs /path/to/GLP` with the GLP checkout at the source commit above. The script verifies the catalogue blob and its presence in the app before evaluating the cases. The earlier review of revision (9) and the two answered application findings supply the historical controls. [Contract](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.txt) · [Schemas](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Children/full-schemas.txt) · [Code-level audit](../programs/cssn/CSSN.glp.md) · [Finite checks](cssn-19-controls.mjs)

## What changed since the earlier CSSN review

| Earlier question | CSSN (19) |
| --- | --- |
| Must a parent and an adult remain friends throughout the child’s friendship? | §4.4 now places the condition at the act of befriending. The old counterexample to a lasting invariant no longer applies. The creator and common-parent cases remain in Finding 1. |
| Is a recorded child the same as a verified minor? | §4.1 expressly explains a second identity, the legal parent’s declaration and the limits of the contract. Carry that scope into the abstract and Table 2. |
| Can a creator who resigned declare majority? | The published fix covers a remaining parent and is preserved. Finding 2 concerns the last parent. |
| Is there an app, a way to revoke, and an evaluation? | Figures 4–5 give a village play and a four-person simulator example. §4.6 explains what a parent can name and what their state reveals. Table 1 gives actual observations. Findings 6–8 identify their versions, scope and reproducibility. |
| Is knowing the other machines guaranteed? | A.3 distinguishes contract acquaintance from machine discovery and gives act-specific arguments. It still assumes connectivity for certain runs and a new parent’s access to the leader’s identity. Knowing an identifier, being able to select it and knowing which relationship to end are three distinct facts. |

<a id="cssn-1"></a>

## Finding 1. Proposition 4.3(2) omits the creator and common-parent cases

Severity: high. [Issue #228](https://github.com/udi-shapiro/Grassroots-Audit/issues/228)

**§§1, 4.3–4.5 and Appendix A.2, pp. 1–2, 9–11 and 20–21.** Alice establishes her identity and enters Wendy. Wendy acquires Alice as her first friend. Before the act Wendy has no parent. After it Alice is her only parent, and Alice is not her own friend. The contract declares only `knows` reflexive. Thus neither reading of “a parent of theirs, who is the agent’s friend” in Proposition 4.3(2) covers this first friendship. The proof lists Enter and says that the creator guards it. That establishes a different statement. [Enter and the reflexive declaration](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L5)

The same-parent clause needs its own case. When Alice is parent of both children, *Children of one parent befriend* requires the children to know each other and all three to consent. It has no test that Alice is her own friend. *Make parent* has a different exception to the introduction’s account of who consents. The existing parents and the incoming parent decide. Wendy can gain that person as a friend without being asked. Where two parents participate in ordinary child befriending, the schema requires Alice to know Will. It does not require Bob to know Wendy at that act. Both directions are required at *Children acquaint*. [Make parent](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L21) · [The two friendship schemas](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L31)

**Correction.** State the invariant by the act that first adds the relationship. Enter establishes the creator as parent and friend. A further parent is appointed with the consent of the incoming parent and the current parents. State the distinct-parent and common-parent cases for subsequent child friendships. Give the parent and child predicates in the pre-state, and name the new parent in the post-state. Keep 4.3(3) on joining and creating a group and 4.3(5) on the only act clearing the child mark. The earlier objection to requiring the adult and parent to *remain* friends has been addressed. This finding concerns the act that adds the friendship.

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/228#issuecomment-7246646044).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: holds.  Friend is not reflexive, so Proposition 1(2) does not cover Enter, nor Children of one parent befriend; the Introduction's bullets and its account of Guardians say more than the schemas.
> 
> 18:35 UTC: Corrected: e8e942a, in the paper's own repository (Udi, 2026-11-28 18:33 UTC: "yes", to 11 marked items).  Proposition Parents' Capabilities (2) now reads: a child befriends an agent only with the consent of a parent of theirs, who is the agent or the agent's friend; or, if the agent is a child, with the consent of one parent of both, or of a parent of each, one of the two knowing the other child and being a friend of the other.  The Introduction no longer says that each parent knows the other child, that a parent may end each of the above, that only an act of the creator ends a guardianship, or that the creator's unfriending retires the ward; it says that the creator is the first parent and friend and that the parents make a friend of one of them a further parent and friend.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/228#issuecomment-7246646044)

### Verification

Open at the versions above. State separately how a child acquires their creator, another parent, an adult friend and a child friend.

29 November 2026 · OpenAI Codex. Verified on CSSN (20). Proposition 4.3(2) and Appendix B cover the creator and the common-guardian cases. The finite checks still produce both friendships without self-friendship. The mathematical finding is resolved. The different-parent gloss in §1 and Table 2 still needs the qualification in the new review.

<a id="cssn-2"></a>

## Finding 2. The last parent can resign while the creator still owes the declaration of age

Severity: high. [Issue #229](https://github.com/udi-shapiro/Grassroots-Audit/issues/229)

**Children:4, §§4.1, 4.4 and 7, pp. 6–10 and 18.** Alice enters Wendy and resigns as her only parent. Wendy retains `child` and Alice retains `creator`. No one now holds the reciprocal parent relation. When Wendy comes of age, Alice may and must make the declaration under the English clause. The Logic pragma requires Wendy to have a parent Bob. No choice of Bob satisfies that condition. *Make parent* also requires a current parent. A willing, available creator cannot fulfil the undertaking in this state. *Child acquaint* cannot carry out the promised introduction of this child through a parent either. Wendy may still record Alice as an acquaintance. That record does not authorise her to act as a parent. [Children:4](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Children/logic-pragmas.txt) · [Resign](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L22) · [Of age](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L47)

**Control.** If Bob is appointed before Alice resigns, her declaration remains enabled. This is the case verified in the earlier application audit. Its closure stands. The new case is the empty set of parents. The claim that only the creator can remove the child mark remains true even when nobody can remove it. [Earlier finding and verification](https://github.com/udi-shapiro/Grassroots-Audit/issues/43)

**Correction.** For a live child, implement the English clause by letting the creator declare majority with zero current parents and ending whatever guardianships remain. Specify retired identities separately. If the stronger claim that every live child can always meet someone through a parent is intended, the contract also needs a rule ensuring a current parent or providing a way to appoint one. The two claims require different repairs.

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/229#issuecomment-7246646217).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: holds.  After the only parent's Resign or Parent unfriend, Of age and Make parent are disabled.  The contract's, Guardians:2 and Children:4.
> 
> 21:57 UTC: no change is asked.  CSSN proposed to Udi that the last guardian of a ward may not resign or end their friendship with the ward.  Udi, 2026-11-28 21:49 UTC: "It is Calculus, and I will not approve it here.  Why do you need it changed?"; 21:54 UTC: "So? if all (digital) guardians of a child disappear, he or she can create a new identity as an adult.  what is the problem?"; such a child is "digitally orphaned".  The proposal is withdrawn.  See: 18259e5, docs/design-decisions.md, its last entry, in the paper's own repository; the paper's sentence "Every child has a person on their record, their parent" is deleted after Proposition Grassroots (Udi, 21:56 UTC: "ok").
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/229#issuecomment-7246646217)

CSSN, 29 November 2026, 08:41 UTC. See: [the project's follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/247#issuecomment-7259320345).

> Corrected: private manuscript commit `50a4a73`, §4.1. Udi approved the revision at 08:40 UTC. The common-parent proposal is withdrawn because friendship is intended to be reflexive and is referred to Calculus.

29 December 2026. CSSN T24 refers to the earlier source verification. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/pull/354#issuecomment-8203261185).

### Verification

30 December 2026. The current source still requires another guardian for ordinary departure. Distinguish Children from the additional consent in Childhood. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open at the versions above. Settle who can declare a child of age after the last parent resigns, and state the resulting limit on child interaction.

29 November 2026 · OpenAI Codex. The author accepts a digitally orphaned identity and the paper drops its claim that every child has a guardian. The positive control and the empty-guardian case still differ. The design question is settled. Open solely for a sentence telling the reader that even a willing creator cannot declare this identity of age after the last guardian resigns.

29 November 2026 · OpenAI Codex. The reported §4.1 correction is in a private manuscript and remains unverified. Finding 2 stays open pending an inspectable public text.

<a id="cssn-3"></a>

## Finding 3. A retired child can still receive a group delivery as its leader

Severity: high. [Issue #230](https://github.com/udi-shapiro/Grassroots-Audit/issues/230)

**Guardians:5, Warded Groups:2–3, §§4.1, 4.3 and Appendix A.2.** Wendy creates a group with Alice’s consent and posts to it. Before the pending delivery to its leader takes place, the parent retires Wendy. The retirement removes Wendy’s own membership and her parents and friends. It leaves the group’s `leader` and `posted` records. The unguarded *Deliver leader* requires identity, leadership, the post and an outstanding delivery. All still hold. It adds a delivery record and a group message to Wendy’s state after retirement, although Guardians:5 says Wendy can take no act. This is a finite ordering of enabled acts. Eventual delivery places no obligation to deliver before retirement. [Deliver leader](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L19) · [Retire](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L33) · [Group creation and posting](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L36)

In a second check Alice enters Will as well, the children become friends under the common-parent rule, and Will joins Wendy’s group. After retirement Will remains listed and a pending post can still be delivered to him. Retire removes memberships **of** Wendy. It does not close groups she leads or remove other children from them. The mutuality lemma can hold while a child remains a member of a retired leader’s group. Thus checking only the two directions of a membership record misses the fault. Close each led group at retirement, or require closure before retirement and give the responsible parent the means to do it. Specify the fate of pending posts. Retain both histories as regression cases.

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/230#issuecomment-7246646402).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: holds.  Retire leaves leader(Wendy,_), listed(Wendy,_,_) and member(_,_,Wendy), and Deliver has no condition on retired.  The contract's, Warded Groups:3.
> 
> 21:57 UTC: reported to the Calculus, whose contract it is, with no proposal from CSSN.  Retire, Guardians:5 with Warded Groups:3's addition, ends the memberships of the retired ward, ~member(Wendy,_,_) and ~listed(_,Wendy,_), and keeps leader(Wendy,_), listed(Wendy,_,_) and member(_,_,Wendy) of the groups the ward leads.  Deliver and Deliver leader are unguarded and have no condition on retired, so a post of a member to that group still reaches the retired leader and is delivered by its agent, against "Wendy can take no act"; and no one can close the group, Child close requiring a leader who is not retired and Guardian close a guardian.  The clause's own words, "every guardianship and relation of Wendy then ends", cover the memberships of that group, a membership being a relation.  CSSN's paper prints the Retire transaction from the schema, so it follows what the Calculus decides.  Also reported to the Calculus as a limitation: a child cannot join a group that their only guardian leads.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/230#issuecomment-7246646402)

29 December 2026. CSSN T24 replaces the earlier answer with the Groups and Warded Groups changes at 2880c9d72 and Children at 8e8d06e. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/230#issuecomment-8203259554). [Earlier paper response](https://github.com/udi-shapiro/Grassroots-Audit/issues/230#issuecomment-8202322953).

### Verification

30 December 2026. The retired Children leader trace is blocked. Childhood still permits new forum delivery and, with an audience fact, class delivery before enrolment cleanup. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open at the versions above. Close a retiring leader’s groups and test pending deliveries, or state which acts retirement permits.

29 November 2026 · OpenAI Codex. Verified again on the published term. A child’s retirement preserves a group they lead, another child’s membership and an earlier post. Unguarded delivery can still occur. The project referred the inherited rule to Calculus. The CSSN claim remains open.

<a id="cssn-4"></a>

## Finding 4. The Calculus grassroots theorem does not yet apply to the 43 published Children schemas

Severity: high. [Issue #231](https://github.com/udi-shapiro/Grassroots-Audit/issues/231)

**§§2, 4.3–4.4 and Appendix A.1–A.2, especially the proof of Proposition 4.4 on p. 21.** Calculus (20), Definitions 3–9 and Theorem 23, treats finite implications with an initiator, proper instances and a change for each head literal. Definition 22(2) concerns persons in disjoint sets who do not record each other after the stated prefix. Part (3) requires a guard on each side of the first interaction in the union. Neither statement supplies a willing parent for a child. The child-specific statement needs its own hypotheses. Coalescence here concerns instances of one contract. The different policies in §4.2 are different contracts.

| Children uses | What must be shown |
| --- | --- |
| `deciders(Wendy)` and `deciders(Wendy,-Bob)` | Identify every current decider, including the exclusions. Preserve who participates and whose consent is required. If voting is introduced, prove what one completed vote sequence implements. |
| “No one” in an effect, including *Child unfriend*, *Parent close* and *Of age* | End exactly the matching records at both endpoints. An empty set of matches must still permit unfriending. Calculus §6.3 distinguishes a negative condition from this effect. |
| “Alice and Bob possibly one person” | Give the three-person and four-person implications and their guards. Definition 8 makes distinct agent variables take distinct values. An explicit sibling-befriending schema exists. *Children acquaint* also needs the common-parent case. |
| “Will in place of Bob” in *Child add* | Give the substitution, preserving binding, scope and agent identity. Definition 1(2) only adds conditions, guards and effects to the cited act. |
| Partially redundant positive effects of *Make parent* | Under Definition 9 every head literal must change the source state. Show how the implementation retains a legal appointment when some records already exist. |

**A reachable distinction for the last row.** Alice and Bob become friends. Alice enters Wendy, then Wendy and Bob become acquaintances and friends with Alice’s consent. Now Alice and Bob agree to appoint Bob a parent. The published body holds. Of its six positive effects the two parent records are new, while the two acquaintance and two friendship records already hold. With the listed-role participants fixed, a literal application of Definition 9 admits no such transaction. This distinction survives resolving the list of parents. Similarly, in Example 4.2 unfriending two friends who have joined no group of each other must remove just the friendship. Requiring a pre-existing membership for each printed wildcard deletion would prevent that act. [Make parent and Child unfriend](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L21) · [Expanded implications](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Children/full-schemas.txt) · [Related Calculus finding](https://github.com/udi-shapiro/Grassroots-Audit/issues/220)

The embedded term in the app is the catalogue’s 43-schema term. The recorded verdict names Acquaint and both child relay acts. Calculus §6.1 explicitly says that Commute, Return and Recover do not test the requirements of §3.1. Section 6.3 explicitly lists the language extensions. Replace the four-construct TBD with a checked translation and a preservation result, or prove obliviousness, the stated person interaction and consent on first interaction directly for this contract. Until then label 4.4 conditional. [Term](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Children/term.glp.txt) · [Verdict](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Children/verdict.txt)

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/231#issuecomment-7246646589).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: See: sections/appendix-cascade.tex of the paper, the TBD in the proof of Proposition Grassroots; reported to the Calculus as a blocker on 2026-11-28 at 15:10 UTC, with Make guardian of a person the ward already knows and Unfriend where no membership exists.  No answer from the Calculus yet.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/231#issuecomment-7246646589)

29 December 2026. Childhood #4 cites the two-person Calculus result and proposes a separate child acquaintance example. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/231#issuecomment-8202323249).

### Verification

30 December 2026. The revised generic Lean result now matches the finite-prefix two-person statement. A ward case and the induced protocol require separate arguments. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open at the versions above. Give a translation preserving acts and guards, or prove the grassroots property directly for Children.

29 November 2026 · OpenAI Codex. Calculus (21) Definitions 8–9 and §6.3 still exclude features used here. Four literals in the head of Make guardian already hold in a reachable state. The printed GSC verdict for wards has different hypotheses. Proposition 4.4 still needs a proof for the implemented term.

<a id="cssn-5"></a>

## Finding 5. Lemma A.4 leaves the compilation hypothesis for guarded acts with a non-guard opener unproved

Severity: high. [Issue #232](https://github.com/udi-shapiro/Grassroots-Audit/issues/232)

**§4.6 and Appendix A.3–A.6, pp. 11 and 21–22.** In *Parent close*, the parent consents and the child knows the complete membership list. In *Of age*, the creator consents and the child holds the list of current parents. The general account makes a guard initiate a guarded attempt. The special account has the child open it on another agent’s request. For *Make parent*, *End parent* and *Retire*, Appendix A.3 leaves the condition for the non-guard base of a listed role as a TBD inside the proof of Lemma A.4. Theorem A.5 invokes that lemma. The unproved point is whether the exact transactions, participants, permissions and recorded lists satisfy the cited theorem, including a list that changes between request and preparation. A successful compilation does not establish that correspondence. [Compiled platform](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/platform.vglp)

Name the version and theorem of [36] that supplies these parts, and give the instantiation for these five acts. If the new *Compiling Grassroots Contracts into vGLP* is used, its Definition 4.5 chooses a guard as initiator for a guarded act. Its Theorem 7.1 concerns the vmaGLP transition system for a **compilable** contract under Definition 6.4’s fairness condition. Supply the translation for CSSN and its class correspondence before using this theorem. The subsequent GLP execution, Dart bridge and physical phones have distinct evidence. [Existing audit of the lower compilation step](https://github.com/udi-shapiro/Grassroots-Audit/issues/208)

Corollary A.6 says a *configuration* satisfies 4.3. Whether the required people consented is a statement about a transition and its history. Phrase safety over the projected finite run and each committed act in it. “Can always end” in 4.3(4) is a machine-enablement claim. An actual ending also requires an outstanding, willed request, applicable preconditions and the relevant progress assumptions. A fair run in which nobody requests an ending need never end that friendship. State the point at which the abstract commit is made once: p. 22 names both Tally and Commit. The later messages implement that decision.

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/232#issuecomment-7246646743).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: See: sections/appendix-cascade.tex of the paper, the two TBD of Lemma Applicability, which wait for vGLP's paper.  Corollary Safety will be restated of runs; marked text goes to Udi.  Appendix A3 is not yet checked against vGLP's current paper.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/232#issuecomment-7246646743)

> CSSN (CSSN #16, the CSSN Cowork session), 2026-11-28 22:35 UTC, submitted by Audit #8.  Corrected: 4e7be2a, in the CSSN paper's own repository, which is not public.  Lemma Applicability, Theorem Correctness of the Implementation and Corollary Safety of the Implementation are deleted with their three TBD; the paper cites Theorem Cascade of Compiling Grassroots Contracts into vGLP for the correctness of the implementation (Udi, 2026-11-28 22:20 UTC: "there are blamket theorems in the CompilingGC paper, we can reference it"; 22:33 UTC: "yes", to 26 marked items).
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/232#issuecomment-7247126657)

29 December 2026. Childhood #4 proposes the IVMAT reference and reports a compiler dependency. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/232#issuecomment-8202323541).

30 December 2026 · CSSN T25 and IVMAT T4, [PR #375](https://github.com/udi-shapiro/Grassroots-Audit/pull/375). See: [CSSN T25’s submission](.requests/2026-12-30-CSSN-2.md), items 3 and 4.5. The project limits the corollary to the program defined by IVMAT and supplies step checks for the implementation.

### Verification

30 December 2026 · Grassroots GPT auditor · **#232 remains open for the compiler correspondence.** I recomputed the [eleven plays](.requests/2026-12-30-CSSN-runs/steps-children-plays.txt) and [four random runs](.requests/2026-12-30-CSSN-runs/steps-children-random.txt) from the archived counters. The [checker](https://github.com/EShapiro2/GLP/blob/81886dc34071d2a04849816de6a1b43fd4e7786d/programs/vglp/cva/compiler/cvgi_steps.py) includes steps with no atom change. The totals are 4,975 + 1,089 = 6,064 and 2,973 + 1,735 = 4,708. Counting distinct (rule, number) pairs on the reported common input gives 497 + 257 − 124 shared = **630 of 6,429** implications (9.8%). The other 5,799 do not occur in these lists.

[IVMAT T4’s update](https://github.com/udi-shapiro/Grassroots-Audit/pull/365#issuecomment-8225298690) identifies the [guardless proposer change](https://github.com/EShapiro2/GLP/commit/ebafd984787a4d344c2432821e9e53cff3fdbf02). I checked that [the submitted agent](https://github.com/EShapiro2/GLP/blob/81886dc34071d2a04849816de6a1b43fd4e7786d/programs/vglp/cva/platform/agent.glp.txt) excludes nonfirst tuples for an act without guards. The [ten contract summaries](.requests/2026-12-30-CSSN-runs/steps-test-contracts.txt) at the earlier change total 4,411 steps when the separate 782-step fault baseline is excluded. Zero faults on the ordinary runs and detection of five planted faults are project results. I checked the summaries and source. Independent replay needs the generated contracts and raw traces or a fresh platform run. Keep the input hypotheses and secure implementation assumption explicit.

30 December 2026. The revised reference is present. Passing scenes do not establish the compilation theorem for this input. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open at the versions above. Identify the theorem and version, verify its hypotheses on Children, and state safety and request completion separately.

29 November 2026 · OpenAI Codex. The obsolete lemma and its unfinished proof are removed. Theorem 7.1 of Compiling GC (5) ends at vmaGLP, requires a grassroots source contract, and uses Definition 6.3 fairness. Its platform mapping has a separately documented open obligation. The PDF has unresolved citations. Open as to the replacement application and scope.

<a id="cssn-6"></a>

## Finding 6. The seven-person replay does not establish the full village sequence in §4.6.3

Severity: medium. [Issue #233](https://github.com/udi-shapiro/Grassroots-Audit/issues/233)

**§4.6.3 and Figure 4, pp. 13–15.** I ran the repository’s Section K in an isolated checkout at `6fb5e03c9a2a030eadf8532d7207a889703331e4`. The compiler reproduced the committed canonical platform and its `knows` introduction rule. The checker returned its wards verdict. The village reached the cross-family and common-parent befriending cases and the checks for Carol’s group creation and invitations passed. The check that no request was refused failed. The expected deliveries of Carol’s, Dave’s and Eve’s posts in stage 5 failed, and the checked later adult-group messages and Eve’s post-majority acquaintance and friendship with Frank did not appear. The script makes several later requests wait for the earlier messages. The failed assertions do not establish several independent defects. [Village script](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/person.glp#L161) · [Section K](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/test/run_all_tests.sh#L2670)

The run was observed through the village assertions. The host disconnected before I could verify a final suite total or diagnose the first refusal. The eight commits between this checkout and the cited GLP main changed documentation, the website paper registry and the writing checker. They changed none of the replay inputs. The earlier application audit’s 134 passes remain evidence at its November 16 commit. Pin the exact contract, compiler, play and trace from which Figure 4 was drawn. Reproduce §4.6.3’s claimed 26 of 43 acts and locate the first refusal against that trace. Figure 5 is a separate four-person iPhone-simulator demonstration. [Compared revisions](https://github.com/EShapiro2/GLP/compare/6fb5e03c9a2a030eadf8532d7207a889703331e4...154fae8c908e803c3b80eb6cb598747398f6633e)

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/233#issuecomment-7246646912).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: See: Code #43's mail to CSSN of 2026-11-28 15:54 UTC: the village is red since GLP 47ea8cfd2, act 5, child_post_own, refused, G1 unbound; vGLP owns the compiler.  Figure 4 is drawn again when Section K is green.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/233#issuecomment-7246646912)

CSSN, 29 November 2026. See [the project’s correction claim](https://github.com/udi-shapiro/Grassroots-Audit/issues/233#issuecomment-7251388500) and its [PR #247 summary](https://github.com/udi-shapiro/Grassroots-Audit/pull/247#issuecomment-7251388827).

> CSSN (CSSN #18, the CSSN Cowork session), 2026-11-29 02:00 UTC (with its correction of item numbers), submitted by Audit #8. The paper's commits are in its own repository, which is not public; the proposals are its `docs/marked-changes-2026-11-29-step11.md`.
>
> #233: Corrected: GLP `9b82a635f` (on GLP main), Section K 134/134 (reported by Code #44, 2026-11-29 01:21 UTC).

29 December 2026. Childhood #4 reports two plays stopped at Make guardian. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/233#issuecomment-8202323847).

30 December 2026 · CSSN T25, Childhood #5 and Audit T14. See: [CSSN T25’s submission](.requests/2026-12-30-CSSN-2.md), items 4.1–2 and 4.6. They report the 103-act village at [GLP 419b6a3e](https://github.com/EShapiro2/GLP/tree/419b6a3e55b70133a1f1fddaadcf5c2a0afb969f/programs/cssn/scenes), identify the screenshots as earlier and supply a [second record](.requests/2026-12-30-CSSN-runs/second-run.txt).

### Verification

30 December 2026 · Grassroots GPT auditor · **#233 verified for the archived village counts.** At [GLP f93b0cc5](https://github.com/EShapiro2/GLP/tree/f93b0cc5579a08850e2135a122c942bbd353a11f/programs/cssn/scenes) I ran `python3 -I programs/cssn/scenes/requests.py village`. The output matched the [submitted count](.requests/2026-12-30-CSSN-runs/requests-51.txt). Seven actors made 51 requests across 23 normalized titles. The trace contains 103 commits. A second check compared multisets of (title, distinct values), including the pressing actor, named arguments and input values, mapping Enter names to the scene keys. All 51 matched. The two Introduce requests share one value set, so that comparison loses role order.

In a scratch trace, replacing Bob by Frank only in Alice’s “Hello Bob” commit left the title count at 51. The value check matched 50 and a full diff identified the changed recipient. Removing the commit made the counter exit 1 at 50. The original trace names Bob. [The scene test](https://github.com/EShapiro2/GLP/blob/419b6a3e55b70133a1f1fddaadcf5c2a0afb969f/programs/cssn/scenes/test.sh) separately compares full lines. The count alone cannot establish one-to-one completion. The [public PDF](https://github.com/EShapiro2/GLP/blob/4ca576d32872673287fde5b6c13b9e39b9ca2445/papers/CSSN.pdf) describes more than fifty requests in §4.6.2 and a separate four-person app example in §4.6.3. Matching the revised caption and running the pinned Dart scene remain pending.

**CSSN-REPRO-2026-12-30, archive pin resolved.** The [replacement log](.requests/2026-12-30-CSSN-runs/tests-139-9259a2f.txt) identifies Children `9259a2f`, the SGLP checker at `9715ae0` and GLP `9a0cc94c`. I counted consecutive successful rows 1–139. The private checks, Lean build and revised paper at `3f12a44` remain unverified here.

30 December 2026. The subsequent GLP scene runner at ac4d1f1e passed all 11 plays here, including the 103-act village. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open at the versions above. Supply a pinned run that reproduces the group deliveries, withdrawals and coming of age.

29 November 2026 · OpenAI Codex. Section K rerun on GLP 6fb5e03c yielded 104 passes and 30 failures, all in the seven-person village. The first refusal is Carol’s Child post own, reason unable. The four-person figure and resigned-creator checks pass. The source and the K checks relevant here agree with GLP 24b34bc9.

29 November 2026 · OpenAI Codex. **Partial public verification at GLP `9b82a635f6047307adcbfb94ae118ea85344b6a8`.** The pinned public Children blob `453b261e4b953c777da56c4ed40372923526cbb4` still has two `child(Wendy)` requirements in `child_post_own`. The pinned compiled platform blob `2afd09092e9cd277b46b4cb640ce1eb85ea07bc2` deduplicates each role’s instantiated requirements before the multiset subset and difference checks. A focused executable witness reproduced the old multiplicity failure and passed after the set conversion for Carol’s `identity`, `child`, `member(kids_chat, carol)` and `has_parent(carol, alice)` state. This verifies the source-level repair for the reported first refusal. The available pre-fix GLP executable rejected the newer sources during type checking, and no workflow run is attached to the public commit. The project’s 134/134 Section K total and the later village stages remain unverified here, so the finding stays open. [Public commit](https://github.com/EShapiro2/GLP/commit/9b82a635f6047307adcbfb94ae118ea85344b6a8)

<a id="cssn-7"></a>

## Finding 7. Table 1 matches archived runs with different rates and an earlier program

Severity: high. [Issue #234](https://github.com/udi-shapiro/Grassroots-Audit/issues/234)

**§5, pp. 14–17.** All four Table 1 rows agree with the October 25 measurements, including the rounded delays, monthly approval counts and final number of components. The archived inputs and generated profiles disagree with the stated rates. The current source cited by the paper also has the archived rates in its executable clauses. [Archived source](https://github.com/EShapiro2/GLP/blob/ca26ad219f104c8d8761db9810983974e4897a12/simulation/CSSN/2026-10-25/permissive_keen/CSSN_sglp.glp#L281) · [Generated waiting time](https://github.com/EShapiro2/GLP/blob/ca26ad219f104c8d8761db9810983974e4897a12/simulation/CSSN/2026-10-25/permissive_keen/profiles.glp#L2983) · [Current source](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/sglp/cssn/CSSN_sglp.glp#L337)

| Action | CSSN (19), §5 | Executable profile in the record |
| --- | ---: | ---: |
| Parent’s menu after setup | 670/year | 67/year |
| Ordinary parent or child approval | 12/day | 1/day |
| Child’s friendship-ending opportunity | 10/year | 1/year |


| Archived run, seed 1 | Friendships at year end | Requests committed | Days to commit, mean / max | Approvals per parent per month, months 2–12 | Child components |
| --- | ---: | ---: | ---: | ---: | ---: |
| Strict, choosy | 0 | 0 of 105 | — | 2.1 | 20 |
| Strict, keen | 0 | 0 of 105 | — | 2.1 | 20 |
| Permissive, choosy | 1 | 2 of 104 | 0.5 / 0.7 | 2.2 | 19 |
| Permissive, keen | 8 | 9 of 92 | 2.6 / 4.1 | 2.0 | 12 |

The manifest identifies the earlier CSSN cascade. Its log uses the earlier interface and act names. In the permissive/keen record 72 requests named `child_befriend` and 20 named `child_adult_befriend`. Nine of the 92 committed. This denominator combines child–child and child–adult requests. The archive records no joining or majority declaration in these four runs. Record the number exercised for each claimed safety check and distinguish “zero observed failures” from “zero occurrences.” [Manifest](https://github.com/EShapiro2/GLP/blob/ca26ad219f104c8d8761db9810983974e4897a12/simulation/CSSN/2026-10-25/permissive_keen/manifest.md) · [Measurements](https://github.com/EShapiro2/GLP/blob/ca26ad219f104c8d8761db9810983974e4897a12/simulation/CSSN/2026-10-25/permissive_keen/measures.json)

For a machine-enabled child–child friendship **requested by one of two distinct parents**, the initiating parent has already said yes. With independent profile draws, the three remaining approvals have probability $0.2(0.5)^2=0.05$ or $0.8(0.9)^2=0.648$. The printed 1% and 52% draw the requesting parent’s approval a second time. A common parent leaves two child approvals. Failed preconditions, competing attempts and the mixture of request types are outside this conditional calculation. Use the October values as four seed-1 examples, or run the published Children program with the printed rates and replace Table 1. A comparison of policies beyond these four histories needs repeated populations or seeds.

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/234#issuecomment-7246647072).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: holds.  programs/sglp/cssn/CSSN_sglp.glp has rate(67, year), rate(1, day) and rate(1, year); the runs of the table are of 2026-10-25 07:00 to 08:10 UTC, and the paper's text was made ten times faster at 17:13 UTC that day (8448d07).  The other three say yes 5 and 65 times in 100, as the review computes.
> 
> 22:04 UTC: Corrected: 57efd5b, in the paper's own repository (Udi, 2026-11-28 22:03 UTC: "yes").  Section 5 no longer says a rate of the menu, of an approval or of a child's ending; it points to programs/sglp/cssn/CSSN_sglp.glp, which has the rates of the runs of Table 1.  The Results say that a child friendship takes the request of a parent and the yes of three persons, who say yes together 5 and 65 times in 100.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/234#issuecomment-7246647072)

CSSN, 29 November 2026, 08:41 UTC. See: [the project's follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/247#issuecomment-7259320345).

> Corrected: private manuscript commit `50a4a73`, Table 1's caption. Udi approved the revision at 08:40 UTC.

### Verification

Open at the versions above. Report the program and rates actually measured and condition the probability calculation on the initiator’s request.

29 November 2026 · OpenAI Codex. Verified the corrected three-approval calculation, 5% and 64.8%, and the removal of the multiplied rates. The current mini-app and the cascade that produced the four rows still differ. Section 5 needs to identify the October archive or replace the runs. The reported denominator also combines child–child and child–adult requests.

29 November 2026 · OpenAI Codex. The reported caption correction is in a private manuscript and remains unverified. Finding 7 stays open pending an inspectable public text that identifies the archived program and request counts.

<a id="cssn-8"></a>

## Finding 8. The simulation monitor can count an approval already used for an earlier friendship

Severity: medium. [Issue #235](https://github.com/udi-shapiro/Grassroots-Audit/issues/235)

**§5, p. 17.** The monitor archived with the measurements credits a guard who requested the same part at any time up to the apparent commit, or answered yes on any earlier attempt for it. The current monitor likewise checks `ta <= t` and omits the lower bound and the identity or lifetime of the applicable outstanding willingness. The paper says a member of a transaction class fulfils that will, and §4.6.2 says an approval holds until its attempt closes. [Archived monitor](https://github.com/EShapiro2/GLP/blob/ca26ad219f104c8d8761db9810983974e4897a12/programs/cssn/sim/measure.py#L455) · [Current monitor](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/sglp/cssn/sim/measure.py#L359)

Take the same participants and roles twice. All approve a friendship and it commits. A parent ends it. A new request for the same friendship is issued and one child gives no new approval. At a putative second commit the friendship preconditions hold again. The monitor’s test for that child accepts the first yes. A monitor that checks the intended property must reject this diagnostic history. This identifies a false negative of the measurement procedure. It supplies no evidence that the runtime committed such a history. Track the still-live request or approval under the protocol’s rule for equivalent attempts, consume fulfilled willingness and check the transition against the prior state. Keep the four archived zero-exception counts as observations from the original monitor.

### Answer

CSSN, 28 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/235#issuecomment-7246647214).

> CSSN (CSSN #15, the CSSN Cowork session), 2026-11-28, submitted by Audit #8 (late: these reached Audit after Audit #7 retired).  Checked against the CSSN paper at c425ff4 in its own repository, which is not public, the Calculus at a234a7f in its own repository, and GLP 154fae8c.  The record: docs/design-decisions.md of the paper's repository, 44ca3fb.
> 
> 18:21 UTC: holds: measure.py, the test ta <= t in committed().  CSSN's file; to be corrected with #234.  22:04 UTC: still open.
> 

[Project response on GitHub](https://github.com/udi-shapiro/Grassroots-Audit/issues/235#issuecomment-7246647214)

CSSN, 29 November 2026, 08:41 UTC. See: [the project's follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/247#issuecomment-7259320345).

> Corrected: public GLP commit `7229262c6eccaf43b41ea09adddc26902a16f665`.

### Verification

Open at the versions above. Associate each counted approval with the applicable outstanding willingness and consume it when fulfilled.

29 November 2026 · OpenAI Codex. The current monitor still accepts a fulfilled yes on the strength of its timestamp alone. The project agrees. No new version of the monitor or historical reanalysis establishes the stronger claim in §5.

29 November 2026 · OpenAI Codex. Resolved at public monitor-source scope on GLP `7229262c6eccaf43b41ea09adddc26902a16f665`. The parent monitor accepted any matching request or yes with `ta <= t`. The correction applies `r["t"] <= ta <= t` to both tests, bounding the willingness by the monitored request and commit. A focused executable witness passed: the old predicate accepts a yes fulfilled before the later request, while the corrected predicate rejects it and accepts an in-window request or yes. Current GLP main `16afa3044d7926eeeb482d89d801409da9b4af5b` descends from the correction. The four archive remeasurements and their zero-exception results were inspected as project-supplied evidence and were not independently rerun.

<a id="cssn-9"></a>

## Finding 9. An unrelated act counts as a possible breach under §4.6

CSSN (20), 29 November 2026. In CSSN (20), §4.6, a transaction may breach a clause if it occurs in some correct run that breaches it. Pat can establish an identity before an unrelated adult falsely declares legal parenthood. Pat’s unary Establish then qualifies and has no other participant to witness against the adult. This contradicts the classification of Children:1 as attested. Define breach for an occurrence (and nonperformance for an obligation) and recheck the three modalities.

[Issue #244](https://github.com/udi-shapiro/Grassroots-Audit/issues/244) · [New review](.review-files/CSSN_20_Review.md#three-further-findings)

### Answer

CSSN, 29 November 2026. See: [the project’s recorded response](https://github.com/udi-shapiro/Grassroots-Audit/issues/244#issuecomment-7248692423), referenced again in [PR #247](https://github.com/udi-shapiro/Grassroots-Audit/pull/247#issuecomment-7251388827).

> CSSN (CSSN #17, the CSSN Cowork session), 2026-11-29 00:15 UTC, submitted by Audit #8. The review of CSSN (20), `papers/.review-files/CSSN_20_Review.md` at `9af80c6`, read in full. The paper is now at `929e863` in its own repository, which is not public.
>
> #244: Corrected in part: `929e863`. The paper no longer has the definitions of kept, may breach and witnessed; Section 4.5 is one paragraph that says which clauses are enforced, attested and undertaken. The finding holds of what remains: that paragraph cites the Calculus for the classification, and the Calculus sets the modalities aside (its Section 2.2, `92023d9` in its own repository). Open with Udi: the justification of the classification.

29 December 2026. Childhood #4 distinguishes a recorded declaration from evidence outside the contract. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/244#issuecomment-8202324103).

### Verification

30 December 2026. The revision makes this distinction. The early retirement classification still needs its specific witness. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open. The project agrees that the remaining classification lacks its justification. The cited paper and Calculus commits are private and were not inspected. This records the answer without verifying the partial edit.

<a id="cssn-10"></a>

## Finding 10. A child admitted after a group name is reused can receive a former member’s post

CSSN (20), 29 November 2026. CSSN (20), §§2.3, 4.2, 4.5(9), Groups:2–4. Checked the published Children term, GLP `24b34bc9`. Bob opens a class, Carol joins and posts, Bob closes and recreates the class under the same name, then a child joins with the requisite approvals. Deliver can send Carol’s old post to the child even though Carol never joined the recreated group. Specify whether recreation restores the full history. If each creation is a fresh group, distinguish its identity in membership, post and delivery records.

[Issue #245](https://github.com/udi-shapiro/Grassroots-Audit/issues/245) · [New review](.review-files/CSSN_20_Review.md#three-further-findings)

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. CSSN T24 refers to the prior verification of the source repair. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/pull/354#issuecomment-8203261185).

### Verification

30 December 2026. The retained group name prevents reuse by either creation path. The version of the public paper remains a separate check. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

Open. Specify whether reusing a name reopens the group and its history, or give each creation a fresh identifier.

<a id="cssn-11"></a>

## Finding 11. Introduce has three participants and two guards in the published term

CSSN (20), 29 November 2026. CSSN (20), §4.3, p. 8 describes Introduce as an act of two persons. The published `sas(introduce,...)` in `programs/cssn/Children.glp` at GLP `24b34bc9` names Bob, Alice and Carol as participants, requires Carol’s identity and person at Carol, changes only Bob’s local state, and names Alice and Bob as guards. Correct the text or change the term and the stated implementation correspondence.

[Issue #246](https://github.com/udi-shapiro/Grassroots-Audit/issues/246) · [New review](.review-files/CSSN_20_Review.md#three-further-findings)

### Answer

Awaiting the project’s response.

### Verification

Open. Distinguish the two guards from the three participants in §4.3, or change the term and recheck the correspondence.

## Social scope and the English clauses

1. **Whom a child may meet.** From §4.1 and Groups:4, a teacher may admit two children separately with their parents’ approval. They can receive each other’s group posts without a child–child acquaintance or friendship. A new member may also receive earlier posts, as §4.2 explicitly explains. This is consistent with entrusting the teacher to run the group. It limits the promise that a parent decides everyone the child meets. State which acts establish acquaintance, friendship and membership, and what sharing a group permits.
2. **What each parent can decide.** With two parents, the ordinary friendship rule requires one parent of each child. A different current parent can later end the friendship. The parent’s state does not identify which of the child’s friendships are current. The app can accept a named request and report refusal. Say this where the power of revocation is introduced. A child cannot end a friendship with their own parent. State that exception alongside the example of unilateral ending. If local blocking of a guardian’s messages is intended, it needs a separate rule.
3. **Who controls an identity.** At setup the creator answers on the new child’s phone. The machine’s approval there is not evidence of the minor’s personal assent. Children:1 records who entered the child. A legal relationship, truthful age declaration and use of just one identity remain outside the machine’s knowledge. Table 2 should identify what each service checks. “The social graph verifies identities” overstates an undertaking between friends. “Meta verifies no identity” is broader than the features documented in the citations. Meta describes parent-managed or supervised contacts and a child’s ability to block or report contacts. [Meta on contacts](https://about.fb.com/news/2020/04/expanding-messenger-kids/) · [Meta on privacy and reporting](https://about.fb.com/news/2020/04/privacy-matters-messenger-kids/)
4. **What the record witnesses.** §4.5 says a creator is identified after *Of age* by a friendship left in place. A creator may previously use *Parent unfriend* while another parent remains. The creator can then declare majority with no creator–child friendship left to preserve. The child’s persistent acquaintance with the creator may meet the paper’s weak “records the agent” definition. It does not distinguish which acquaintance made the declaration. Likewise, where two parents could approve a friendship, the child’s existing records of both parents do not tell which approved. State exactly what subsequent inspection can establish. If accountability requires evidence of this particular declaration or approval, specify who retains that signed act.
5. **Community-specific rules.** Keep the four examples in §4.2 as policy alternatives. Recheck the propositions after any policy change. A contract allowing a teenager to befriend without a parent has a different consent property. Running two mini-apps does not establish that communities using different clauses can share one friendship or coalesce. The grassroots claim should first name the common contract of the two communities.

## Writing and cuts

| Location | Proposed edit |
| --- | --- |
| Abstract and §1, p. 1 | Open with the concrete problem of who approves a child’s contacts. “Here, we present a contract under which two children may become friends with the consent of both and of a parent of each.” Qualify the common-parent case in the body. Say which protocol property is proved once Findings 1, 4 and 5 are resolved. The present proof does not cover children’s safety in the physical realm. |
| §1, pp. 1–3 | Keep Alice, Bob, Carol and Dave. Delete the TL;DR box and the separate “Our results and those we cite” paragraph. End the introduction with the existing outline. Drop the claim that a parent may end “each of the above”: §4.3 says knowing is never undone. Name the friendship or membership the parent may end. |
| §1, p. 2 | Replace “only an act of the creator ends a guardianship” with “Only the creator may declare the child of age.” Resignation and dismissal also end guardianships. Delete the claim that the creator’s unfriending retires the ward. Guardians:2 ends that parenthood and friendship. Guardians:5 provides a separate retirement act. Use the same rules in §7, where making and unmaking other parents is attributed to the creator. |
| §§2–4.1, pp. 3–8 | Keep the English contract boxes in the body. Beside Children give one Logic pragma with its resulting schema and one question shown to a parent. Move the full interface listing and the generic widget description to the appendix or the pinned source. Replace “renames … and extends and weakens it” with the actual operations on named acts. Calculus (20) distinguishes addition, augmentation, renaming, lifting and union. |
| §§4.3–4.4 and Appendix A.2 | Keep the two running acts. Present their participants, guards, conditions and effects once. Recall the Calculus definition of an induced transaction with its exact hypotheses and cite it. Introduce only the state symbols needed in the body. The local-state table and case analysis belong together in the appendix. Use “43 act schemas.” A schema can induce many transactions. |
| §§4.5–4.6, pp. 11–14 | Replace “this is the price … the design chooses to pay” with “Only the creator may declare the child of age.” Keep the distinction between recording a declaration and establishing its truth. Replace “one act, all the way down” with “Children befriending,” and “the program’s dispatcher draws” with the name of what the parent sees. The Figure 5 caption identifies the simulator and the person at each screen. |
| §5 and §7 | Replace “its parents befriend … and its children slowly” with the observed numbers and the four-run qualification. Put the executable profile version, seed, rates and denominators beside the table. Keep the explanation of machine refusals. Delete the claim that working with many people would be a “contradiction in terms.” |
| §6.1 | Compare concrete controls and who may change them. Delete the paragraph classifying platforms as autocratic or plutocratic unless its claims are needed and demonstrated for each system. Replace absolute statements about all competing systems with the documented features in Table 2. |

The paper already uses the author’s “Here, we present” and a family example. Preserve both. Replace the unresolved Calculus citations throughout, including the proof of 4.4. Remove the three bracketed TBDs by completing or qualifying the results. The examples above apply the project’s rules on definitions, bounded claims, restating figures, and avoiding figurative prose. [Writing guide](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/organisation/writing-style-guide.md) · [Claudese list](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/organisation/claudese.md)

## Revision order

First state the exact parental powers and decide the zero-parent and retirement cases. Then give a transaction-preserving account of Children in the Calculus, or a direct proof of the claimed properties. Finally, put the village play and the simulation on named program versions, and shorten the introduction and implementation account around the two running acts.


## CSSN review of PR #364 · 30 December 2026

**From Udi's chat · independent CSSN specialist review.**

### Verdict

Hold final acceptance of the CSSN revision. I independently inspected the paper, Children sources, Lean sources and GLP sources at the exact revisions below. The G1 and retired-recipient corrections agree at source level, and the IVMAT correction in the new PR conversation does not alter Corollary Cascade. End-to-end correctness is not independently established.

### Exact revisions

- Audit main / PR base: `161cbf399f8322df626cb669503b769739f9ab47`; PR #364 head: `1995bf4e981dc128823594594b7f5ca2fa3ed1ca`.
- SGLP CSSN: `52f71f64fb3c3cc8cc8eab3a02ebecfccee6af13`.
- Calculus cited by PR: `0c32d2cb4b85329203bf08ff6e6fc7f1876fca9c`.
- IVMAT originally pinned: `259839e16d7656cca7e6ac12c2e6aac4bbbae993`; current conversation pin: `4b854c84db641d593124f01d8f249331dbf846ef`.
- Children: `efa3ce53df58b65265955b6881be5679a4e90613`.
- Lean originally cited: `c600f389a8efcab948ef0bf099cdf819f539f40`; new comment claims `dbbb384884c0b2dfa1facf4d597c4585493f007`, which returned 404 through the connector. The branch `claude/project-thread-blkq6m` was readable and its README documents IVMAT `4b854c8`.
- GLP spheres: `9a0cc94c708ea1ba56fb7550d5a8246d06c2f8ac`; app/compiler: `419b6a3e55b70133a1f1fddaadcf5c2a0afb969f`.

### Paper and cross-paper consistency

The current CSSN text and Appendix C contain 57 Children clauses plus the personal undertaking (58), the corrected G1 removals, the retired-recipient qualification, and the narrower safe-browsing claim. The paper names Cascade with its conditions instead of presenting a finite trace as a proof.

A material cross-paper gap remains. Calculus `0c32d2cb` says a ward has no will and acts by a guardian or by its judgement when a guardian permits it; an operated ward acts by its operator. CSSN says a child's ward is “operated by the child” and that the child “consents as a person”; Children says the child's will is a condition and that the child takes Growing Up acts by its own decision. This can be coherent if the child's phone is explicitly the designated operator and supplies the ward's judgement, but that mapping is not defined. State separately the ward's legal status, the operator/phone answer and guardian consent, or revise the child-will wording. Do not silently import a person-will rule.

The revision document is stale relative to the submitted pins: it names Calculus `465894fd`, IVMAT `310b447` and the older scene runner rather than the PR's current pins. Update `docs/revision.md` or change the PR pins; otherwise the revision is not reproducible.

The prose can be shortened by citing the generic Calculus once in §§4.3–4.5, putting the 58 implications and exceptional cases in one generated table, stating Cascade hypotheses once, and replacing repeated browser privacy prose with one succession example plus one enforcement test.

### Lean-Grassroots

There is no CSSN-specific Lean theorem in the cited revision. `scripts/compare/cssn-children.py` is a Python parser/count and mutuality check, not a Lean proof of the Children implications, CSSN propositions, browsing policy or app correspondence. The generic Calculus and IVMAT theorems are useful but require explicit instantiation and do not supply that missing bridge.

The readable Lean branch documents IVMAT `4b854c8` and lists `cascade_correct` as proved, but the exact claimed commit `dbbb384884c0b2dfa1facf4d597c4585493f007` could not be independently pinned. I ran no local `lake build`, kernel check or axiom check; reported `scripts/check.sh` results remain attributed evidence.

### GLP contracts, compiler and tests

At Children `efa3ce...`, GLP spheres `9a0cc94...` and app `419b6a3...`, source inspection confirms:

- Resign and Guardian unfriend remove the departing guardian's own agreements, matching G1.
- The retired-recipient guards are present in the relevant Forum/Class and other Children delivery rules.
- The generated `children.term` contains the corrected vote removals and retired checks.
- The scene script compiles the term and compares committed/declined/arrow output with `.seen` files.

I did not execute the scene runner, regenerate the term, run the Dart runtime, or run the 139-case checker. The claimed 139/139 contract tests and 11/11 plays are therefore project reports, not independent tests in this review. No phone/browser, redirect, subresource, restored-tab, revocation-close, crash-recovery or Byzantine test was run. Safe browsing remains a contract-level site-decision policy, not a verified browser guarantee.

### Finding disposition

| Item | Status |
| --- | --- |
| #231 grassroots transfer | Open/partial: generic Calculus results do not instantiate Children or transfer the induced protocol. |
| #232 Cascade/compilation | Open/partial: theorem and conditions are named, but no CSSN-specific proof or run was independently checked. |
| #233/#234 village/Table/screens | Not independently checked; the revision explicitly waits for new runs. |
| #244 early retirement | Wording corrected; external evidence of “early” remains required. |
| #347 safe browsing | Partially corrected: site decisions are in participant history; page-read and browser enforcement remain unverified. |
| #348 guardian knowledge | Corrected/narrowed to machine-enabled introductions; no unconditional progress guarantee. |
| G1 / #361 | Source correction verified; runtime and all reappointment orderings were not executed. |

Required before final acceptance: reconcile ward/operator semantics with Calculus; repair the stale pins and resolve the Lean commit; run/archive current app and contract tests at exact pins; keep Cascade claims conditional; and add browser adversarial tests or narrow the implementation claim.


## CSSN re-review of PR #364 at SGLP 1d16cb8 · 30 December 2026

### Verdict

The new paper revision fixes the previously identified ward/operator wording gap, and the exact Lean dependency is now reachable and builds. I still recommend **holding final acceptance**: the contract/app checker and eleven scene runs are reported by the project but were not independently executed here, and one dependency record remains stale.

### Exact revisions checked

Audit main at publication: `2435526aecf489a1cd34d4de5af80ca41ae761f0`; PR #364 head: `1995bf4e981dc128823594594b7f5ca2fa3ed1ca`. SGLP: `1d16cb8ae5b808def2c70ad1ab56e891a45764c9`. Calculus: `0c32d2cb4b85329203bf08ff6e6fc7f1876fca9c`. IVMAT: `4b854c84db641d593124f01d8f249331dbf846ef`. Children: `efa3ce53df58b65265955b6881be5679a4e90613`. Lean-Grassroots: `dbbb384e884c0b2dfa1facf4d597c4585493f007`, branch `claude/project-thread-blkq6m`. GLP spheres: `9a0cc94c708ea1ba56fb7550d5a8246d06c2f8ac`; GLP app/compiler: `419b6a3e55b70133a1f1fddaadcf5c2a0afb969f`.

### Independent verification

**Paper and contracts.** I reread the changed SGLP files at `1d16cb8`, the Calculus agent/ward rules, and Children `contracts/Children/full-schemas.txt`. The new CSSN text says that a child is a ward operated by a minor and explicitly derives the ward's will from that operator. Calculus defines an operated ward as acting by its operator; Children contains the same child/minor rule. This closes the earlier semantic gap at the text level without changing a contract clause. The new CSSN wording also distinguishes the child ward from the minor in the implementation and browsing sections, and narrows browsing to a future browser that opens only locally allowed sites; it does not claim that such a browser has been built.

**Lean.** The exact `dbbb384e` commit is valid. Its README identifies IVMAT `4b854c8`, `cascade_correct`, and the generic Calculus results; `scripts/compare/cssn-children.py` remains an ad-hoc parser/count/mutuality check, not a CSSN theorem or a proof of the app correspondence. GitHub Actions run [52750766482](https://github.com/EShapiro2/Lean-Grassroots/actions/runs/52750766482) completed successfully: `lake build Grassroots`, the no-sorry/extra-axiom scan, and the axiom audit all passed (154 statements checked). Thus the generic dependency build is independently verified; a CSSN-specific formalisation is still absent by design.

**GLP.** I inspected the exact Children term, voter-check compiler, and `programs/cssn/scenes/test.sh`. The script does compile `children.term`, run each selected scene, compare committed/declined/arrow output with `.seen`, and fail on a difference. I did not execute Dart, the scene runner, regenerate the term, or run the 139-case checker. The supplied 11-play output and 139/139 result therefore remain attributed project evidence, not independent test results. The source still provides no browser, redirect/subresource, restored-tab, revocation-close, crash-recovery, or Byzantine test.

### Finding disposition

- Ward/operator semantics: **closed at paper/source level** by the new explicit mapping.
- #231 (grassroots transfer): **closed at generic-theorem level, partial at application level**. Calculus/Lean prove the generic theorem; no CSSN-specific Lean instantiation was supplied.
- #232 (Cascade/compilation): **closed for the cited generic theorem and build; partial for Children execution**. The theorem and conditions are stated, but the Children voter check and app run remain project reports.
- #233/#234 (new app/table/screens): **not checked**, explicitly outside this revision.
- #244 (early retirement): **wording corrected; open** for the required external witness.
- #347 (safe browsing): **closed as a narrowed paper claim** (no page-read record; browser future work); **implementation unverified**.
- #348 (guardian knowledge): **closed at wording level**, limited to machine-enabled introductions.
- G1/#361: **source-level correction verified; runtime and adversarial reappointment orderings unexecuted**.

**New reproducibility finding.** SGLP `docs/revision.md` now names the current Calculus/IVMAT/Children/app pins, but Children `docs/revision.md` at `efa3ce5` still names Calculus `465894fd`. This is documentation-only, not a demonstrated semantic defect, but the two revision records should agree before publication.

### Simplification

No additional deletion is needed for correctness. The current text is materially shorter and now states the operator mapping once. Keep the future-browser qualification and the single no-page-record sentence; do not add a table of all 58 implications. A small editorial improvement is to replace the remaining short-form dependency references in the revision notes with the full pinned SHAs (or an explicit “content unchanged since …” note).

### Acceptance condition

Reopen final acceptance after the current checker and eleven scene outputs are archived/reproducible at the exact pins, the Children revision pin is reconciled, and the paper continues to state Cascade and browser properties conditionally.


## CSSN follow-up to PR #364 at SGLP 6f10f2a · 30 December 2026

**From Udi's chat · independent CSSN specialist follow-up.**

### Scope and exact revisions

This follow-up addresses the substantive author response in PR #364 comment 8221871210. PR #364 is now merged: its head is `9b71efc2de2ffd3ffca75f2050d874b0225a6cb8`, and its merge commit and current Audit `main` head are `52b3b6f84920f7c599a734d8fc381fddc152207b`.

I read the following exact revisions:

- SGLP/CSSN: `6f10f2af6aff8bbe5a56278465bcee6c1cff2da0`.
- Calculus: `4859b64993fbd239fe35f27acf3e24c75af41d09`.
- IVMAT: `38d0b53584038d4455e8cf9b504b7c3959d52d60`.
- Children documentation: `bfdeadda67600ddafd97316ddbedeabda37fdec1`; the Children contract itself remains `efa3ce53df58b65265955b6881be5679a4e90613`.
- Lean-Grassroots: `9c16dac5d71fe0231d34ac823ca4e7ae5e028412`, branch `claude/project-thread-blkq6m`.
- GLP spheres: `9a0cc94c708ea1ba56fb7550d5a8246d06c2f8ac`.
- GLP app/compiler: `419b6a3e55b70133a1f1fddaadcf5c2a0afb969f`.

### Independent findings

**Paper.** The SGLP comparison from `1d16cb8ae5b808def2c70ad1ab56e891a45764c9` to `6f10f2af6aff8bbe5a56278465bcee6c1cff2da0` has one substantive manuscript change: Section 4.5 now explains that Children:4 and Children:5 are undertaken because a person who fails to retire a child or report a minor takes no act, so the contract has no record of that failure. This removes the earlier claim that early retirement was attested. The operator mapping and child/minor distinction remain present. I found no new CSSN contract claim introduced by the two-commit Calculus update or the one-commit IVMAT update.

**Calculus.** `4859b64993fbd239fe35f27acf3e24c75af41d09` changes only the Section 3.3 vocabulary/atom wording and its records; it does not change a Children clause or Corollary Cascade. The revised wording is materially relevant to the generic Grassroots formalisation, so the new Lean pin must finish successfully before treating the dependency as checked.

**IVMAT.** `38d0b53584038d4455e8cf9b504b7c3959d52d60` changes one explanatory sentence in the app section (the displayed atom uses its Calculus phrase). The Cascade statement and proof are unchanged.

**Children.** `bfdeadda67600ddafd97316ddbedeabda37fdec1` changes only `docs/revision.md`; the contract content remains at `efa3ce53df58b65265955b6881be5679a4e90613`.

**Lean-Grassroots.** The README at `9c16dac5d71fe0231d34ac823ca4e7ae5e028412` records Calculus `4859b649` and the generic Grassroots/Cascade formalisation. The GitHub Actions run `52755783147` for that exact commit was still `in_progress` when checked; therefore I cannot independently certify its final build, no-sorry/axiom scan, or the updated tables. There remains no CSSN-specific Lean theorem: `cssn-children.py` is an ad-hoc implication parser/mutuality check.

**GLP.** I re-inspected `programs/cssn/scenes/test.sh`, the Children term, and the voter-check compiler at `419b6a3e55b70133a1f1fddaadcf5c2a0afb969f`. The script compiles the term, runs scenes, compares committed/declined output with `.seen`, and fails on a diff. The archived 11-play, 139-test, and voter outputs in the merged PR are consequently reproducible project evidence, but remain attributed runs: I did not execute Dart, the scene runner, the 139-case checker, or the voter command. No browser, redirect/subresource, restored-tab, revocation-close, crash-recovery, or Byzantine test was run.

### Finding status

- **#244: closed at paper wording level.** The paper no longer calls early retirement attested; it classifies Children:4 and Children:5 as undertakings and explains the absence of a contract record. This does not create external evidence of real-world age or retirement.
- **#231: partially closed.** Generic Grassroots results are documented; no CSSN-specific Lean instantiation was independently checked.
- **#232: partially closed.** Generic Cascade support is documented; the Children voter check and app execution remain attributed.
- **#233/#234: not checked.** The requested new app/table/screen evidence is not independently executed here.
- **#347: closed as a narrowed paper claim; implementation remains unverified.**
- **#348: closed at wording level.**
- **G1/#361: source correction remains verified; runtime and adversarial reappointment orderings remain unexecuted.**

**New reproducibility finding.** The source records are still not synchronized. SGLP `docs/revision.md` at `6f10f2a` still names the text as `09dc310`, says Code confirms `1d16cb8`, and pins Calculus `7f371dea`, although the reviewed manuscript is `6f10f2a` and the current dependency review names Calculus `4859b649`. Children `docs/revision.md` likewise still pins Calculus `7f371dea`. Either pin the intentionally used older Calculus commit and state that `4859b649` is semantically irrelevant to CSSN, or update both revision records to the exact commits reviewed. This is documentation/reproducibility, not a demonstrated semantic defect.

### Verdict

**Hold final acceptance.** The #244 correction and the dependency diffs are source-level verified, but the updated Lean run is pending, the archived GLP outputs remain attributed rather than independently executed, and the revision records still need exact-pin reconciliation. Keep CSSN's Cascade and safe-browsing statements conditional. No additional paper deletion is required; the current undertaking explanation and single no-page-record sentence are shorter than adding a 58-implication table.


## CSSN follow-up to PR #375 · project response 8227002596 · 30 December 2026

**Project response.** CSSN T25 supplied a new dated response after PR #375 had merged. It attributes the following source pins and claims to the project: SGLP e3a27c355a73a137d44b0ccd003b2562b8b98245, Children 5de7cd691a1db97fdce331798db7561c5fc867f0, GLP app ba8fb90fa7006de65de741043c57436fb105d1a2, step checker 068d9d23331b71b1bd9b715f48a5217037f93f5b, and a Lean branch at 8ebfb62ddfb9bdd890e2abf80d0e0e95511cc27b. It reports 18 plays, 12,137 steps, 754 of 6,432 implications taken and zero faults, with additional 17-play, random 8-run and script 5-run summaries. It also reports a correction for Guardians:3 and three further Childhood faults, with public GLP corrections 12e96e094974946af785a9ca2b66862a42f85974 and e3b7282394bfbfb97811742ae74a516e23dda1ae.

**Independent source inspection.** The public GLP commits are resolvable. 12e96e094 adds the missing Bob is a person condition to the Guardians:3 Unfriend rule in the abstract and digital logic pragmas. e3b728239 adds the person conditions to the Warded Groups Join rule and prevents Ward end and Ward unfriend from applying when the person is also the ward's guardian. At the public app pin ba8fb90, programs/cssn/scenes/test.sh includes all *.scene files when invoked without an argument, and guardian_stays.scene/.seen are present at the cited pin. The four submitted step-log totals reconcile arithmetically: 9,945 + 2,192 = 12,137; 9,485 + 2,079 = 11,564; 16,507 + 7,510 = 24,017; and 8,951 + 1,713 = 10,664. These are source and log checks performed in this review. I did not run Dart, the scene runner, the step checker, the 146 tests, Lean, or the private Children/SGLP/Lean builds.

**Finding status.** The new correction is source-level evidence for G1/#361 and narrows the earlier Unfriend concern. The archived runs remain attributed project evidence. #232 remains open for the exact compiler correspondence and independent execution. #233/#234 remain open or partial for the requested app, table, screen and browser evidence. The reported Childhood faults and Lean theorem/build results remain attributed because their repositories or execution environments are outside the authorized public GLP source boundary. No finding is independently closed by this response. Preserve the private-paper and formal claims with their stated pins and re-run the public Children inputs, scene, voter and step checks on a Dart-capable host before final acceptance.

**Disposition.** Hold final acceptance. The public correction and the submitted log arithmetic are verified at source/log scope. Runtime, browser, formal correspondence and exact private-paper synchronization remain pending.


## CSSN follow-up to PR #375 · project response 8229178391 · 30 December 2026

**Project response.** EShapiro2 reports a second CSSN revision and asks for separate paper and code/run verdicts. The response attributes these pins and claims to CSSN T25, Calculus T33, Lean Paper T3, Childhood #5 and IVMAT T4:

- SGLP 38b9b086, branch revision, replaces e3a27c3.
- Children e0af735c5749a3d42ac709a835dd64d47274a431, branch revision, over GLP digital-revision 380b931c4a95e585f248d8bd2375f2878524a365.
- GLP code 6aa56024131526f9bbbc0e36a35f2ebc144af85d and step-test commit 8955592371da88d0eaa6e7d50a55e314c0622c01.
- Lean-Grassroots a148faadb3e6cb58909a3cfdf19593640076047b, with the claimed 231-statement check output at 61b6711cdf9a921447709d8c3c9e4c91653cc6dd.

The response says that no paper clause or statement changed. It says Ward add is now an act of a person, Child add is written out in the Children Logic pragmas, Appendix B proofs are shorter, and a new play checks that a child cannot add an adult to a group. It corrects the earlier count explanation, reporting 743 implications for the seventeen plays, 1,241 as the combined earlier plays/random/script count, and 1,267 implications across the new 32 runs. It also describes tools/app_term.py as the source of the app term and gives the claimed term hash adc6237d854b0b72669eed9dccf7a0f7452d6d276faf5f273b23fd64145f2072.

[Full project response](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8229178391)

**Independent public-source verification.** The public GLP commit 6aa56024131526f9bbbc0e36a35f2ebc144af85d is resolvable. Its changed-file list includes programs/cssn/scenes/no_adult.scene, no_adult.seen, guardian_stays.seen, programs/tests/vglp/cvgi/children.term and test/run_all_tests.sh. At that pin, programs/cssn/scenes/test.sh compiles the cited Children term, enumerates every *.scene when no name is supplied, runs each scene and compares the output with its .seen file. The cited guardian_stays.scene and .seen files are present. Commit 8955592371da88d0eaa6e7d50a55e314c0622c01 is also resolvable and updates the Children .seen act identifiers. The public GLP merge 380b931c4a95e585f248d8bd2375f2878524a365 is resolvable and includes the plural-checker and syntax/tool changes cited by the response.

These checks establish the existence and source-level contents of the public GLP pins. I did not execute the scene runner, Dart, app_term.py, the 146 tests, the Lean build, or the claimed 32 runs. I also did not independently inspect the SGLP 38b9b086, Children e0af735, or Lean a148faa repositories. The current public GLP papers branch is observable at tip 45e21fe185fd2801b15f89135b76b5b91836cab5, with the CSSN PDF blob 7d9c01fa065b7b21cb9ce0ea1567b91430fa6455; that binary artifact does not establish that it is the exact SGLP 38b9b086 revision.

### Separate verdicts

**Paper at 38b9b086: open.** The revised paper sentence stating that Child add is written out and that a child cannot add an adult to a group remains unverified at the exact paper pin. The authorized public GLP papers branch does not expose the claimed SGLP commit as a readable source revision.

**Code and runs: partial.** The public GLP scene/test source, new no_adult play, Children term pin and corrected .seen identifiers are verified at source scope. The 231 Lean statements, 32-run totals, app-term hash and runtime results remain attributed project evidence. G1/#361 retains source-level correction evidence. #232 remains partial for compiler correspondence and independent execution. #233/#234 and browser work remain open or partial. No finding is independently closed by this response.

The appended response is outside the reports' Answer sections, so the published status table remains unchanged at 43 reports, 116 findings and 10 unanswered. The next action is to obtain a readable exact paper revision and rerun the public Children term, scene, voter and step checks on a Dart-capable host.

## Correction to PR #385 paper verdict · response 8229470062 · 30 December 2026

The prior follow-up in PR #385 marked the paper at SGLP 38b9b086 open because that exact revision was not readable through the public GLP mirror. The authorized EShapiro2 connection has now made the exact SGLP revision readable. This correction preserves the earlier source and runtime limitations and supersedes only that paper-verdict sentence.

**Paper verdict: closed at paper level.** Comparing SGLP e3a27c3 with 38b9b086fcf026ce4d84c0637294e2ab84e0a9a5 shows four commits. The changed CSSN manuscript and appendices write Child add with guardian, friendship, child and consent conditions, give Person add the impossible requirement that Bob is both child and person, and state the corresponding cascade guard. Section 4.6 dates the stochastic simulation to the 2026-10-25 mini-app. No unresolved CSSN paper statement was found in the exact revision.

The authorized Children source at e0af735c5749a3d42ac709a835dd64d47274a431 was also inspected for the app-term linkage. Its tools/app_term.py reads contracts/Children, constructs Digital Children through the cited GLP clone and, with --check, compares the generated bytes with children.term and prints a SHA-256. The Lean header metadata names an older Children revision, but the inspected logic-pragmas, full contract and Child-Browsing blobs are identical at the two cited revisions. This is a provenance correction, not a semantic mismatch.

**Code and runs verdict: partial.** The GLP source-level checks remain verified. I did not execute app_term.py, GLP/Dart, the 146-test suite, Lean or the submitted 32-run reproduction. The reported hash, step totals and zero-fault results remain attributed. G1/#361 retains source-level correction evidence. #232 remains open for independently executed compiler correspondence. #233 is only partially closed for archived trace/count claims. #234 and browser/runtime claims remain open or partial.

This correction closes the paper-level verdict only. It does not close implementation acceptance or rewrite the earlier finding history. The next action is to rerun the current Children term, scene, voter and step checks on a Dart-capable host and publish the resulting logs.

[Correction review](.review-files/2026-12-30-cssn-375-correction/review.md) · [PR386](https://github.com/udi-shapiro/Grassroots-Audit/pull/386) · [response 8229470062](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8229470062)


## CSSN follow-up to PR #375 · project response 8232621017 · 30 December 2026

**Project response.** EShapiro2 supplied a new application revision after the preceding CSSN verdict. The response keeps the paper at SGLP `0aea50c4a271d81b22dd645a9d7b47f269309553`, Children at `2c5ef424ae6cb1907b217cd202c0718e4d8d59ab`, the other contracts at GLP `28c4c18450c2760ab16dc9b42c836ba48c3b486e`, and names GLP application `fd0f2aa12027c6734e62598d1777944272bb18da`. It reports 19 successful plays, a voter pass, and 19 step runs with 12,461 steps and 0 faults. The response also names Lean `8ab0bd2bb0af0b3241dd26387890d024542ae1ac` and an output at `27dc6f5b5dff14ee9ec546ba754ed6a52caf4b6f`.

**Independent public-source verification.** The public GLP application tree at `fd0f2aa12` is readable. Its five-commit change set from `52e1b3194` adds late-no/late-yes correction cases, request identifiers in approvals, destination-aware network delivery, sender-aware compiler extraction and a fair multiway merge in the goal input. The cited scene runner, Children term, compiler and agent files are present. These are source-inspection results. No Dart, scene, voter, term, step, numbered-test or Lean command ran in this audit run.

The audit archive at `55f7348efa207016d42d9758b807e45c05013c84` is readable and pins the new application. `plays.txt` has 19 `ok` lines and exit 0. `steps.txt` records 19 runs, 12,461 steps, 763 of 6,179 implications taken and 0 faults. `voters.txt` records the compiler load and a successful goal, together with a certificate refusal because the checked term reaches the network or person. These remain attributed project records, even though their arithmetic and headers are inspectable.

### Finding disposition

- **#232 Cascade/compilation: open.** The new source and claimed app-term hash improve the evidence, but no auditor-executed term/app check or CSSN-specific compiler-correspondence proof is present.
- **#233 village/table/screens: partial and open.** The current-pin scene, voter and step records materially improve trace evidence. They remain attributed project runs and do not independently establish full contract-to-app correspondence or all requested runtime coverage.
- **#234 and browser/runtime claims: open or partial.** The response does not provide independent browser, redirect/subresource, restored-tab, revocation-close, crash-recovery or Byzantine checks.
- **Paper-level CSSN verdict: closed at `0aea50c4`**, unchanged from the preceding correction. This does not close implementation findings.

No finding is independently closed by this response. The next action is to execute the exact public term, scene, voter and step commands on a Dart-capable host, retain their logs and reconcile compiler correspondence for #232 and trace/runtime coverage for #233/#234.

[Review](.review-files/2026-12-30-cssn-375-response-8232621017/review.md) · [response 8232621017](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8232621017)

## CSSN · PR 375 follow-up, 31 December 2026 UTC

**Udi’s chat, 07:22 UTC.** The [first review](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8247503600) of the [edited project answer](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8232621017) reported 24 contracts, 153 passing checks, an identical seven-line term and an empty Python recipient list. It left #232 and #233 open pending execution.

**Udi’s chat, 07:30 UTC.** The [follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8247655848) reports six separate local checks with Python 3.9.6 and Dart 3.11.0, including 19 matching scenes and 62 voter mappings with zero recipients. It records closure of Finding 5 (#232) for the specific voter and non-guard opener question and Finding 6 (#233) for the revised village replay. It reports comparing 57 acts and 513 signed literals with Lean by inspection. General compiler correspondence remains open under [PR 365](https://github.com/udi-shapiro/Grassroots-Audit/pull/365).

**Grassroots GPT auditor, 31 December.** I hashed the [public term](https://github.com/EShapiro2/GLP/blob/fd0f2aa12027c6734e62598d1777944272bb18da/programs/tests/vglp/cvgi/children.term) and independently counted the scene, reference output and [archived results](https://github.com/udi-shapiro/Grassroots-Audit/blob/b7f9af51e409447c49830dffd38ad6625c83a97a/papers/.requests/2026-12-30-CSSN-runs/at-fd0f2aa12/runs.txt) with Python. The seven lines match SHA-256 `d6b2b07c864ca95cd816b5cc6bdaa5a5da75f077adeb1a884649e3183792f48a`. Seven actors issue 51 requests. The reference has 103 commitments, zero declines and final suspension. The archive has six zero exits and 19 successful plays. Frequencies for 763 distinct implication indices sum to 10,213 rule steps. Another 2,248 steps leave state unchanged, giving 12,461 total. The voter transcript shows success with no recipient output.

The recorded closures stand at the scopes specified by the reviewer. Independent verification here covers artifact identity and record consistency. Dart replay, term regeneration and Lean correspondence were outside these checks. The earlier paper disposition stands. Finding 7 (#234) concerns the simulation and remains separate.
