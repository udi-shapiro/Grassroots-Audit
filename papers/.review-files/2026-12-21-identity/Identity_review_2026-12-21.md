# Identity, Acquaintance and Digital Proxy

**Maths review · 21 December 2026**  
[Calculus ac216aa](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/main.tex) · [Digital 12793d7](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex) · [GLP spheres 8510d5cdd](https://github.com/EShapiro2/GLP/tree/8510d5cdddfd47ebe6cd45d398eb358823990690/calculus) · [Marked revision 80](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/docs/marked-changes-80-2026-12-20.md) · [Previous report](https://github.com/udi-shapiro/Grassroots-Audit/blob/1fd4c28efe4d48d48d3b08ebf07c20bb9c5270c7/papers/.review-files/2026-12-20-contract-scope/Contract_scope_review_2026-12-20.md)

**Keep the split.** Identity establishes who the party is and what the party undertakes. Acquaintance supplies a way for previously separate people to interact. Digital Proxy supplies representation. These are three different functions. The first need not contain the second, and the third need not be a ward.

I would approve the architecture. Before approving the proofs I would correct decisions **7 and 12** of the marked revision. There is also a remaining problem with the clock in Rendezvous. None of these repairs requires recombining the contracts.

## 1. Calculus

**Decisions 1–6 and 9.** The new [definition](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01b-contract-object.tex#L28-L43) draws the right distinction. Identity is well-formed. Its implied undertaking alone does not let two strangers meet. Acquaintance has the introductory act. Friendship, as its subcontract, can use that act. “Names Acquaintance” in the summary should mean that the contract is well-formed and either has the act by inheritance or has access to it through a supercontract. A mention in a clause alone establishes neither.

The [example run](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01b-contract-object.tex#L153-L171) undertakes the contracts in the right order. I would keep the [Grassroots theorem and corollary](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01d-grassroots.tex#L37-L49). The crucial step in [item 2](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/appendix-grassroots-proofs.tex#L64-L70) is now explicit. Choose a contract with an introduction, undertake the required contracts in order, then take the introduction. C2 alone could not have supplied it. Items 1 and 3 do not use that extra hypothesis. State them for every well-formed family, and put the hypothesis on G at item 2 only.

The [preservation proof](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01c-algebra.tex#L17-L22) is persuasive. The introduction stays in a retained supercontract or arrives in the result when that supercontract is absorbed. Lifting preserves the two guards and the cross-references. Removing the introduction requirement from C2 also repairs the earlier objection to starting a root from declarations alone. For a subcontract with no inherited operands, include its supercontract list in that starting object.

### Decision 7 still leaves a counterexample to “The operations commute”

The new [restriction](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01b2-realising.tex#L10) excludes the exact earlier example in which two routes both cited Use. The problem is that **a route can carry Use without citing it**.

Take a root G with introductory Acquaint, a flag setter and two ordinary acts Use and Other. Use adds x:used given x:person, guarded by x. Let H be a subcontract of G and J inherit G. Let U inherit H and J.

| Operand | What it cites | Version of Use reaching U |
|---|---|---|
| H | Use, only if x:left | Requires left |
| J | Other, with an added condition | Unchanged Use |

The cited acts differ, as required. [Full text](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01a-english.tex#L112-L119) combines the additions of the two copies of G.Use. [Section 4.2, item 4](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01c2-english-operations.tex#L7-L14) combines when two operands inherit G. Here just J does. [Raw union](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01c-algebra.tex#L12-L14) keeps the unmodified implication as well. G is absorbed through J, so these are facts of U.

Let x undertake U and will Use with left and used both absent. The unchanged implication is ready. Full text blocks Use. The two paths disagree on an observable act.

**Proposed replacement for the special case in §4.2**

> After determining the owners of the predicates, combine all copies of one act of one origin with the same binding, including copies received without citation. Identify the variables of the original act, rename independent added variables apart and take the union of the additions. Check the combined implication for well-formedness.

This makes the operation match Full text. The alternative restriction would have to compare citations with the acts **present** in the other operand. That would prohibit more compositions. See [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318#issuecomment-7902693335).

### Decision 8 and the catalogue

I would add one sentence to [§6.2](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01f-implementation.tex#L11-L19). Using [the authors’ recorded results](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/docs/design-decisions.md#L849), I suggest the following.

> All 72 abstract contracts passed the three checks on conversion between text and implications. In the separate syntax check, 53 were classified as syntactically grassroots, Identity was well-formed without an introductory implication, and 18 had a reported failure of an implication condition.

The distinction is especially useful now that Identity is an intentional example. [The tool](https://github.com/EShapiro2/GLP/blob/8510d5cdddfd47ebe6cd45d398eb358823990690/calculus/tools/syntax.py#L34-L45) makes allowances for the implemented language, so report these as tool classifications. The 72 passing conversion examples do not establish the universal commutation claim.

## 2. Digital

**Decisions 10–11.** Keep [Adopt, Appoint and Digital Acquaintance](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L144-L170) separate. Adopt is a public declaration before a run. Appoint creates a new representation and is signed personally. Acquaintance is the first interpersonal contract in this chain. I would write “each represented person has a proxy” in the introductory boxes. The [initial state](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L201) has no representations. Include proxies among the participating digital agents in the second box, distinguishing them from the abstract persons and wards represented by the model.

On Ohad’s question after Appoint, keep a fixed map h here. Moving the same logical proxy between devices while preserving its key and state can be left below the model. Changing the logical proxy or its key during a run would need continuity of state, pending wills and authority, and a rule preventing two successors from acting. The present proof uses persistent representation. A second clean Appoint would discard the history the proof relies on.

### Decision 12 needs a restriction on contract arguments

The [reading of Appoint](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L184-L197) is a good idea. Store both undertakings at the proxy, erase the Digital Proxy undertaking from the reading, and project the Digital Identity undertaking to Identity. This handles the extra representation fact. But the new contract also enlarges the type of **contract arguments**.

[Calculus S1](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01b-contract-object.tex#L37-L43) gives every contract in the family a value of type contract. The [digital family](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L176-L184) contains Digital Proxy in addition to all Digital G. The map μ on contract terms only covers the latter. A prohibition on proxy agents in an ordinary head does not prohibit the text of Digital Proxy.

**A run prefix using an existing clause** ([#330](https://github.com/udi-shapiro/Grassroots-Audit/issues/330))

1. Use Identity, Acquaintance and Ward, a person Alice and a nonperson Wendy. Alice wills and takes Appoint.
2. Instantiate [Digital Ward:3](https://github.com/EShapiro2/GLP/blob/8510d5cdddfd47ebe6cd45d398eb358823990690/calculus/digital/Digital-Ward/logic-pragmas.txt#L4-L12) with Con equal to the canonical text of Digital Proxy. The participants are Alice and Wendy. The head is Wendy’s undertaking of that contract. There is no proxy agent in the volition.
3. Alice is represented and may Will this volition. [Will](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L201) does not require readiness. There is no need to create Wendy first.
4. The projected Will has no defined contract argument. Erasing the record from the proxy’s state does nothing to a pending will. Giving Digital Proxy the same image as an ordinary contract also fails. Alice can will both instances consecutively, while the projected second Will would duplicate the first.

The issue concerns the first assertion of [Digital realisation](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L216-L222), before correctness or fairness is considered.

**Suggested insertion before the definition of digital acts**

> In each translated implication, the values of type contract are the canonical texts of Digital G for G in the abstract family, also within compound terms. Ordinary ground instances are the translations of the corresponding abstract ground instances. The text of Digital Proxy is reserved for the appointment rules.

Apply that convention to every substitution before forming volitions. Then μ is a bijection on ordinary contract arguments. Appoint remains the separate case. Under that restriction I would keep the projection argument, including the R4, C4 and persistence steps in the suffix proof.

### Decision 13 and the two uses of supercontracts

The [new first line](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L227-L233) keeps friendship local, and [Create](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L368-L371) now augments Appoint. Keep the declared supercontract graph for vocabulary, canonical text, C1 and citation. Separately define which undertakings the reading tests. [The sentence after Digital acts](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L199) currently removes Digital Proxy broadly. Read literally for syntax too, that loses the very parent whose act Create cites.

For a precise account, list the contribution of [Create](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L242-L245) to the new proxy. I would have it record Digital Children, Digital Identity and Digital Proxy. The reading hides Digital Proxy. Test Carol’s representation and prior Digital Children undertaking, allow Alice to will the appointing act, and show the two readable undertakings in Alice’s state. Specify separately that an ordinary ward is represented by itself and does not acquire a personal proxy when its state is created. D1 is a condition on people. The assertion that every other contract is a subcontract of Digital Proxy should be scoped to this catalogue. The theorem allows an arbitrary well-formed family containing Identity.

## 3. Decisions 14–15 and the earlier findings

| Question | Result at this revision |
|---|---|
| [#324](https://github.com/udi-shapiro/Grassroots-Audit/issues/324) · Digital Children | The three operands resolve the earlier C2 example. Retain the distinction between the static citation and the operational reading above. |
| [#325](https://github.com/udi-shapiro/Grassroots-Audit/issues/325) · [Supply](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L434-L451) | Fixed in both variants. Alice’s signed link gives Dave. Mail and Name occur in the head. Dave’s registration is required. The registration must be in the inherited copy under Directory unless a sharing rule is provided. |
| [#326](https://github.com/udi-shapiro/Grassroots-Audit/issues/326) · [Make guardian](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L389-L396) | Bob is a guard with the attestation record, which supplies Proof under W7. The wider claim that every AI act names its principal and developer still needs a uniform transaction field or an explicit derivation. |
| [#327](https://github.com/udi-shapiro/Grassroots-Audit/issues/327) · [Encounter](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L399-L410) | The new meeting facts give Encounter a distinct volition. Acquaint cannot consume it. Keep [withdrawal at Close](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L270) and say that the old requests are gone before any reopening. |
| [#328](https://github.com/udi-shapiro/Grassroots-Audit/issues/328#issuecomment-7902694612) · [Reach](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/12793d728e361ece0b6ae8eaaf74ffd40d779717/main.tex#L413-L431) | The new records work if T changes. With fixed truth, the declared functional now(x,T) admits at most one T per x. A second Reach with the same permission still cannot add a fresh record under R1. |
| [#329](https://github.com/udi-shapiro/Grassroots-Audit/issues/329) · Signatures | The assertion that the person signs every act has gone. The personal appointment signature and the ordinary proxy transaction signature now fit together. |

**A simple repair for Reach.** Use a fresh request identifier chosen by the guard in all three new records. R1 checks novelty without a clock. For actual time, expiry and proximity, define the observation available at a state and how it changes, or classify live observation as an implementation extension. Merely saying “evaluate when taken” leaves enabledness and fairness undefined between acts. [Truth](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/01b-contract-object.tex#L81) and the [projection proof](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/sections/appendix-grassroots-proofs.tex#L23) explain the dependency.

**Have all findings of [PR #292](https://github.com/udi-shapiro/Grassroots-Audit/pull/292) been resolved?** No. The original counterexamples to appointment, controlled approval and the old Encounter wording have been addressed. The implementation boundary for changing observations and the scope of the AI evidence claim remain open. The new contract argument problem is separate.

## Checks and limits

I compared the marked file with the paper heads and read the [sphere decisions](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/ac216aab8ae9c72183bb5d88ecc399306fd5ea93/docs/decisions-2026-12-20-acquaintance.md), the relevant GLP clauses and pragmas, the syntax checker and the [Audit replies](https://github.com/udi-shapiro/Grassroots-Audit/issues/301#issuecomment-7902695505). Both papers built locally without unresolved references. The Calculus build substituted a CJK bold font and reported an 8.25 pt overfull line in Definition 15. The normal Digital build still prints the discussion with Ohad on page 3.

[identity_checks.py](https://github.com/udi-shapiro/Grassroots-Audit/blob/0ba0a940946e3b7cae5f82c59fe4690813bf5517/papers/.review-files/2026-12-21-identity/identity_checks.py) explores **58,116 reachable states and 41,604 enabled-volition steps** in a two-person model of the Identity, Acquaintance and Friendship chain with two designated proxies. The enabled sets agree and each step projects in that fragment. It includes both possible guards of Unfriend for the same volition. Separate checks reproduce the missing Ward argument, the union discrepancy and the fixed-clock case. These checks model the rules directly. They do not prove infinite-run properties. The catalogue counts above are from the project’s record. I did not rerun the entire GLP catalogue.
