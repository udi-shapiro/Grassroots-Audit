# Review of the revised Calculus and Digital Grassroots Contracts

**20 December 2026 · Mathematics · [Calculus 9bb3635](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/main.tex) and [Digital ff28c6d](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex)**

**Keep the revised operational semantics.** The three earlier counterexamples to file 73 are resolved. I would keep the Grassroots theorem, the narrower Wards proposition, and the Digital realisation theorem for the translated family. Before circulating the papers I would fix the union argument in Calculus §4, qualify the claim about who can commit a ward, and finish the bridge from Digital §§4–5 to the formal rules.

This review supersedes [the morning report](https://github.com/udi-shapiro/Grassroots-Audit/blob/1f68525eba6de42a9d73bdcd2081a2dfe9cd8737/papers/.review-files/2026-12-20-contract-scope/Contract_scope_review_2026-12-20.md). I read the source at both heads and checked it against [Calculus decisions 289–292](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/docs/design-decisions.md#L821), [Digital decisions 29–30](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/docs/decisions.md#L153) and the replies on [PR #319](https://github.com/udi-shapiro/Grassroots-Audit/pull/319). The results concern the papers and make no claim about the implementation in GLP. The public Calculus text was also checked. The Digital conclusions are based on the source repository.

## What changed

| Earlier finding | Result on the revised source |
|---|---|
| [#315](https://github.com/udi-shapiro/Grassroots-Audit/issues/315#issuecomment-7885136417) One ticket, two credits | Resolved. Under [C1](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L31) one renamed implication must cover **all** externally declared head literals together. Neither Pay covers both credits. Book can still augment a single Pay. I would make “the same renaming for all those literals” explicit. |
| [#316](https://github.com/udi-shapiro/Grassroots-Audit/issues/316#issuecomment-7885136553) Sibling booking escapes the payment limit | Resolved by changing the specification. A subcontract leaves the parent’s acts available. A restriction by inheritance binds the inheritor’s own facts. An ordinary Coins payment cannot debit a Mutual Credit balance. This gives no limit across both balances. |
| [#317](https://github.com/udi-shapiro/Grassroots-Audit/issues/317) Unrelated guard in a ward form | Resolved for the reported example. There is no ward form. Replacing a person premise and a guard fails ordinary augmentation. Guardianship remains scoped. The proposed universally writable guardian fact was never adopted. |
| [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318) Proofs and projection | The objection about a missing ward-form case lapses. The direct-guardian premise, digital predicate map and appointment undertaking are fixed. The operations argument still needs work. |

## Calculus

### 1. Give union one meaning in both languages

The [full-text definition](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01a-english.tex#L113) merges acts of a common origin with all their additions. [Algebraic union](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01c-algebra.tex#L12) takes the implications of both operands. The [extra instruction in §4.2](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01c2-english-operations.tex#L12) addresses an act of a contract both operands **inherit from**. Two citations of a common **supercontract** need the same attention.

Let G have introductory Acquaint, independent acts setting two flags, and a nonintroductory Use. H and J are subcontracts of G. Each cites Use with one extra condition. Let U inherit H and J. Neither H nor J inherits G. All predicates below belong to G, and x guards every displayed act.

```text
G.Use    x:used ← x:person
H.Use    x:used ← x:person, x:left
J.Use    x:used ← x:person, x:right
```

The citations both have origin G.Use. Let x undertake G and U, and set only left. Each rule passes W1–W9 and the same G.Use witnesses C1. Under Full text the U act requires both flags. With the two implications retained as written, the left one is ready under U. The discrepancy concerns **which U act exists**. Direct G.Use remains available on both readings.

| left | right | Two implications in U | One merged implication in U |
|---|---|---|---|
| absent | absent | blocked | blocked |
| present | absent | ready | blocked |
| absent | present | ready | blocked |
| present | present | ready | ready |

This is a missing case in [The operations commute](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01c2-english-operations.tex#L22). If the algebra already intends the merge, specify it in the definition. My preference is to combine all copies of the same bound origin, including citations, after aligning the variables of the original act and giving unrelated added variables distinct names. Define what happens to differently bound copies. Recheck the result, including W7, C1 and the creation conditions. Then prove that the order of pairwise unions gives the same result wherever the unions are defined.

Three further edits would shorten the proof obligations.

- Give the construction a starting case for zero inherited operands. Friendship starts with Identity as a supercontract and its local declarations. There is no inherited contract to which the first Add can be applied.
- In the [closure proof](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01c-algebra.tex#L21), follow one C1 witness for the whole head. A separate witness per literal would pass the original two-credit example. A lift of local declarations leaves the external witness intact. At union, specify which references become local when an owner is absorbed and which remain external. Reject ambiguous collisions. The reply about renaming before union still refers to a removed operation.
- The [canonical writing](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b2-realising.tex#L23) already distinguishes local names from qualified references. Carry the distinction into both maps. A phrase borrowed from a supercontract refers to the original predicate. An inherited declaration gets a new owner. Keep the common source as separate information for the merge.

### 2. A ward’s further undertaking

[§3.1](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L69) describes a guardian guarding Undertake of Ward. That is a contract rule. [C4](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L34) and [R4](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L92) do not require it of every contract. The difference survives deletion of the ward form.

Take G with Acquaint, Create and guardian-approved Undertake. Let H be a subcontract of G. Alice creates Wendy under G and is her sole guardian. Alice and Zach undertake G and H, become acquainted under G, and Alice has Wendy undertake H. Let H contain this additional act, where t is of type contract.

```text
w:undertake(t) ← ¬w:person, z:person, a:person,
                 w:has_guardian(a), z:knows(a)
                 guarded by z
```

Let t name a fresh root contract K. W7 gives Zach w and t from the head and a from his own knowledge of Alice. W9 connects Zach to Alice and Alice to Wendy. C4 permits the undertaking because Wendy is unguarded and the act has a guard. Everyone has undertaken H. Wendy is a nonperson already party to H and K has no supercontracts. All four readiness tests pass. Only Zach needs to will this act.

**The earlier undertaking of H can legitimately delegate this power.** The paper should say whether it does. If yes, a sufficient edit is “Under Ward, its guardian can have the ward undertake a further contract by Undertake. Other contracts the ward has undertaken may specify further ways of doing so.” If guardian approval is meant to be universal, require a source of authority for every explicit further undertaking. Restoring a global guardian predicate would not by itself supply that requirement.

### 3. What counts as an act of the supercontract?

[Acts](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L80) are ground instances paired with their contracts. [Activity](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01d-grassroots.tex#L5) already distinguishes projection from participation. Keep those definitions. I suggest replacing the stronger wording in [the box](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/main.tex#L166) and [§3.2](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L107) with the following.

> An act of a subcontract that changes facts declared by its supercontracts augments one implication of a supercontract. The act belongs to the subcontract. It appears in the projection on each contract whose predicates it changes.

The participants are those of the entire act. This does not turn every extra participant into a participant of a separate parent act. Nor does C1 imply that the corresponding parent act is independently ready.

For example, let G’s guardian-approved act add `w:record(t)` and `w:undertake(t)`. Let H augment it by `w:undertake(s)`. Take t to be a subcontract T of K and s to be K, neither already undertaken by Wendy. The original act fails R4. The H act passes because it supplies K simultaneously. This is consistent with the revised rules. It explains why checking independent parent readiness would change their meaning.

**Consequence for an organisation and its organ.** A subcontract of both can consult both sets of facts. It cannot in general consume an approval owned by one and update a record owned by the other in the same act. C1 would need one implication covering both writes. If a decision is to be used once, specify who owns the record of use and ensure every authorised route checks it. A private record in just one of two sibling contracts leaves the other route open.

### 4. Proofs to keep

- [Runs and activities](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/appendix-grassroots-proofs.tex#L17). The induction sees all predicate writes, creations and undertakings required by the four readiness tests. The remaining equal-volition condition for guardless acts is used in the suffix argument. Flag it in the introductory description of runs. The former extra condition on strict augmentation is unnecessary.
- [Grassroots](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/appendix-grassroots-proofs.tex#L68). I found no new gap. Readiness still depends on the participants. W8 and W9 support Records and A guard on each side. The introductory act can be taken after the required undertakings. No rule now suppresses it because of a stricter act elsewhere.
- [Wards](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01d-grassroots.tex#L74). The new hypothesis supplies precisely the direct person guardian needed for Ward acquaint and Wards acquaint. I would keep this result as stated. The [approved acyclicity clause](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/docs/approved-2026-12-20-wards.md#L19) does not prove the recursive version. A finite chain can end at a guardianless ward. Even one ending in people may require a decision. State where a cycle check ranges if authority can pass between contracts. The decision record correctly leaves the unbounded reachability test outside the current logic.
- [W7](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01b-contract-object.tex#L24). The inductive definition excludes the old circular input in [#293](https://github.com/udi-shapiro/Grassroots-Audit/issues/293). A decidable relation with at most one output need not give a terminating procedure for finding the output or reporting its absence. Require that procedure if the implementation relies on it. The ground transition rule needs only the truth test.

The [abstract](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/main.tex#L93) should date the 106-contract result. [§6](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/9bb3635b58124b23cbbb9606ed1b0a84b4ad7b84/sections/01f-implementation.tex#L15) identifies the older language it checked. Those checks do not settle the present union question.

## Digital Grassroots Contracts

### 5. Projection and Digital realisation

**I would keep both statements for the translated family in §3.** The [map μ](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L169) uses the declaring contract. Acquaint under Digital Ward and under Digital Identity writes distinct facts on both sides. [The domain of acts](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L172) excludes ordinary heads naming a proxy outside P and admits only the designated Appoint. This repairs the Will counterexamples in [#292](https://github.com/udi-shapiro/Grassroots-Audit/pull/292) and [#296](https://github.com/udi-shapiro/Grassroots-Audit/issues/296).

The creation convention supplies the proxy’s Digital Identity undertaking in Appoint. In the reading the proxy atoms disappear and the undertaking becomes the person’s. [Projection](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L189) can therefore use D1 for first appointment and ordinary atom correspondence for R1–R4. For clarity distinguish the raw Appoint implication from its expanded head.

**Keep the extra premise of [Will](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L187).** Let W be another root contract with an introductory act and no guardless actions. Without that premise an unrepresented person can will W’s implied undertaking and stop. D1 blocks the only willed act. The digital run is correct, yet the projected final state enables that undertaking. This would refute preservation of correctness even when the projected Will itself is legal.

I would add the following explanation to the [suffix argument](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L208).

> A represented person remains represented, so the premise checked when Will was taken still suffices for an outstanding will. An unrepresented person has an empty reading. By R3 a person is not created, by R4 a person undertaking by the act must guard it, and C4 excludes such a head from an explicit implication. The remaining implied undertaking, if willed while unrepresented, must correspond to Appoint.

For the inverse step, use the unique digital **volition** throughout the suffix. The particular witnessing act may change. If there are no person participants, D1 is vacuous. The theorem asserts forward projection and preservation of correctness. It does not cover the extra digital contracts in §§4–5.

### 6. Digital Children and the rest of PR #292

**Have all the findings of [PR #292](https://github.com/udi-shapiro/Grassroots-Audit/pull/292) been resolved? No.** Its three high-priority examples are addressed at the level of the paper’s intended rules. Several claims about what the later contracts enforce still need work.

| Point | Current assessment |
|---|---|
| [Create](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L247) | Fixed. The new proxy gets Digital Children by creation and Digital Identity explicitly. With an already represented parent who has undertaken Digital Children, the additional Will rule permits both consents. Alice has both undertakings in the reading. D1 excludes a second appointment. |
| [Control](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L250) | The parent can will the enlarged volition. R2 is checked on the original act, so the approving parent need not join the contract. Say “each outside act the minor guards” in the box as well. Qualify minor, parent and child by Digital Children. State whether a friendship acquired there is meant to work elsewhere after Of age. S3 supplies no automatic transfer. |
| [End parent, Resign and Children join](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L229) | The resigned creator fails the current-parent test in [#306](https://github.com/udi-shapiro/Grassroots-Audit/issues/306). In [#307](https://github.com/udi-shapiro/Grassroots-Audit/issues/307), Dave now gets Carol from his own knowledge in Resign. Carol gets Dave from hers in the two-parent Join and the other names from the head. Both W7 examples are repaired. |
| [Child unfriend](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L241) | Both directions of membership and listing are removed as intended. The variable number of deletions remains an implementation extension, as Calculus §6 explains. |
| [Signatures and attestation](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L114) | The transaction identifies who acted. Legal parenthood needs independent evidence. The nested modality on Create makes that distinction. The former Notes example is outside this version of the paper. |
| [AI Agents](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L267) and [Directory](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L336) | AI signing now cites Ward sign. The examples still use removed Renaming or role syntax. Show where every transaction binds the developer and principal. List me still names Dora, a ward, as consenting. A literal guard cannot Will. Encode the allowed judgement and verification as conditions or identify a person who guards. |
| [Encounter](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L280) | Open place and Encounter have different heads. Opening consumes its own Will. State how a standing permission produces the two later wills. Also explain how changing proximity is observed when a computable atom is a function of its agent and ground arguments. |
| [Use link](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L324) and [Lookup](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L346) | W2 is repaired by the registration premise. Lookup still records the parties, email and name without a particular link. Carry the registered link through to Use link and say how expiry is established. |
| [Anonymous Matching](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L384) | The ordered key pair and server now occur in the address records and the selected server is checked. That repairs the old stale-address and [wrong-server](https://github.com/udi-shapiro/Grassroots-Audit/issues/312) examples. State the freshness assumption on one-time keys. |

In the introduction, use “realises” for the relation to an abstract contract and reserve “inherits from” for the algebraic operation. Treat Appoint as the special replacement made after translating the family. This reconciles the [first lines](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/ff28c6dd13d136b73f66c3d197ffd43bb814ef41/main.tex#L128) with §3’s exclusion of inherited Appoint.

## Checks and limits

I compiled both papers with pdfLaTeX. Both builds finished without undefined references. The Calculus build substituted a CJK bold font. I verified the [public Calculus PDF](https://github.com/EShapiro2/GLP/blob/aca56e151ab71e0a89100e3bd9ced2be1aa6f55e/papers/Calculus.pdf) against Git blob `6a91de892b4423635eb4d39d281f76995aa0910a`. Text extracted with PyMuPDF matched all 26 local pages after normalising Unicode, whitespace, case and DOI prefixes. Page 8 has the one-implication rule without a ward form. Pages 18–19 have the direct-person premise and proof. I verified Digital at the source commit above, independently of public PDF availability.

Run [scope_checks.py](scope_checks.py) with Python 3. The companion checks selected examples above and independently explores a finite §3 model with two people, two designated proxies, two separately owned acquaintance relations, a guardless receipt, Will, Unwill and Act. It visits **15,620 reachable states and 13,508 Act transitions**. The enabled volitions coincide at each state and every Act commutes with projection. Removing the extra Will premise produces the predicted final-state discrepancy. The model uses distinct volitions for its different act labels. The general case of coincident volitions is addressed by the paper’s argument.

The checks are small mathematical models. They do not parse the papers, certify the proofs or test the published GLP implementation. [Earlier examples and replies](https://github.com/udi-shapiro/Grassroots-Audit/pull/319) remain available in the review history.
