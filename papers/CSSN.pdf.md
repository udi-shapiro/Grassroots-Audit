# Child-Safe Social Networking in light of Grassroots Contracts Calculus

Project: CSSN  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-11-28  
GLP commit: 154fae8c908e803c3b80eb6cb598747398f6633e  
Paper key: CSSN. Manuscripts reviewed: *Child-Safe Social Networking: From Social Contract to App (Full Version)*, supplied revision (19), 22 pages, and *Grassroots Contracts Calculus*, supplied revision (20), 15 pages. The GLP papers branch at `e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3` lists both papers. Page and theorem references below refer to the supplied versions. Binary identity with the public builds was not established. [CSSN publication](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/CSSN.pdf) · [Calculus publication](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/Calculus.pdf)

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

Awaiting the project’s response.

### Verification

Open at the versions above. State separately how a child acquires their creator, another parent, an adult friend and a child friend.

<a id="cssn-2"></a>

## Finding 2. The last parent can resign while the creator still owes the declaration of age

Severity: high. [Issue #229](https://github.com/udi-shapiro/Grassroots-Audit/issues/229)

**Children:4, §§4.1, 4.4 and 7, pp. 6–10 and 18.** Alice enters Wendy and resigns as her only parent. Wendy retains `child` and Alice retains `creator`. No one now holds the reciprocal parent relation. When Wendy comes of age, Alice may and must make the declaration under the English clause. The Logic pragma requires Wendy to have a parent Bob. No choice of Bob satisfies that condition. *Make parent* also requires a current parent. A willing, available creator cannot fulfil the undertaking in this state. *Child acquaint* cannot carry out the promised introduction of this child through a parent either. Wendy may still record Alice as an acquaintance. That record does not authorise her to act as a parent. [Children:4](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Children/logic-pragmas.txt) · [Resign](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L22) · [Of age](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L47)

**Control.** If Bob is appointed before Alice resigns, her declaration remains enabled. This is the case verified in the earlier application audit. Its closure stands. The new case is the empty set of parents. The claim that only the creator can remove the child mark remains true even when nobody can remove it. [Earlier finding and verification](https://github.com/udi-shapiro/Grassroots-Audit/issues/43)

**Correction.** For a live child, implement the English clause by letting the creator declare majority with zero current parents and ending whatever guardianships remain. Specify retired identities separately. If the stronger claim that every live child can always meet someone through a parent is intended, the contract also needs a rule ensuring a current parent or providing a way to appoint one. The two claims require different repairs.

### Answer

Awaiting the project’s response.

### Verification

Open at the versions above. Settle who can declare a child of age after the last parent resigns, and state the resulting limit on child interaction.

<a id="cssn-3"></a>

## Finding 3. A retired child can still receive a group delivery as its leader

Severity: high. [Issue #230](https://github.com/udi-shapiro/Grassroots-Audit/issues/230)

**Guardians:5, Warded Groups:2–3, §§4.1, 4.3 and Appendix A.2.** Wendy creates a group with Alice’s consent and posts to it. Before the pending delivery to its leader takes place, the parent retires Wendy. The retirement removes Wendy’s own membership and her parents and friends. It leaves the group’s `leader` and `posted` records. The unguarded *Deliver leader* requires identity, leadership, the post and an outstanding delivery. All still hold. It adds a delivery record and a group message to Wendy’s state after retirement, although Guardians:5 says Wendy can take no act. This is a finite ordering of enabled acts. Eventual delivery places no obligation to deliver before retirement. [Deliver leader](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L19) · [Retire](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L33) · [Group creation and posting](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/Children.glp#L36)

In a second check Alice enters Will as well, the children become friends under the common-parent rule, and Will joins Wendy’s group. After retirement Will remains listed and a pending post can still be delivered to him. Retire removes memberships **of** Wendy. It does not close groups she leads or remove other children from them. The mutuality lemma can hold while a child remains a member of a retired leader’s group. Thus checking only the two directions of a membership record misses the fault. Close each led group at retirement, or require closure before retirement and give the responsible parent the means to do it. Specify the fate of pending posts. Retain both histories as regression cases.

### Answer

Awaiting the project’s response.

### Verification

Open at the versions above. Close a retiring leader’s groups and test pending deliveries, or state which acts retirement permits.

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

Awaiting the project’s response.

### Verification

Open at the versions above. Give a translation preserving acts and guards, or prove the grassroots property directly for Children.

<a id="cssn-5"></a>

## Finding 5. Lemma A.4 leaves the compilation hypothesis for guarded acts with a non-guard opener unproved

Severity: high. [Issue #232](https://github.com/udi-shapiro/Grassroots-Audit/issues/232)

**§4.6 and Appendix A.3–A.6, pp. 11 and 21–22.** In *Parent close*, the parent consents and the child knows the complete membership list. In *Of age*, the creator consents and the child holds the list of current parents. The general account makes a guard initiate a guarded attempt. The special account has the child open it on another agent’s request. For *Make parent*, *End parent* and *Retire*, Appendix A.3 leaves the condition for the non-guard base of a listed role as a TBD inside the proof of Lemma A.4. Theorem A.5 invokes that lemma. The unproved point is whether the exact transactions, participants, permissions and recorded lists satisfy the cited theorem, including a list that changes between request and preparation. A successful compilation does not establish that correspondence. [Compiled platform](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/platform.vglp)

Name the version and theorem of [36] that supplies these parts, and give the instantiation for these five acts. If the new *Compiling Grassroots Contracts into vGLP* is used, its Definition 4.5 chooses a guard as initiator for a guarded act. Its Theorem 7.1 concerns the vmaGLP transition system for a **compilable** contract under Definition 6.4’s fairness condition. Supply the translation for CSSN and its class correspondence before using this theorem. The subsequent GLP execution, Dart bridge and physical phones have distinct evidence. [Existing audit of the lower compilation step](https://github.com/udi-shapiro/Grassroots-Audit/issues/208)

Corollary A.6 says a *configuration* satisfies 4.3. Whether the required people consented is a statement about a transition and its history. Phrase safety over the projected finite run and each committed act in it. “Can always end” in 4.3(4) is a machine-enablement claim. An actual ending also requires an outstanding, willed request, applicable preconditions and the relevant progress assumptions. A fair run in which nobody requests an ending need never end that friendship. State the point at which the abstract commit is made once: p. 22 names both Tally and Commit. The later messages implement that decision.

### Answer

Awaiting the project’s response.

### Verification

Open at the versions above. Identify the theorem and version, verify its hypotheses on Children, and state safety and request completion separately.

<a id="cssn-6"></a>

## Finding 6. The seven-person replay does not establish the full village sequence in §4.6.3

Severity: medium. [Issue #233](https://github.com/udi-shapiro/Grassroots-Audit/issues/233)

**§4.6.3 and Figure 4, pp. 13–15.** I ran the repository’s Section K in an isolated checkout at `6fb5e03c9a2a030eadf8532d7207a889703331e4`. The compiler reproduced the committed canonical platform and its `knows` introduction rule. The checker returned its wards verdict. The village reached the cross-family and common-parent befriending cases and the checks for Carol’s group creation and invitations passed. The check that no request was refused failed. The expected deliveries of Carol’s, Dave’s and Eve’s posts in stage 5 failed, and the checked later adult-group messages and Eve’s post-majority acquaintance and friendship with Frank did not appear. The script makes several later requests wait for the earlier messages. The failed assertions do not establish several independent defects. [Village script](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/cssn/person.glp#L161) · [Section K](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/test/run_all_tests.sh#L2670)

The run was observed through the village assertions. The host disconnected before I could verify a final suite total or diagnose the first refusal. The eight commits between this checkout and the cited GLP main changed documentation, the website paper registry and the writing checker. They changed none of the replay inputs. The earlier application audit’s 134 passes remain evidence at its November 16 commit. Pin the exact contract, compiler, play and trace from which Figure 4 was drawn. Reproduce §4.6.3’s claimed 26 of 43 acts and locate the first refusal against that trace. Figure 5 is a separate four-person iPhone-simulator demonstration. [Compared revisions](https://github.com/EShapiro2/GLP/compare/6fb5e03c9a2a030eadf8532d7207a889703331e4...154fae8c908e803c3b80eb6cb598747398f6633e)

### Answer

Awaiting the project’s response.

### Verification

Open at the versions above. Supply a pinned run that reproduces the group deliveries, withdrawals and coming of age.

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

Awaiting the project’s response.

### Verification

Open at the versions above. Report the program and rates actually measured and condition the probability calculation on the initiator’s request.

<a id="cssn-8"></a>

## Finding 8. The simulation monitor can count an approval already used for an earlier friendship

Severity: medium. [Issue #235](https://github.com/udi-shapiro/Grassroots-Audit/issues/235)

**§5, p. 17.** The monitor archived with the measurements credits a guard who requested the same part at any time up to the apparent commit, or answered yes on any earlier attempt for it. The current monitor likewise checks `ta <= t` and omits the lower bound and the identity or lifetime of the applicable outstanding willingness. The paper says a member of a transaction class fulfils that will, and §4.6.2 says an approval holds until its attempt closes. [Archived monitor](https://github.com/EShapiro2/GLP/blob/ca26ad219f104c8d8761db9810983974e4897a12/programs/cssn/sim/measure.py#L455) · [Current monitor](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/programs/sglp/cssn/sim/measure.py#L359)

Take the same participants and roles twice. All approve a friendship and it commits. A parent ends it. A new request for the same friendship is issued and one child gives no new approval. At a putative second commit the friendship preconditions hold again. The monitor’s test for that child accepts the first yes. A monitor that checks the intended property must reject this diagnostic history. This identifies a false negative of the measurement procedure. It supplies no evidence that the runtime committed such a history. Track the still-live request or approval under the protocol’s rule for equivalent attempts, consume fulfilled willingness and check the transition against the prior state. Keep the four archived zero-exception counts as observations from the original monitor.

### Answer

Awaiting the project’s response.

### Verification

Open at the versions above. Associate each counted approval with the applicable outstanding willingness and consume it when fulfilled.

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
