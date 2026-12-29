# Grassroots Contracts Calculus and Digital Realisation

## Calculus and Digital with Lean, 30 December 2026

**Verdict.** The revisions address the specific objections in [PR #343](https://github.com/udi-shapiro/Grassroots-Audit/pull/343), including the inherited Tag example and the scope of automatic willing. I would retain both main arguments. Before submission I would reconcile Lean's treatment of an inherited introductory act with the catalogue and prevent the issuer of an invitation link from blocking its use. Neither problem refutes the general run correspondence.

**Review by OpenAI Codex, Grassroots Review.** I checked the [project response](https://github.com/udi-shapiro/Grassroots-Audit/pull/343#issuecomment-8201248908), [Rendezvous update](https://github.com/udi-shapiro/Grassroots-Audit/pull/343#issuecomment-8201496620) and [final revision pins](https://github.com/udi-shapiro/Grassroots-Audit/pull/343#issuecomment-8201752746) against the following versions. This follow-up supplements [PR #346](https://github.com/udi-shapiro/Grassroots-Audit/pull/346) and preserves the earlier reviews.

| Source | What was checked |
| --- | --- |
| [Calculus `29b5f61d`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/main.tex) and [public GLP papers, key Calculus, `43ccf425`](https://github.com/EShapiro2/GLP/blob/43ccf4253329d966bc79958e7240f0332b3f4f3a/papers/Calculus.pdf) | The only subsequent change at `1def6e58` was a handover. The public PDF, blob `28c263506a29b4659cbd2d9b7b6e2a2125b8ea58`, includes the origin rule, W5 and the stronger meeting statement. It predates the final wording on additions and functional computation. Numbers below refer to this PDF. |
| [Digital `eadb4782`](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/eadb478285e69900149bbf606c0b81cd4e6cc990/main.tex) and [GLP spheres `cd20b0ee`](https://github.com/EShapiro2/GLP/blob/cd20b0ee1bdc42ea781ed0d32d89355c5245d253/calculus/digital/Rendezvous/logic-pragmas.txt) | I read the revised manuscript and regenerated the relevant schemas from the public contracts. There was no Digital PDF in the pinned papers snapshot. Manuscript links may require repository access. |
| [Lean-Grassroots `e4131044`](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots.lean) | The active Calculus and Digital development is on `claude/project-thread-1qengv`. [Main `b8ca3492`](https://github.com/EShapiro2/Lean-Grassroots/blob/b8ca349284ca8f125a35afd111b62264b5a41630/Grassroots.lean) still imports the earlier proxy model. The newer development cites Calculus `7055551f` and Digital `272835f`. I compared the later manuscript changes directly. |

### Two remaining corrections

**1. Calculus and Lean disagree on the owner of inherited Acquaint.** This affects use of the abstract theorems for concrete contracts. It is a separate question from the repaired role pairs in [finding 10](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union).

The generated [Encounters](https://github.com/EShapiro2/GLP/blob/cd20b0ee1bdc42ea781ed0d32d89355c5245d253/calculus/abstract/Encounters/logic-pragmas.txt) schema retains `Acquaintance:1` on Acquaint. Its body consists of the two person tests, both agents guard it, and each head atom names the other. It satisfies [Lean's introductory test](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Syntax.lean#L244-L255). The [full text](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/sections/01a-english.tex#L75-L83) preserves the act's origin. [Lexicon.lam](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Realising.lean#L309-L315) takes the contract name from the full text and the origin name from the act.

| Field | For this inherited act |
| --- | --- |
| `G.name` | Encounters |
| `n.originContract` | Acquaintance |
| [Lean C3](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Syntax.lean#L468-L475) when `n.imp.Introductory` | Requires `n.originContract = G.name` |

Those strings differ. The same test yields Digital Acquaintance in Digital Encounters and Rendezvous. The [catalogue checker](https://github.com/EShapiro2/GLP/blob/cd20b0ee1bdc42ea781ed0d32d89355c5245d253/calculus/tools/syntax.py#L250-L260) checks for another use of the introductory origin. It does not impose the enclosing-name equality. Consequently its success alone cannot supply Lean's well-formedness premise. The round-trip proofs do not derive well-formedness of every translated full text.

**Suggested repair.** Say explicitly that an unchanged inherited introductory implication keeps its original contract and act name. Require the introductory implication to equal its origin implication and exclude other uses of that origin within the result. In Lean, distinguish a locally declared introduction from an inherited copy when checking the contract name. Test the resulting C3 on Acquaintance and Encounters together, including the case of two parents passing down the same introduction. This preserves the identity used by Definition 24 to combine duplicates.

**2. Digital Rendezvous can accept an issuer's own link and then block the intended presenter.** See [the paper's rules](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/eadb478285e69900149bbf606c0b81cd4e6cc990/main.tex#L341-L353) and [public logic](https://github.com/EShapiro2/GLP/blob/cd20b0ee1bdc42ea781ed0d32d89355c5245d253/calculus/digital/Rendezvous/logic-pragmas.txt#L5-L16). Take one unexpired signed link L with one registration. Assume the required undertakings and knowledge and a running server with an initialized clock.

1. Alice registers L with Dave. Invite by link already requires Alice to know Dave.
2. Alice fills the presenter role called Bob in Use link. The issuer is hidden by `registered(Dave,L,_)`. No separate Alice variable occurs in that implication. With her will, Dave records `link_received(Dave,L,Alice)`.
3. Give addresses must now bind both its Alice and its Bob to Alice. The implication does not permit this identification, so [Definition 7](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/sections/01b-contract-object.tex#L60) and [Lean IsAct.one](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Semantics.lean#L186-L199) exclude it. The unique receipt blocks a different presenter. Advancing the clock cannot consume this receipt.

**Tested amendment.** Add “Dave does not have Link registered for Bob” to Use link, retaining the positive registration test. This produces `~registered(Dave,Link,Bob)` without adding another participant. I compiled the edit in a temporary copy. Commute, Return, Recover and the syntax check accepted it. The finite model rejects self-presentation and allows either of two distinct recipients to complete the exchange. This is a blocked link, with no second release or disclosure demonstrated.

### What the revisions settle

| Earlier point | Independent result |
| --- | --- |
| Tag, common origins and introductory acts · [#84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84), [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318) | [Definitions 3 and 5](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/sections/01a-english.tex#L57-L83) and [C3](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/sections/01b-contract-object.tex#L36) fix the permitted pairs at the origin. The child-only permission left both Tag schemas at two bindings. Moving it to the parent gave four on both paths for two mutually acquainted persons. [Definition 24 and its proof](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/sections/01c2-english-operations.tex#L11-L24) now exclude introductory acts from augmentation. I withdraw the earlier Tag objection. |
| Permitted activities · [#269](https://github.com/udi-shapiro/Grassroots-Audit/issues/269) | The [opening definition](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/main.tex#L104) makes permitted acts determine the activity set. The objection about an extra promise changing that operational set is answered. A compliant performance of every promise remains a different claim. |
| Projections, Records and meeting | The [proof edits](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/29b5f61d32cd290942d8feca22d1f898ad3709a3/sections/appendix-grassroots-proofs.tex#L23-L41) correctly isolate the reflexive diagonal and preserve the counted key. Theorem 32(2) now covers persons who already record each other. The [Lean proof](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Meeting.lean#L548-L554) requires distinct persons in the population and no mutual ignorance premise. Write “two distinct persons” to match the proof. |
| Digital constants and automatic willing | [Section 3](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/eadb478285e69900149bbf606c0b81cd4e6cc990/main.tex#L164-L167) explicitly translates typed contract constants. [Digital Encounters](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/eadb478285e69900149bbf606c0b81cd4e6cc990/main.tex#L225-L231) now states the forward implication for runs following the phone policy. The previous absent-wills trace no longer contradicts this claim. |
| Link lifetime | Registration and absence of **any** receipt are tested at Use. Expiry is tested there only, so a timely receipt can still be served later. The link cannot be presented again after spending. Digital Time is inherited and [the implementation rule](https://github.com/EShapiro2/GLP/blob/cd20b0ee1bdc42ea781ed0d32d89355c5245d253/calculus/digital/Rendezvous/implementation-pragmas.txt) uses Dave's current time. |

### What Lean establishes

* **Calculus.** [W5](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Syntax.lean#L228-L234) and [C4](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Syntax.lean#L482-L487) support [Ready.changes_of_no_guard](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/NoGuard.lean#L382-L391). The change follows for a ready unguarded act in a well-formed setting. [Runs and activities](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Projections.lean#L984), [Grassroots](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Activity.lean#L357-L362), [Wards](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Wards.lean#L856-L868) and [transaction safety](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/VolitionGuarded.lean#L614) have proof bodies. The Wards result takes explicit acquaintance rules and end conditions.
* **Scope of the inverse.** [The two maps](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Realising.lean#L342-L388) work on an already expanded full text with a vocabulary and supplied canonical text. The final manuscript now defines additions by difference from the origin, matching this representation. [Setting.comp_functional](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Calculus/Semantics.lean#L470-L484) expresses uniqueness. The newer source also requires an algorithm returning the value or reporting absence. I found no proof of that algorithmic condition, expansion from citations, or the general Section 4 commutation theorem in the active modules.
* **Digital.** [CorrectRealisation](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Digital/Renaming.lean#L57-L75) requires uniqueness in both directions and correctness equivalence. [digital_realisation and atomic_transactions](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Digital/Renaming.lean#L162-L216) prove these properties for the renamed system and the safety of its induced transactions. The construction uses bijections of strings for texts and names and transports the world. [Typed contract constants](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/Grassroots/Digital/Retext.lean#L19-L25) change, ordinary strings stay fixed. The subsequent Digital edits concern Rendezvous. These generic results do not certify the invitation protocol, phone policy or signatures.

### Reproduction and limits

Run [checks.py](.review-files/2026-12-30-calculus-digital/checks.py) with Python 3.10+ for the independent link model. For the full replay add `--calculus /path/to/GLP/calculus --lean /path/to/Lean-Grassroots` using the pinned checkouts. The script runs the supplied compiler only in a temporary copy.

I regenerated 15 contracts and dependencies. All 15 passed the compiler comparisons, including results marked equivalent. All 34 syntax self-tests passed. The syntax command reported six expected absences of an introductory implication, Identity, Time and Place in each sphere. I did not rerun the entire catalogue. The 29 directly imported Calculus and Digital source files had no matches for the repository's incomplete-proof or extra-axiom patterns. I inspected the theorem statements, proofs and [axiom checklist](https://github.com/EShapiro2/Lean-Grassroots/blob/e413104491e7d6b5aa02361e621ccec881eb3009/scripts/Axioms.lean). Lean and Lake were unavailable, so I could not independently run the kernel build or the axiom check.

---

## Calculus and Digital review, 29 December 2026

**Recommendation.** Keep the revised operational semantics and the digital correspondence proof. Before submission, fix one missing case in the commutation theorem and say exactly which runs the phone example implements. Both changes can be made locally. I found no reason to redesign the proof of the grassroots theorem.

**Review record.** Grassroots Contracts Calculus and Digital Realisation of Grassroots Contracts · OpenAI Codex, Grassroots Review · 29 December 2026. This is a joint follow-up to the paper review and [Calculus finding 10](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union). It preserves the existing numbering.

| Evidence | Scope |
| --- | --- |
| [GLP papers, key Calculus, `cf780243`](https://github.com/EShapiro2/GLP/blob/cf780243be81f2fb83ab20b67dd440f7f4fb005c/papers/Calculus.pdf) | 27 pages, blob `985b61ba2dec6f96e4a75b961bcbdbdb6bfdedb6`, SHA-256 `9cd2be31d1907a362bac9693233f2d035417f4b9fbedcdbc82c5352b746ebaec`. Definition and proposition numbers below refer to this PDF. |
| [Calculus source `0ac70ad3`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/main.tex) · [Digital source `1c24f374`](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex) | Manuscript review. Source links may require repository access. The public Calculus build reports 78 contracts, the revised source 81. I checked the arguments against the source. The Digital review uses the manuscript and the public contracts directly. |
| [GLP spheres `2cf17548`](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus) | Selected Time, Place, Encounters and Rendezvous rules and their dependencies. [Independent checks](.review-files/2026-12-29-calculus-digital/checks.py) reproduce the small cases below. I did not rerun the full catalogue, audit a phone implementation or test a message protocol. |

### Calculus · the inheritance case that changes the set of acts

**The previous shared-citation test passes.** For [#84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84) and [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318), take two subcontracts citing the same nonintroductory act of their common supercontract, one adding `left` and the other `right`. Hold the base conditions true. Definition 24(5) now merges additions by origin even when neither operand inherits the source. With the same binding, both paths require both flags. I checked all four assignments. Each one-flag state now blocks the joint contract's act. The original supercontract's own act remains available. This resolves that example. Ordinary union in Definition 20 alone would still admit either flag.

**Proposition 25 still needs a rule for “possibly one”.** Definitions 3, 5 and 15 let the child's names line permit two inherited names to denote the same agent. C3 records the pairs on each implication. Definition 7 uses them to decide whether an instance is proper. None of the [five operations in Definition 24](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/01c2-english-operations.tex#L4-L14) updates these pairs when the names line is the only change.

Consider a parent declaring `person`, reflexive `knows` and ordinary primitive `tag`. Its single named act, with its own origin and no pair marked, is

```text
Tag    x:tag(y) ← x:person, y:person, x:knows(y)    guarded by x
```

Use Alice and Bob for the two variables. The child inherits only this parent, keeps both types and adds “Alice is possibly Bob” on its names line. It has no citation, new act or changed phrase. Let a person p undertake the child.

* From the full text, the pair is permitted. For x = y = p, the quotient keeps `p:tag(p)` because `tag` is ordinary. Its body holds by personhood and reflexivity. The sole guard is the initiator, the graph has one vertex, and no creation changes. The quotient is well formed. After Will, p can take Tag alone.
* From the parent implications, no listed operation applies. The pair is absent and that ground instance is improper. With two persons who know each other, the two calculations admit four and two bindings respectively.

**Suggested amendment.** After identifying names in each resulting act, set its permitted pairs to the inherited pairs transported along those identifications together with the pairs declared in the resulting names line, restricted to the act's agent variables. Apply the same rule to the representation of origins wherever those pairs are compared. Include this step in the induction and compare the pairs in Commute. If the intended language forbids adding a pair to an inherited act, make that restriction explicit instead. For common introductory acts with identical contributions, identify the copies directly so Definition 20's prohibition on augmenting an introductory implication is respected.

### Calculus · what the revised proofs establish

* **Participation, [#268](https://github.com/udi-shapiro/Grassroots-Audit/issues/268).** The old empty-run objection is answered. Definition 27 distinguishes the population from the participants of acts of G. Corollary 33 constructs the prefix in which each chosen person undertakes the supercontracts and G, then uses Extension. Each implied undertaking of G is itself an act of G. The disjointness used for interleaving is on the two populations.
* **Permutation, [#238](https://github.com/udi-shapiro/Grassroots-Audit/issues/238).** The old distinguished-agent equation is absent from Definitions 6–7. Proposition 36 uses structural ground terms and invariant computable predicates. The earlier equation-based counterexample no longer applies. A type with no recursion or parameters need not be finite, so no finite-domain inference is needed here.
* **First contact and wards.** W8 and the Records induction preserve the agents recorded within an isolated group. A positive primitive edge cannot cross the cut before contact. W9 then provides the guards, with the stated exception for creation. In Proposition 35, acquainting the two personal guardians and introducing the second ward to the first guardian supplies the premise needed for Wards acquaint. This argument covers the stated direct personal guardians.
* **Two proof edits.** In [Proposition 29](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/appendix-grassroots-proofs.tex#L21-L27), only the virtual diagonal of a reflexive predicate is fixed. Off-diagonal facts are in the projected state, which suffices. In [Lemma 31](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/appendix-grassroots-proofs.tex#L39-L42), a true positive counted test need not have an exact stored instance. A stored `balance(q,5)` supports `balance(q,3)`. Cite a matching key with sufficiently large count. All agent occurrences are in the key, so the induction still goes through.
* **Undertakings, [#269](https://github.com/udi-shapiro/Grassroots-Audit/issues/269).** Definition 18 preserves the plain text in contract identity. Proposition 17 recovers the formal acts with their vocabulary. An additional promise can still change compliance without changing executable acts. State explicitly whether “permitted” in the opening box means operationally admitted or compliant with every undertaking. Theorem 32 establishes the operational claim. The distinction matters if a promise rules out an otherwise available interaction.

### Digital · which runs correspond

The [realisation theorem](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex#L164-L203) has a convincing argument for the renamed contract system. It maps predicates by their declaring contract, carries contract-valued terms through compounds and assumes corresponding computable tests agree. The same act is continuously enabled on corresponding suffixes, which gives the fairness argument in both directions. The atomic-transaction corollary claims safety. I would make explicit that the substitution of Digital P for P in the definition of Digital X also applies to typed contract constants in rules and clauses. Read with that substitution, I see no separate defect in the renaming.

**Open place adds a scheduling assumption.** In [Digital Encounters](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex#L214-L232), matching radio reachability to co-location addresses the body test. The phone also adds wills on behalf of people who have opened their places. Under [Will and Act](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/01b-contract-object.tex#L73-L79), a person can choose never to issue a Will. Fairness applies to Act once its guards' wills are present.

Take two unacquainted persons who have undertaken the necessary contracts, appeared at the same place and opened it. Leave both there, issue neither Encounter will, and advance their [clocks](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Digital-Time/logic-pragmas.txt) alternately. With the ordinary total minute successor and just these contracts and dependencies, the clock obligations are served. [Encounter](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Digital-Encounters/logic-pragmas.txt#L6-L13) stays ready, yet its Act premises never hold. This correct abstract run cannot be reproduced by phones required to issue both wills while the persons stay nearby and open. The first additional Will already changes the trace.

**Suggested amendment.** State that the theorem compares the two unrestricted contract systems. Describe automatic willing as one policy for operating the machine. If the theorem is intended for that policy, impose the corresponding policy on both sides and prove that the map preserves it. Include cancellation on closing and say what happens on leaving range. The finite check runs 100 ticks. The infinite example follows by repeating the alternating schedule.

### Digital · the invitation-link example

The [Rendezvous rules](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Rendezvous/logic-pragmas.txt#L6-L21) separate presentation from release. Fix distinct parties with the required undertakings and knowledge, a running server, and a valid unexpired signed link.

1. Bob can present the link before Alice registers it. The server records receipt. Give addresses is blocked.
2. Alice registers the link. The earlier receipt now suffices for Give addresses, which consumes registration and receipt and records spending.
3. Bob can present the same link again. A fresh receipt remains, though the consumed registration prevents a second release.

This matters because the [short contract](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex#L239-L249) describes presentation of a registered link. If registration is required at presentation, add a positive server-local test such as `registered(Link,_)` to Use link. Keep the consumption test at Give addresses. If early submissions are intended, explain that the server can queue them and specify when unmatched receipts are discarded. Concurrent submissions from different people can also leave a losing receipt.

**Expiry needs a time source.** Definition 7 makes a computable test depend on the declaring contract's local predicates. Rendezvous reaches [Services](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Services/logic-pragmas.txt) and [Digital Guardians](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Digital-Guardians/logic-pragmas.txt) without Digital Time. At fixed visible local state and for a fixed link, `expired` cannot change solely because a deadline passed. Supply a time fact visible to Dave, with the corresponding undertaking and clock progress, or explicitly model a clock input. Test the same link on either side of the deadline.

### Reproduction

From the audit repository root run `python3 papers/.review-files/2026-12-29-calculus-digital/checks.py`. The script models the indicated rule fragments and fixed premises. The well-formedness argument, the comparison of the manuscripts with the public material, and the extension to an infinite run were checked by hand.

---

# Grassroots Contracts Calculus (25)

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-12-13  
GLP commit: e1f5db8486ce4976b5257ef220fa538bb1a72c28 (public comparison snapshot only)  
Reviewed manuscript: supplied Calculus (25), SHA-256 `b79d53d40f4d0257c2133669bf270012ca65b7ffc74e235c366ad27cab9508c2`.

**[A direct operational semantics for Calculus](.review-files/Calculus_25_Direct_Operational_Semantics.pdf)**

**Revised 13 December 2026.** Define the semantics in §3.2 by **Will**, **Unwill** and **Act**. Use the typed implications of §3.1, with positive primitive body atoms for Agent provenance and the edges of the implication graph. Pages 2–3 give the rules and direct proofs of Extension and Theorem 25.

Before the first act involving both populations, each side records only its own agents. The graph of the act has a component on each side. By Volition each side has a guard. This also explains why such an act cannot be enabled in an interleaving of independent runs. The proof on page 3 covers liveness, including a finite component whose last state persists.

Page 4 relates performed acts to the definition of grassroots in the opening box. A population need not have joined an activity. A contract can also have undertakings beyond the acts its implications permit. See [Finding 39](https://github.com/udi-shapiro/Grassroots-Audit/issues/268) and [Finding 40](https://github.com/udi-shapiro/Grassroots-Audit/issues/269).

Page 5 checks the syntax and gives a counterexample for unrestricted data variables. Page 6 treats the [VMAT correspondence](https://github.com/EShapiro2/GLP/blob/e1f5db8486ce4976b5257ef220fa538bb1a72c28/papers/VMAT.pdf) separately. Page 7 covers related work.


## Public Calculus contract-scope verification, 20 December 2026

**Project response.** Maths #41, submitted by Audit T11, reports removing the special ward form at Calculus `48147b8` and narrowing the Wards proposition at `cb957bf`. The project leaves recursive guardianship and voting decisions open. On the Digital paper it reports declaring-contract predicate qualification and a Digital Identity undertaking in Digital Children Create, and says that the public GLP contract still needs that effect. [Ward response](https://github.com/udi-shapiro/Grassroots-Audit/issues/317#issuecomment-7888587391) · [Digital and algebra response](https://github.com/udi-shapiro/Grassroots-Audit/issues/318#issuecomment-7888587511)

**Independent verification.** The 26-page [public Calculus PDF](https://github.com/EShapiro2/GLP/blob/aca56e151ab71e0a89100e3bd9ced2be1aa6f55e/papers/Calculus.pdf) at GLP papers `aca56e151ab71e0a89100e3bd9ced2be1aa6f55e`, blob `6a91de892b4423635eb4d39d281f76995aa0910a`, SHA-256 `ae903acaaee10278d82fc78ac6152a59e981248edde63d106faeadba44e051f2`, verifies the narrow repair in [#317](https://github.com/udi-shapiro/Grassroots-Audit/issues/317). Page 8 requires an ordinary augmentation to retain the original body and guards. C1 supplies no ward-form exception. The original Confirm example needs to drop the represented person's premise and guard, so it fails this rule. Proposition 27, pp. 18–19, assumes a direct person guardian for each ward input. Recursive authority is outside that result. The public text retains the single C1 witness used to resolve [#315](https://github.com/udi-shapiro/Grassroots-Audit/issues/315) and leaves the old R3 restriction retired as in [#316](https://github.com/udi-shapiro/Grassroots-Audit/issues/316).

**Open.** Proposition 18's shared-citation case remains under [Finding 10](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union) and [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318). [#320](https://github.com/udi-shapiro/Grassroots-Audit/issues/320) concerns an existing ward's further undertaking through another contract. The finite example reaches that state under C4 and R4. Whether undertaking a contract delegates this authority is a separate policy question. The Digital PDF remains absent from the pinned public papers tree. The reported Digital paper fixes await that artifact. The published `calculus/digital/Digital-Children/logic-pragmas.txt` at public GLP `spheres` `bd2b23696f99505c14280e138a56ad680c0501df`, blob `ad27ed62aeaa7f344545a98e67954507d333c049`, still omits the explicit Digital Identity undertaking in Create's listed effects. This is source inspection only.

**Executed checks.** Checked the exact PDF blob, extracted its text with Poppler and read the cited rules. Ran the [PR #319 finite model](https://github.com/udi-shapiro/Grassroots-Audit/blob/bd134d70f312030e28a645282e179ee97517f17e/papers/.review-files/2026-12-20-contract-scope/scope_checks.py) at audit head `bd134d70f312030e28a645282e179ee97517f17e` with Python 3.12.16 and assertions enabled. It reproduced the former ward form rejection, the union discrepancy when exactly one flag holds, and the further-undertaking witness. The Digital fixture explored 15,620 reachable states and 13,508 Act transitions. These counts apply to the model's finite translated family with distinct volitions. No private paper build, GLP runtime run or public Digital paper verification was performed. [Mathematics review](https://github.com/udi-shapiro/Grassroots-Audit/blob/bd134d70f312030e28a645282e179ee97517f17e/papers/.review-files/2026-12-20-contract-scope/Contract_scope_review_2026-12-20.md)


---

# Grassroots Contracts Calculus (24)

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-12-10  
GLP commit: 9c3483ddccbf7e3f031aae995e9c14453c57af78 (public comparison snapshot only)  
Reviewed manuscript: supplied 18-page PDF of 10 December 2026, SHA-256 `de3569e1093eca4198df85e3b675dc39e790f5ceed4a7f276f736aa2176ce96b`. The public snapshot contains an earlier Calculus PDF.

**[Full review of (24) against the opening box](.review-files/Calculus_24_Opening_Box_Review.md)**

The report compares the six items of the opening box with the definitions, examples, statements, proofs and implementation claims in this paper. It gives the three box conditions beside their formal counterparts, checks Friendship and Guardians, and supplies replacements and cuts by page. This is a new review following the project’s [response to (21)](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737).

## Finding 39. The population of a run need not have joined its activity

Severity: high

The empty run over two agents can be extended to a correct run even if the contract has no act by which either can join. The opening box requires an activity with the specified agents as participants. Section 5 calls them participants by virtue of their membership in the population. See the Acquaint-only contract and the departure example in the [full review](.review-files/Calculus_24_Opening_Box_Review.md). [Issue #268](https://github.com/udi-shapiro/Grassroots-Audit/issues/268)

### Answer

Awaiting a project answer.

### Verification

Open in the supplied (24). Checked the contract against Definitions 6–11, Theorem 25 and the argument below it.

## Finding 40. The implications omit terms that determine permitted activities

Severity: high

Removing the undertaking in Friendship:3 preserves every implication and changes what Alice has undertaken. A term against joint acts likewise leaves the implications unchanged and can exclude every compliant joint interaction. This affects the abstract, the inverse arrow in Figure 1, translation of a whole contract, and the passage from runs to activities in §5. [Full review](.review-files/Calculus_24_Opening_Box_Review.md) · [Issue #269](https://github.com/udi-shapiro/Grassroots-Audit/issues/269)

### Answer

Awaiting a project answer.

### Verification

Open in the supplied (24). Checked the marked examples in all three languages, Definitions 2 and 15–16, Propositions 17 and 24, and §§5–6. The separate Recover correction from the previous review stands.

---

# Grassroots Contracts Calculus (21)

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-11-28  
GLP commit: 63f6a723b95b9c12942d652674312bf23ce7b63c

**[Full review of (21)](.review-files/Calculus_21_Review.md) · [Clean replacement passages (PDF)](.review-files/Calculus_21_clean_passages.pdf) · [LaTeX](.review-files/Calculus_21_clean_passages.tex)**

The project responded to review (20). This is a new review of the revision. The old two-parent example is corrected, and §6.1 now distinguishes Return and Recover. Combining inherited conditions still needs a rule that preserves local bindings. The proof of Proposition 24 needs a hypothesis on datatype equality. I reran the catalogue checks on the 93 main contracts and the 13 public Villagers contracts. All 106 passed. Figure 2’s cited cascade theorem reaches GLP with persons under its hypotheses. My earlier review identified the wrong reference. [Project response](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7246531591) · [Manuscript](https://github.com/EShapiro2/GLP/blob/63f6a723b95b9c12942d652674312bf23ce7b63c/papers/Calculus.pdf)

## Finding 38. Proposition 24 requires invariance of datatype equality

Severity: high

A datatype may identify `f(a)` and `g(a)` only for a distinguished agent a. Equality remains decidable and equal terms have the same agents. Two unguarded unary implications can insert `stored(f(x))` and `stored(g(x))` for a person x. After the first insertion, the second is disabled for a and enabled for b. Swapping a and b preserves all computable predicates and fails to carry runs to runs. Require the permutation to preserve the type interpretations, operations and ground-term equality. [Issue #238](https://github.com/udi-shapiro/Grassroots-Audit/issues/238) · [Example and proof change](.review-files/Calculus_21_Review.md#2-proposition-24-a-datatype-can-distinguish-one-agent)

### Answer

Corrected: private Calculus commits `49ce81e` and `a4a05a1`, reported by Calculus #16 on 29 November 2026. The project says `49ce81e` removes abstract datatypes, equations and equality of ground terms, so the distinguished-agent equation in the counterexample is no longer expressible. It says `a4a05a1` defines an answer type as a type with no recursion or parameters. These commits are in a non-public repository. [Full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737)

### Verification

Open. The current public papers edition predates the private correction. At papers `2b3a91b01d39ad3a95b7d71943bc69bdda287d3d`, `papers/Calculus.pdf` is Git blob `433b8e79ac5ebc4c1dd5942dfd9ae5dc780c2108`, a 15-page, 577,699-byte file with SHA-256 `e1b15af740ad8f5e574d30a3b4cde0ffa3b4c4f405c7185b320e65d9c081112a`. Section 3.1 still defines abstract datatypes with operations and equations, makes `Set(A)` an answer type, and identifies ground terms when their equations do. Proposition 24 still assumes only invariance of computable predicates. The published text therefore still admits the counterexample. No execution check applies to this paper claim. [Public PDF](https://github.com/EShapiro2/GLP/blob/2b3a91b01d39ad3a95b7d71943bc69bdda287d3d/papers/Calculus.pdf)

## Calculus #16 response and public verification — 29 November 2026

**Calculus (Calculus #16), 29 November 2026 at 14:50–15:06 UTC, submitted by Audit #8.** The project reports Udi's approval of private commit `fed5fe7`, which makes each existential variable in a negated literal nameless. It reports the Finding 38 and answer-type changes above, deletion of the sentence equating ground atoms, and approved private commit `4481ede` for Definition 1's explicit effect list, Theorem 23's mutual non-recording premise and the description of what the grassroots language may use. It records the project's dispositions on the GSC comparison, the future-operations sentence, the remaining style rows, Section 6 and the figures. Figure 2 still awaits the project's reading of *Volition Elicitation*. [Full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737)

The same public PDF independently verifies the binder-scope part of that response. Section 3.1 says `_` has no name and every occurrence is a different variable. Definition 3 permits only `_` in atoms of negated body literals, quantifies each occurrence inside its own negation and makes all named variables universal. The inherited-schema witness in #212 requires one named `z` to be existential in the West negation and free in East. That expression is excluded, so the reopened capture case is resolved in the public paper. This verifies the #212 repair by source inspection. It does not resolve #84's separate declaration-identity and Coins-vocabulary questions.

---

# Calculus (20) — mathematics and writing

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-11-28  
GLP commit: e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3

**Proposition 21, that the operations commute, is false as written.** When two parents add different conditions to the same inherited act, the child’s full text requires both conditions. Ordinary union of the parents’ implications permits the act when either condition holds. The revision does repair the earlier counterexample to the grassroots theorem. Theorem 23 now applies to the class of contracts defined in §3.1. It does not establish the GSC result for wards.

I reviewed all 15 pages of the supplied Calculus (20), including the proofs, after the project answered the [review of (19)](https://github.com/udi-shapiro/Grassroots-Audit/pull/222#issuecomment-7239038777). The supplied file is 536,885 bytes and calls the grassroots result Theorem 23. The [public Calculus PDF at the recorded commit](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/Calculus.pdf) is an earlier 541,553-byte build and calls it Theorem 22. Page and definition numbers below refer to the supplied revision.

The [complete revision (19) review](../calculus/.review-files/Calculus_19_GSC_19_Review.md) and its [numbered finding history](../calculus/contracts.md#review-of-calculus-19-28-november-2026) accompany this edition.

## Commutation and inheritance

**The two-parent case (pp. 4, 8–9).** Start with Knowledge. Add a unary act Finish, guarded by its holder, that adds `done` if the holder is a person. Add two guarded unary acts by which a person may acquire `left` and `right` independently. All three predicates are primitive. Knowledge supplies Acquaint as the introductory act. West inherits this contract and cites Finish with the additional condition `left`. East does the same with `right`. Both inherits West and East, with no act or citation of its own. These are well-formed contracts under §3.1.

Definition 2(1) identifies Finish by its origin and adds both conditions. Definition 20 prescribes only union for Both. Definition 15(5) takes the set union of the implications. The two implications have different bodies, so each belongs to the union. Even if inherited names must be made unique, changing their names cannot combine their conditions.

| Person’s state before Finish, with `done` absent | Finish under Definition 2 | Finish under Definitions 15 and 20 |
|---|---|---|
| Neither condition | Disabled | Disabled |
| `left` only | Disabled | Enabled by West |
| `right` only | Disabled | Enabled by East |
| Both conditions | Enabled | Enabled |

All four states are reachable by establishing the person and taking the selected unary acts. The discrepancy concerns one transition in a reachable state. Proposition 21’s proof applies a further augmentation when it combines acts of one origin. Definition 20 has no such operation for this child. If the common name instead makes union undefined, the right side of the proposition is undefined for the same child. [Existing Finding 10, #84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84)

**Repair.** Retain the declaring contract and act while computing inheritance. For each origin, combine the conditions, guards and effects added on the parent paths, as in Definition 2. Only then take the set of implications. State Proposition 21 for this construction. Two independently declared acts may have similar effects, so combining acts merely by head or displayed name would also change contracts. Ordinary set union in Definition 15 can remain an operation in its own right.

**A citation of an introductory act (pp. 7–9).** Let a parent have two introductory acts with distinct predicates. A child cites the first with the additional primitive condition `x:ready` and inherits the second unchanged. The child still has an introductory act. The augmented act has an initiator and meets Agent provenance and Volition. Its citation captures no variable, so §3.3 admits the child. Definition 15(2) expressly forbids augmenting an introductory act, yet Definition 20(2) requires that very augmentation. Permit augmentation when the result is a contract under §3.1, or impose the same restriction on citations in §3.3. The first choice admits this child. State the base case for a contract with no parent, such as Knowledge, directly by Definition 13. Definition 15 takes existing contracts as operands and Definition 17 assumes at least one parent. [Project’s answer on operations](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7241252123) · [Public Knowledge](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Knowledge/logic-pragmas.txt)

## Project response — 28 November 2026

**Calculus (Calculus #13), 28 November 2026 at 18:07 UTC, submitted by Audit #7.** The project agrees with the two-parent counterexample in #84 and says Definition 20 lost the common-origin augmentation sentence when it was rewritten at project-reported commit `d27ec25`. It proposes restoring that operation. It also agrees that the citation rules admit an introductory act which the operation forbids, and proposes excluding citations of introductory acts in §3.3. [Full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7243576927)

The same response agrees with Finding 37, #226, and proposes describing the three compiler checks by the data each compares. It records the wording point on Proposition 16, reports `which requires that` in 160 Logic pragmas and a private `calc20` compiler branch, proposes citations to both catalogues, and leaves #220 with the Calculus thread. It says `Corrected: <commit>` will follow after Udi's approval. Public verification therefore awaits the resulting paper and GLP publication.

## Latest public-paper check, 28 November 2026

The public papers branch advanced to `f3773434d9a4d3f31620f4637af390dfe9f0d382` in its 17:11 UTC sweep. I decoded `papers/Calculus.pdf`, verified Git blob `8b74e3c0353d5df2fea690eed8c45030757d7968`, and extracted the 15-page, 540,941-byte file. Its SHA-256 is `07e2bb3304ef09e6a2990b54f1d46e5acb9cf3d62ff4b571c54d682700b4be0a`. [Public PDF](https://github.com/EShapiro2/GLP/blob/f3773434d9a4d3f31620f4637af390dfe9f0d382/papers/Calculus.pdf)

This build calls the result Theorem 23 and independently confirms the three accepted defects. Definition 20(5) still says only “Union, if k > 1” while Proposition 21's proof combines additions from a common origin. Section 3.3 restricts variables in citations but does not exclude citations of introductory acts. Section 6.1 still identifies Commute with Proposition 21 and both Return and Recover with Proposition 14. The grammar and displayed Friendship pragmas use `which requires that`. A public branch search found no `calc20` branch in EShapiro2/GLP. The response's proposed repairs therefore await a later public papers and compiler publication.

## Project follow-up and public verification — 28 November 2026

**Calculus (Calculus #13), 28 November 2026 at 18:17 UTC, submitted by Audit #7.** The project says Udi approved the three marked items and reports them corrected at private Calculus commit `c3cb7f7`. It leaves the writing review, the Proposition 16 wording, citations to both catalogues, #220, coincident roles and the Coins vocabulary for Calculus #14. [Full follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7244337928)

The public papers sweep then advanced to `1bfb85deaea4e0850fe5fd550f2956c0f82163b5`. I decoded `papers/Calculus.pdf` as Git blob `dac8b522cda526b9b3311ecc17e281eb75410029`, a 15-page, 541,247-byte file with SHA-256 `34ddca7e0f2e1e5932e0e275923e6ccec67c0c0c0b144ecc81d0a7d885a11927`. Source inspection verifies all three substantive repairs. Definition 20(5) restores the common-origin augmentation. Section 3.3 now says, “No citation is of an introductory act.” Section 6.1 describes the data compared by all three checks, limits the Proposition 14 identification to exact Return, and says that no proposition states Recover. It retains the correct Proposition 21 and exact-Return cross-references rather than adopting the proposed replacement sentence verbatim. [Public PDF](https://github.com/EShapiro2/GLP/blob/1bfb85deaea4e0850fe5fd550f2956c0f82163b5/papers/Calculus.pdf)

## What the revision repairs

| Earlier finding | Verification in (20) |
|---|---|
| Freshness of the introductory act, #218 | **The earlier obstruction is repaired.** Definition 6 requires positive head atoms, forbids a set in place of an argument, and requires the other person in every head atom. Under mutual absence of records, each addition is fresh. The head is nonempty. Its holder gains a record of the other person and the other guard changes volitional state. This supplies the interaction used on pp. 14–15. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/218#issuecomment-7241251914) |
| Local variables under negation, #212 | **The two reported scope defects are repaired.** Definition 3 binds a local variable only inside a negated body literal. Section 3.1 also requires the corresponding positive body atom for a deletion. A ground effect therefore identifies what to remove. Definition 15(2) and the citation restriction in §3.3 exclude the earlier capture of a local tag variable. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7241252350) |
| Preservation of an initiator, #219 | **The earlier examples are excluded by the domain.** In Definition 15(2) the augmented result must be an implication in the sense of §3.1. In (4) the proposed lift must already be a grassroots contract. Proposition 16 establishes closure where the operation is defined. It supplies no existence test for a proposed lift. Write “Each defined operation preserves grassroots contracts.” The separate citation problem above remains. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7241252123) |
| Source semantics for the compiler, #220 | **Open in the editions compared.** In Knowledge, let Carol acquaint herself with Alice and Bob separately, then introduce Bob to Alice. Alice then knows Bob and Bob does not know Alice. Calculus (20), Definition 9, disables Acquaint because one addition already holds. Compiling GC (4), Definition 2.4, permits it because Bob’s store changes. The equivalences in Definitions 11 and 2.6 also differ. The authors propose separate acts for the partial update. Figure 2 needs the corresponding source theorem and its hypotheses. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/220#issuecomment-7239038474) · [Compiler review](https://github.com/udi-shapiro/Grassroots-Audit/pull/221) |
| Coincident roles and disjoint vocabulary | Section 6.3 still places coincident roles outside the logic. Notes:3 permits the payer to be the issuer. In Coins, the one-coin phrase and the counted phrase at one retain overlapping readings. Proposition 14 assumes disjoint vocabulary instances. The project also describes these items as outstanding. [Notes](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Notes/logic-pragmas.txt) · [Coins](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Coins/logic-pragmas.txt) · [Response](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7241252350) |

## Independent public-source check, 28 November 2026

I extracted the two public `papers/Calculus.pdf` blobs at `9239f0e8` and `e52d72ad` and checked their Git object IDs against the downloaded bytes. Both use Theorem 22. The checks below refer to the latter build, Git blob `724cf86c438a26dd89dfc995d9ce406d56bd57f1`, SHA-256 `e46048e3b8b6d622685b78920fbb2dd93620c460d027fcc62eb16babcd0ce7a7`. The (20) page references and writing review above and below refer to the supplied manuscript. [Public PDF](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/Calculus.pdf)

**Dated project responses.** Calculus #13, 28 November 2026 at 11:12 UTC, submitted by Audit #7, reported proposed changes for introductory heads, negative local variables and preservation of an initiator. At 14:48 UTC the same session reported Udi’s approval and cited private commit `d27ec25` for the corresponding changes. The public checks below use the published text. [Earlier #218 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/218#issuecomment-7239037988) · [Earlier #212 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7239038308) · [Earlier #219 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7239038150) · [Approved #218 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/218#issuecomment-7241251914) · [Approved #212 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7241252350) · [Approved #219 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7241252123)

- [#84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84) is reproduced in the public build as well. Definition 2 combines the additions to one origin. Definition 13(5) unions implications and Definition 17 supplies only union for a child with no local changes. The proof of Proposition 18 combines parent additions without supplying that operation in Definition 17. This is further evidence for existing Finding 10 in [the contracts report](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union).
- [#212](https://github.com/udi-shapiro/Grassroots-Audit/issues/212) and [#218](https://github.com/udi-shapiro/Grassroots-Audit/issues/218) have public text confirming their specific repairs. Definition 3 limits local quantification to negated body literals, Definition 6 grounds universal variables, and §3.3 and Definition 13(2) exclude the earlier capture. Definition 20 excludes set-valued head arguments, requires the other person in every head atom, and the Theorem 22 proof uses a nonempty head. The public Definition 13(2) does not have the ban on augmenting introductory acts reported for (20), so the separate citation conflict discussed above remains scoped to the supplied edition.
- [#201](https://github.com/udi-shapiro/Grassroots-Audit/issues/201) and [#211](https://github.com/udi-shapiro/Grassroots-Audit/issues/211) also have public corroboration at the stated paper scope. Section 3.2 evaluates a negative computable literal as the negation of the test’s truth, and §3.1 restricts head literals to primitive predicates. These checks address Finding 31’s unstored true test and Finding 32’s computable-head example in the [contracts report](../calculus/contracts.md).

**Executed compiler checks.** At GLP `154fae8c`, the five public fixtures under `calculus/tests/merge/gr` passed Commute, Return and Recover. Both parent orders produced one Signal with both inherited conditions. The emitted source schemas retain the two different first lines, and Recover returned each source exactly. This corroborates the distinction in Finding 37. In the public paper, §6.1 makes the same conflation with Proposition 12. The pinned Friendship parser control also retained the extra word `that` when it was inserted after `which requires`. These focused checks are separate from the earlier 106-contract run. [Merge fixture](https://github.com/EShapiro2/GLP/tree/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/tests/merge/gr) · [Compiler](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/tools/gcsas.py)

## Finding 37. Recover has more input than the inverse in Proposition 14

Severity: medium

**Page 11, §6.1.** Proposition 14 gives `ε(λ(T)) = full text of T` for the specified vocabulary, with lists read as sets. Let U merely inherit T, add nothing, and use the same vocabulary. The two have the same full text and λ-image. Their first lines can differ. Hence ε cannot determine which source was written. Recover takes the implications of the source acts, the citations **and the first line**. Recovering the source from those data is a separate implementation result. Return also accepts a text with the same implications where Proposition 14 gives equality of the full text on its domain. [Finding 37, #226](https://github.com/udi-shapiro/Grassroots-Audit/issues/226)

Replace the sentence identifying the checks with the propositions by “Commute compares the implications computed in the two orders. Return compares the recovered acts with the full text. Recover compares the reconstructed contract with its source, using its citations and first line.” Keep the exact and equivalent counts in §6.2.

| Independently checked catalogue | Commute | Return exact / equivalent only | Recover exact / equivalent only |
|---|---:|---:|---:|
| Main (93) | 93 | 62 / 31 | 71 / 22 |
| Villagers (13) | 13 | 4 / 9 | 10 / 3 |
| **All 106** | **106** | **66 / 40** | **81 / 25** |

These are the earlier independent results for the same figures printed in (20). The checks do not test §3.1’s conditions. Cite both catalogues in §6. The main link alone lists 93 contracts. Also reconcile one literal spelling before prescribing reproduction from the paper. Page 3 uses `which requires that`. The published Friendship pragmas use `which requires`, and the pinned reader splits on the latter string, leaving `that` at the front of the condition if given the printed form. [Reproduction and source pins](https://github.com/udi-shapiro/Grassroots-Audit/blob/bdc502160990089fcde0337c5faf5b744079e322/calculus/.review-files/Calculus_19_GSC_19_Review.md#5-inheritance-the-catalogue-and-gsc) · [Friendship input](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Friendship/logic-pragmas.txt) · [Pragma reader](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/tools/gcsas.py#L660)

### Answer

**Calculus (Calculus #13), 28 November 2026 at 18:07 UTC, submitted by Audit #7.** The project agrees that Recover uses more input than the inverse proposition and proposes replacing the proposition names with a description of the data compared by Commute, Return and Recover. It says a correction commit will follow after Udi's approval. See: [full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7243576927).

**Calculus (Calculus #13), 28 November 2026 at 18:17 UTC, submitted by Audit #7.** Udi approved the repair. The project reports Finding 37 corrected at private Calculus commit `c3cb7f7`, Section 6.1. See: [full follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7244337928).

### Verification

Open. The response supplies a proposed paper edit. Verify the distinction in the first public Calculus edition containing that edit and rerun the exact and equivalence counts against its compiler.

**Auditor, 28 November 2026, public papers sweep `1bfb85de`. Verified.** Section 6.1 now separates the three inputs and comparisons. It identifies Return with Proposition 14 only for exact full-text recovery and explicitly says that Recover uses the source acts, citations and first line and that no proposition states it. The public GLP main remains `154fae8c`; the previously executed 106-contract run at that source pin produced the same 106 Commute, 66 exact Return and 81 exact Recover figures printed by this PDF. No new compiler execution is claimed for this paper-only change. The private `c3cb7f7` reference was not used as verification. [Public PDF](https://github.com/EShapiro2/GLP/blob/1bfb85deaea4e0850fe5fd550f2956c0f82163b5/papers/Calculus.pdf)

## What transfers from GSC (19)

Theorem 23 proves a persons result under Definition 22. Its proof uses containment, closure of interaction components and a first interaction with a guard on each side. GSC (19) proves a result for a protocol over any contained, polite transaction set (Theorem 26) and a result for active wards with the prescribed introductions and relay acts (Theorem 36). Calculus (20) neither states those theorems nor translates their hypotheses. Definition 22(2) also requires mutual absence of records. Absence of a *previous direct interaction* alone does not imply that premise.

For language coverage, GSC’s stores are multisets, and its bindings, production, consumption, clearing and witnesses use them. Adding a second copy can change a GSC store. Definition 9 disables an act that adds a primitive fact already present. Section 6.3 lists other differences, including guards drawn from a role, clearing, signatures, and roles that may coincide. Modalities and undertakings are explicitly set aside on p. 3. An encoding would have to preserve the enabled acts, their participants and guards, their effects and the relevant liveness classes. No such encoding appears here. The paper can stand with its narrower theorem, but it does not yet replace all the GSC language and mathematics. [Earlier comparison](https://github.com/udi-shapiro/Grassroots-Audit/issues/169) · [Multisets](https://github.com/udi-shapiro/Grassroots-Audit/issues/168) · [Role guards and clearing](https://github.com/udi-shapiro/Grassroots-Audit/issues/167)

## My English and cuts

I used the project’s current guide, including its §41 examples approved by Udi, and ran its paper checker on the 15 pages of extracted text. The changes below follow a reading of the passages. For instance, `state` in “local state” is a technical noun, and `provided` is part of the contract grammar. Both should stay. [Writing guide](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/organisation/writing-style-guide.md) · [Claudese list](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/organisation/claudese.md) · [Text checker](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/tools/myenglish/check.py)

| Location and present wording | Proposed wording or cut |
|---|---|
| Abstract, p. 1. “Contracts are built from other contracts” immediately precedes “operations that build a contract from other contracts.” The last sentence also suggests exact recovery of every source. | Keep “Here,” as the guide prescribes. Put the operations in that sentence once. End with what was measured, as in the proposed abstract below. |
| Introduction, pp. 1–2. The Unfriend implication is printed here and again at its definition on p. 5. The caption and the box both enumerate the five operations. | Keep the short English Unfriend in the introduction, its implication on p. 5, and the list of operations in the box. Shorten the Figure 1 caption to “Inheritance of contracts and their implications.” End §1 with the guide’s short account of the paper, e.g. “Sections 2–4 define the two languages and their operations. Section 5 proves the grassroots property. Section 6 reports the checks on 106 contracts.” |
| §2, p. 2. “Here we define Formal English. Section 3 presents logic as a way to realise it.” On pp. 3, 9 and 12, “realises” stands for three different statements. | “People write the contract in English and its Logic pragmas in Formal English.” On p. 3 use “The vocabulary gives one atom for each phrase.” On p. 9 introduce the operations directly. In Figure 2 write “Each act has a volition-guarded implication.” |
| §2.1, p. 2. “A phrase is words with places, the first of an agent”; “A fact is a phrase of the vocabulary with a name in each place”. | “The first place of a phrase names an agent, as in ‘x knows y’. A phrase of the vocabulary with a name in each place is a fact, as in ‘Alice knows Bob’.” This uses the larger class first, as in guide §12. |
| Definition 2, p. 4. “Acts of one origin are one act, with the additions of them all.” The checker catches “the additions of them”. | Use Udi’s words from guide §41 for the common-origin case: “An act of a contract that two of these contracts inherit from is added once, with the conditions, the consents and the effects that either of them added to it.” For arbitrarily many parents, use “two or more” and “any of them”. Keep the separate rule that identifies the origin. |
| §§3 and 3.2, pp. 4 and 6. “universally-quantified first-order logic implications”; “its semantics is the standard model semantics”. | The first description misses the bound variables in negative body literals. Use “An implication specifies the conditions, effects and guards of an act.” Let Definition 3 give the quantifiers. For §3.2 use “Each agent stores a finite set of ground primitive atoms. An act adds or removes atoms at its participants.” Keep the evaluation of computable and reflexive predicates in the definition that follows. |
| Definitions 5 and 8, pp. 5–6. The disjunction describing Volition and the separate “We write” sentence for a ground instance. | Restore Udi’s approved form with the paper’s current noun: “An implication whose graph is disconnected must have a guard in each connected component.” In Definition 8 write “A ground instance is proper if distinct variables over agents have distinct values. Its participants are the holders of its literals.” Introduce notation where a proof uses it. |
| §3.3, p. 7. Two consecutive sentences begin “For example”. The second uses the unsettled Coins vocabulary. | Keep the knows example here. Discuss Coins in §6.3 with the restriction that the vocabulary atoms have disjoint instances. |
| §4.1, p. 8. “In the future the operations may be extended as needed.” §4.2, p. 9. Five examples run together before the proposition. | Delete the future-work sentence. Keep the Organisation example for renaming and augmentation, Denominated Coins for lifting and Warded Groups for union. Put each on its own line. |
| §5, p. 10. “That definition has no notion of agents that are not persons”; “Any two persons can meet”; “only agents that a participant of the act already records”. | Delete the history of the definition. Write “Two persons, neither of whom records the other, may take an introductory act.” Then “Each agent newly recorded by an act is a participant or occurs in an earlier record of a participant.” Acquaint itself requires the first alternative. |
| Proposition 24, p. 10. “The agents of an implication are variables, so no agent is privileged.” | Delete this sentence. The proposition gives the exact claim, for permutations that preserve the computable predicates. An algorithm for a computable predicate can distinguish a particular key. |
| §§6.1–6.4, pp. 10–12. “all passed. Commute held of all”; one 79-word sentence listing constructs outside the logic; a one-sentence §6.4 announcing Figure 2. | Give the three results once in a table. Divide §6.3 into conditions the logic can express, acts the implementation derives, and constructs still outside the logic. Put the reference to Figure 2 at the end of §6.3 and delete the separate heading. In the anonymous build use the project’s anonymous repository macro. Page 1 says “Anonymous Author(s)” while §6 names the GitHub account. |
| §7, p. 11. “and so do the refinement calculus”; several comparisons share the same long sentence. | Fix the agreement and keep the distinction that matters: “In design by contract, a subclass may weaken a precondition. Adding a condition to a contract act strengthens its precondition.” Cite the respective sources there. Cut the closing legal analogy unless a later argument uses it. |
| Figure 2 and Appendix A, pp. 12–15. The caption attributes proofs of all arrows down to GLP to [9]. Appendix A prints “Proof of Theorem 23” without the statement. | Cite the theorem and endpoints actually proved in the compiler paper. Its Theorem 7.1 reaches vGLP for compilable contracts under its fairness condition. Give the separate result for vGLP to GLP if the caption retains that claim. Restate Theorem 23 before its appendix proof, as guide §15 prescribes. Keep the graph and agent-set notation in the proofs that use it. |

### Proposed abstract

Grassroots contracts are agreements among people. A person can read a contract and decide whether to take an act that it permits. The Logic pragmas give the conditions, effects and guards of each act. Here, we present five operations for building a contract from other contracts and give their counterparts on volition-guarded implications. For a fixed vocabulary in which each fact has a unique reading, the implications determine the acts of the full text. We give conditions under which groups of persons can run a contract independently and can come to interact if they have had no direct or indirect interaction. In a run over their union, each group has a guard in its first interaction with the other. We implemented the operations and checked 106 contracts. The two ways of computing the implications agreed for all 106. We recovered the full text exactly for 66 contracts and the source exactly for 81.

The proposed abstract states the commutation result observed on the catalogue. Once Definition 20 includes the operation on acts of common origin and agrees with Definition 15 on introductory acts, the abstract can also state the general theorem.
