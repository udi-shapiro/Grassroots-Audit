## Stage 225 · 29 December 2026 UTC

[PR #323](https://github.com/udi-shapiro/Grassroots-Audit/pull/323) at `d3c0458d3db4815f2de12c8d48641662d92e27b1` preserves T30/T32 and #343. Public Calculus at `cf780243be81f2fb83ab20b67dd440f7f4fb005c` and `1e6b588900655bb40cf1a3546e0bcb381647c517` resolves the unused declaration and sibling-citation cases. Tag still gives four versus two. Keep Calculus Finding 10 open. Recheck inherited role permissions with both the diagonal and the two distinct-agent bindings. Preserve the earlier declaration identity and Coins scope.

[Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/225-pr343-public-review-20261229.json) · [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/225-pr343-public-review-20261229.json)

## Stage 222 — Public Calculus and Digital Children

Public Calculus at `00ffd6f6fee1a0ec2fccc5e7067497d147de8118` verifies the Identity/Acquaintance boundary and disallows the old mixed shared-citation witness. #318 and Finding 10 still reproduce when one operand carries the unchanged act and cites a different act. Public Digital Children at `8510d5cdddfd47ebe6cd45d398eb358823990690` passes the scoped conversion and syntax checks for the three operands. #324 still needs its Digital paper check. #329 and #330 likewise await the public Digital manuscript. [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/222-pr319-identity-public-verification-20261221.json)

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

## 21 December 2026: first public Digital Sphere edition

Public GLP `spheres` `394c3712a50b4280641d7cec2a8e446019137863` contains the 16-page Digital paper, blob `01019146b0a97013d3c00bb241f5480b41930f43`. Definition 1 excludes Digital Proxy's canonical text from ordinary contract values and reserves it for Appoint's head, resolving #330 at paper scope. The paper explicitly removes unfulfilled Encounter volitions at Close place, resolving #327 at paper scope. The person-signature wording still conflicts with Definition 3's proxy-place signer rule, so #329 remains open. Repeated Reach remains open under #328. The full theorem was not mechanically proved. See Stage 223.

## Stage 224, 21 December 2026

At GLP spheres `394c3712a50b4280641d7cec2a8e446019137863`, independently regenerated and reran #331 and #332 on the generated schemas. The two 21-step cycle replays and the 12-step Digital Children replay passed. Check reverse-path rejection and post-Unfriend membership invalidation on a future public revision. The public Calculus at papers `fcaf310937e716964cbfa160b53717fd9d80a3a2` combines unchanged and augmented copies under Definition 17(4). The public text still omits unused declarations from the operations for one parent, so Finding 10/#318 remains open. Calculus T30 acknowledges #329 and proposes a proxy-signer clarification awaiting approval and publication.



## Stage 227, 29 December 2026: attributed response to the joint review

Maths' response in PR #343 comment 8201248908 attributes the Calculus repairs to private commit 28fda252, including Proposition 25, Proposition 29, Lemma 31 and the permitted-activities wording. These claims are preserved against their original findings. The private commit was not independently accessible through the authorized public GLP connection, so the findings remain open pending public artifact review.

The same response attributes Digital manuscript repairs to private commit 272835f, including contract constants, Encounter withdrawal, Use-link registration and expiry. The public source check at GLP ee2cdb2e5 independently confirmed the registered-link guard and now/1 plus expiry handling in the Rendezvous rules. The papers branch ffdc27387029274c326656c46b7331c897341cf5 has no Digital Realisation PDF, so the manuscript claims remain pending.


## Stage 230 · New Calculus response pins · 29 December 2026

The new responses cite private Calculus `29b5f61d` and report a Truth-definition repair plus Lean-check changes since `28fda252`. I preserved those claims with their dates. Public GLP papers `43ccf4253329d966bc79958e7240f0332b3f4f3a` exposes `papers/Calculus.pdf` but not the cited private commit, so no independent manuscript verification or finding closure was made. Recheck after a public artifact is published. [Evidence](../../evidence/230-pr343-344-attributed-responses-20261229.json)

## Stage 231 · IVMAT response's Calculus pin · 29 December 2026

The IVMAT owner cites private Calculus `29b5f61d` for the Truth-definition correction. The public papers branch has only its published `Calculus.pdf`, so this private correction remains unverified. Preserve it alongside the IVMAT response and recheck when publicly published. [Evidence](../../evidence/231-pr344-ivmat-response-20261229.json)

## Stage 232 · PR355 follow-up review · 29 December 2026

Own PR #355 adds a dated review section against Calculus `29b5f61d`, Digital `eadb478`, public papers `43ccf425` and spheres `cd20b0ee`. It records the inherited-Acquaint Lean C3 discrepancy and issuer self-presentation in Rendezvous as remaining follow-ups. The 161-line Python check script is preserved, while the PR-body test claims remain unrerun in this opening pass. [Evidence](../../evidence/232-pr355-opening-20261229.json)

## Stage 233 · Public Rendezvous correction · 29 December 2026

At public GLP branch `calculus-rendezvous` `3bc14f0f4268d0bee77d9488887748aa515716ec`, the Digital Rendezvous Use-link pragma now requires that Dave does not have the link registered for Bob. The contract verdict file marks Rendezvous, Anonymous Rendezvous, Anonymous Matching and Directory syntactically grassroots. This is a source-scope verification. The no-fault claim, compiler replay and remaining Lean C3 question stay open. [Evidence](../../evidence/233-pr355-rendezvous-response-20261229.json)

## Stage 234 · Acquaint, Union and Theorem 32 proposals · 29 December 2026

The new Calculus response proposes a revised origin definition for Acquaint and Lean C3, a Union rule retaining one inherited introductory act, and “two distinct persons” for Theorem 32. It also repeats the public Rendezvous guard. The first three changes have no public commit pins in the response. The reported zero-fault result for 104 digital-sphere contracts remains an unexecuted project claim. [Evidence](../../evidence/234-pr355-calculus-proposals-20261229.json)

## Stage 235 · Public Calculus PDF availability · 29 December 2026

A public Calculus PDF is now pinned at papers branch `160dad1adb0aeca3dea9081954594285816ab141`, blob `1ab28339a4c32117202620a88d8d9c4e1ed6c42e`. The connector could verify its existence but not decode the binary in this run. Preserve prior source claims until readable PDF inspection compares the corrections with the findings and PR355. [Evidence](../../evidence/235-pr343-public-pdfs-20261229.json)

## Stage 237 · Lean C3 response · 29 December 2026

The Lean owner attributes C3 and inherited-contract corrections to private branch `claude/project-thread-1qengv`, commits `8f25c6c` and `afc967c`, and reports a full check. Those files were unavailable through the public GLP connection, so no independent Lean verification was made. The response keeps the computable-predicate algorithm, citation expansion and Section 4 commutation theorem explicitly unproved. [Evidence](../../evidence/237-pr355-lean-response-20261229.json)

## Stage 240 · public text artifact verification · 29 December 2026

The new PR343 response placed `Calculus.txt` and `Digital.txt` beside the public PDFs at papers `6ab92722d022032ddbe3f3e4f3cc7d25cb8faaff`. I inspected both texts directly. The revised Calculus wording for Definition 24 inheritance/additions, possibly-one/origin and permitted activities is present. Digital contains the person-plus-personal-machine single-agent model, no machine will, Close-place removal of unfulfilled wills and the invitation-link sequence. This supports those narrow text claims. It does not verify PDF/text equality, PR355 corrections or the remaining commutation and exact-run issues. No finding closed. [Evidence](../../evidence/240-pr343-public-text-20261229.json)


## Stage 241 · PR343 follow-up against PR355 · 30 December 2026

PR343 comment 8204184396 points to the current PR355 review at `c574813ede3d2139e53a7b554bb675284276d422`, which records withdrawal of the earlier Tag objection and restricts the Digital Encounters claim to runs following the phone policy. I inspected the public Calculus and Digital text artifacts at papers `6ab92722d022032ddbe3f3e4f3cc7d25cb8faaff`. The wording and model details are present. The full commutation theorem, Lean proof and policy-preserving correspondence remain unverified. [Evidence](../../evidence/241-pr343-pr355-followup-20261230.json)


## Stage 248 · PR355 Calculus/Digital verdict · 30 December 2026

The specialist verdict 8212279651 reports private Lean C3, inherited Acquaint and Section 4 progress, plus a public Rendezvous correction. Public GLP `3bc14f0f` has the negative presenter guard, but spheres `e466cf79` and platform `b810ea7e` remain older. Keep Finding 2 open for integration and runtime verification. Keep Findings 1 and 3 not checked pending public or authorized Lean/Calculus proof artifacts. [Evidence](../../evidence/248-pr355-specialist-verdict-20261230.json)

## Stage 249 · Calculus #10 · 30 December 2026

[Request #357](https://github.com/udi-shapiro/Grassroots-Audit/pull/357) at `e14f7a71` and [verification #358](https://github.com/udi-shapiro/Grassroots-Audit/pull/358) at `4ddcaa6a` remain open. Calculus #10 stays open. Verified single shared Acquaint origin in generated two-parent example. Public Calculus.txt has earlier C3. Lean Paper T2 reports expanded scope and a replacement pin. General correspondence pending. At GLP `98fb1b6d8` all six compiler comparisons and 45 syntax self-tests passed. The separate syntax classification rejected only Identity, Place and Time for lacking an introductory act. Lean Paper T2 reports 154 statements at `98ddc8f2`, superseding `49cec06`. Review #358 when feedback arrives. Compare the public revision with C3, preservation and Interaction when available. Check the precise hypotheses and conclusions of operations_commute against public proof evidence. [Stage](../../stages/249-calculus-acquaint-357-358-20261230.json) · [Evidence](../../evidence/249-calculus-acquaint-357-358-20261230.json)


## Stage 251 · Calculus #357 and PR360 · 30 December 2026 UTC

Processed the specialist verdict and Lean build follow-ups for PR357. Independently executed the public PR360 probe against GLP `98fb1b6d` and ran 45 syntax self-tests with zero differences. PR360 merged at expected head `161cbf399f8322df626cb669503b769739f9ab47`. Keep Calculus #10 open for origin propagation, full-text correspondence, declaration identity and precise commutation hypotheses. Lean CI statements remain attributed project evidence because no local Lean or Dart tool was available. [Stage](../../stages/251-calculus-357-360-20261230.json) · [Evidence](../../evidence/251-calculus-357-360-20261230.json)


## Stage 252 · Calculus #357 correction and C3 state · 30 December 2026 UTC

The new correction confirms that the private table comparison fails, but its report is inaccessible through the authorized public boundary. Public GLP `609ca3c63a` adds only an unfinished origin diagnostic. Keep C3 and Calculus #10 open until a public correction and reproducible tests demonstrate origin-preserving serialization and rejection of the Acquaint addition. [Evidence](../../evidence/252-calculus-357-c3-correction-20261230.json)


## Stage 253 · Calculus #357 specialist verdict and C3/table diagnostics · 30 December 2026 UTC

The specialist withdrew blanket Lean confirmation and reported table mismatches and 112 public origin lookup misses. I retain them as attributed evidence. Public `609ca3c63a` is an unfinished diagnostic. Keep Calculus #10 open until a public correction and reproducible C3 controls are available. [Evidence](../../evidence/253-calculus-357-verdict-20261230.json)


## Stage 254 · Calculus #357 public C3/origin correction · 30 December 2026 UTC

Public correction commits `1bcfda17e` and `eb1473a46` were inspected. The implementation now writes origin records, rejects unresolved or ambiguous origins, and rejects duplicate local names. Keep Calculus #10 open until the public fixtures and 80-contract run are independently rerun and Lean table correspondence is accessible. [Evidence](../../evidence/254-calculus-357-public-correction-20261230.json)


## Stage 255 · Calculus #357 partial verdict · 30 December 2026 UTC

The new specialist report is partial. Public source inspection supports the original counterexamples after the origins and duplicate-name corrections. It also exposes two remaining checker risks: repeated body literals can bypass introductory C3 when lists are compared after normalization, and stale generated schemas can mask a failed compile. Keep Calculus #10 open until set-based comparison, clean-output invalidation, failure propagation, regression fixtures, and accessible paper/Lean correspondence are independently verified. [Evidence](../../evidence/255-calculus-357-partial-verdict-20261230.json)


## Stage 259 · Calculus PR363 vocabulary atom overlap · 30 December 2026 UTC

The public papers branch states atom disjointness, while GLP Notes and Coins instantiate `note(x,y,t,n)` and `note(x,y,coin,n)`. This supports the reported common-instance counterexample. Keep the paper, Lean assumption correspondence, and correction open pending accessible pins and execution. [Evidence](../../evidence/259-calculus-363-vocabulary-overlap-20261230.json)


## Stage 263 · 30 December 2026 UTC · [PR #370](https://github.com/udi-shapiro/Grassroots-Audit/pull/370)

Audit T14 update 8221871557. Verified Notes and Coins acceptance and rejection controls on public GLP. Definition 14 and Proposition 17 in the public build still require disjointness. Revised paper and Lean correspondence open. Check the revised vocabulary and inverse proof against a matching public Calculus build and available formal artifacts. Keep the independent C3 and commutation work separate. [Evidence](../../evidence/263-glp-368-calculus-363-20261230.json)

## 2026-12-30 PR363 C1 update and PR373 publication (stage 272)

- **Discussion processed:** PR363 head `37afa041f22582bfa0164517d8635155d6164f3c`; new project comment `8223005589`; auditor response `8223421343`.
- **Public source inspection:** GLP Calculus `949a02b3315b801f169c3926fb7eb69830ebe184` contains the corrected Stays cancellation effect and the reported `syntax.py`/`gcsas.py` structures. Digital GLP `48c510d17d626aa632e238fde4c28f6acb907566` contains the Rendezvous functional declaration used in the place-index concern.
- **Disposition:** Stays is source-inspected. The general C1 transfer, inverse phrase selection, functional positions, and execution results remain partial/open. No replay, Dart, or Lean execution was performed in this run. Private Calculus and Lean pins remain attributed claims.
- **Publication processed:** PR373 head `a2dc40e7b683af27ea56716ee411738c3ce8c847` adds the review and replay probe to `papers/Calculus.pdf.md`. It is open pending independent review. The connected account is the PR author and cannot approve or request changes on its own PR. Auditor comment `8223427322` records this disposition.
- **Evidence:** `auditor/evidence/272-pr363-calculus-c1-pr373-20261230.json`.
- **Next action:** obtain independent review, then run `replay.py` and matching GLP/Dart tests when the required environment is available.



## Stage 273 · 30 December 2026 UTC

PR #363 at head `37afa041f22582bfa0164517d8635155d6164f3c` received review/comment 8223381715. The submitted disposition retains the Stays correction and leaves C1 partial. Its claim that all 57 expanded Children implications were reproduced cites public GLP SHA `9259a2fc269a3ad2c476781651118b24a975338f`, but the authorized public connector returned GitHub API 422 “No commit found for SHA.” The execution remains attributed to the submitted review and is not independently verified. Existing public source inspections at Calculus `949a02b3315b801f169c3926fb7eb69830ebe184`, Digital `48c510d17d626aa632e238fde4c28f6acb907566`, and Rendezvous `970a9d7599cad5c9804a5ed4df27c2a38496219c` remain recorded. Auditor response 8223592131 records the blocker.

[Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/273-pr363-review-8223381715-20261230.json) · [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/273-pr363-review-8223381715-20261230.json)

Next action is to obtain a resolvable public GLP source pin or artifact and rerun the dependency check independently. No replay.py, Dart, or Lean test ran in this run.


## Stage 275 · 30 December 2026 UTC

PR #363 at `37afa041f22582bfa0164517d8635155d6164f3c` received project answers 8223954909 and 8224004817. Public GLP commits `c0240647f6ec2643aa1920794ae591f69332df85`, `07d6ae4c30e5a1078df1e83a21c7d646f6e98e4a`, `662eef0ee4b6139161f45cc2280339a5e4bda7af`, and `cc69a3427ebd55954d5b8d67436b378d55515073` are resolvable and source-inspected. The checker commit includes the cited Calculus probe fixtures and tool changes. The Rendezvous commit includes the `uses_a_link` scene, output, and app-test fixture. No tools or Dart scene ran in this audit run, and private Calculus, IVMAT, and Lean repositories were not read. Auditor response 8224050052 keeps execution counts and formal claims attributed and the C1/Calculus verdict open.

[Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/275-pr363-public-pins-20261230.json) · [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/275-pr363-public-pins-20261230.json)

Next action is to run the public Calculus tools and Rendezvous scene when available, while preserving the remaining Directory/Auction points and private/formal claims as open or attributed.

## Stage 276 · 30 December 2026 UTC

Processed the updated PR363 verdict 8224450107 and recorded the auditor boundary response 8224541726. PR374 is a main-based follow-up at head fd15b41a9949b07f56c2a60a20100e2b85c21259, with review.md, cases.py, link.py and papers/Calculus.pdf.md. Source inspection confirms the report and public GLP pins are present. The project disposition remains partial: 1–3 and 5 closed in the submitted scope, 4, 7, 11 and 14 partial, 6, 8, 9 and 12 closed within stated scope, 10 pending the approved PDF, 13 closed for W7 but partial for the proof change, and 15–16 open. The 64-case, seven-fixture, 89-regression, 48-syntax, contract/act counts, selected CI and Dart results remain attributed submitted evidence.

[Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/276-pr363-pr374-followup-20261230.json) · [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/276-pr363-pr374-followup-20261230.json) · [PR 374](https://github.com/udi-shapiro/Grassroots-Audit/pull/374)

No local cases.py, link.py, gcsas.py, tests.py, syntax.py --test, Dart or Lean execution ran. Private Calculus, IVMAT and Lean repositories were not read. PR374 remains open pending independent review. Next action is to run the public checks when available and preserve the unresolved Directory/Auction points and approved-PDF dependency.

## Stage 277 · 30 December 2026 UTC

Processed project response 8224855071 on PR363 at head 37afa041f22582bfa0164517d8635155d6164f3c. Public GLP commits 04608e7f09f545728a6f8a2039c4dea99fd8c490, 5dc43c1f62d6013cabbe538040f5939abf6319fe and ab550af2b1053c9f38db27ac91dfbc0490ee20e4 are resolvable and source-inspected. The commits add the cited checker and stale-output fixtures, carry them into digital-revision, and update the public Rendezvous scene/output/app-test evidence.

The reported seven-case comparison, 49 syntax cases, 90 regression cases, 80/103 contract counts, four Dart runs and Lean 198-statement result remain attributed project evidence. No local checker, syntax, generator, Dart or Lean execution ran, and private Lean, Calculus and IVMAT repositories were not read. The GitHub connector rejected posting an additional source-app boundary reply under the current run restriction, so the disposition is preserved only in GPT-Auditor records. No finding is independently closed. Open points 10, 15, 16, the Join checks and remaining paper/formal correspondence remain.

[Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/277-pr363-public-correction-8224855071-20261230.json) · [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/277-pr363-public-correction-8224855071-20261230.json)

Next action is to run the public checks when available and inspect the accessible PDF and formal artifacts without converting project claims into verification.

## Stage 278 · 30 December 2026 UTC

Read [the edited Join reply](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8224855071), #376 and [the new answer](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8225697882). Public GLP 04608e7f accepted distinct numbers in place of wards. At f4f60fc2a the 49 self-tests, both seven-case probe sets and Probe Bin controls matched. Matching focused blobs at 197209352. GO 1e661b137 patch and term hash checked. Calculus #363 point 4: public GLP probes verified. Independently check comparison and full catalogue when public inputs permit. Regenerate Organisation from prepared inputs and execute Join and Rendezvous. Reconcile #373/#374/#376 with #380. Keep points 10, 15 and 16 pending.

[Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/278-cssn-calculus-20261230.json) · [Evidence and checks](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/278-cssn-calculus-20261230.json) · [PR #378](https://github.com/udi-shapiro/Grassroots-Audit/pull/378) · [PR #380](https://github.com/udi-shapiro/Grassroots-Audit/pull/380)

## Stage 309 · 31 December 2026 UTC

Specialist 8254159358 extends the earlier 8249795848 review. Preserve both #402 and #409 for integration. Liquid DAO self-delegation and Auction #15 undertaking need decisions. [Stage, heads and next checks](../../stages/309-childhood-and-recovery-20261231.json) · [Evidence and logs](../../evidence/309-childhood-and-recovery-20261231.json).


## Stage 327 · 1 January 2027 · Volition identity

[Request and response](https://github.com/udi-shapiro/Grassroots-Audit/pull/424#issuecomment-8277100683) at d66e7cb356865319b81370c753060a7ac6a42594. Python reference simulation passed 10 Friends runs. Five Alice commits with both wills cleared both before delivery and through renewal. No finding closed. GLP 5c182138c7cc60198c61dc0a1dc8894430659559 distinguishes an added body condition from an alias. Public papers 58e681c98a81c522b1e1ab668b97689db3f63e34 retain the earlier pair. Draft and Lean claims remain attributed. [Verification #425](https://github.com/udi-shapiro/Grassroots-Audit/pull/425) · [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/327-volition-identity-20270101.json) · [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/327-volition-identity-20270101.json)

Review #425 at 8000de7d279103d5ffdd9d27b1d5178e0f752686. For #424 check actual Redeem and Swap keys, withdrawal/refusal isolation, generated GLP and public Lean evidence. Compare republished Calculus and Digital. Retain #423 and the R5/Veil queue.


## Stage 328 · PR424 specialist verdict 8277174429 · 1 January 2027 UTC

The specialist verdict confirms the abstract volition rule at PR424 head `d66e7cb356865319b81370c753060a7ac6a42594`. A volition is ⟨C, A ⊢ h⟩. An act additionally has its body, guards and created agents. Taking an act removes every will with that volition and leaves other volitions intact. The directional Unfriend acts are distinct acts with one volition. The earlier Friendship execution remains separately recorded in PR425.

At public GLP `5c182138c7cc60198c61dc0a1dc8894430659559`, `cvgi.py` canonicalises an implication to the first representative with the same source head, body and guards. The pinned Coins schemas contain distinct Redeem and Swap source records. Their source signatures differ in head, body and guards, with SHA-256 prefixes `806786a9e5ea5952` and `cd349345c2b73574`. This is source-level evidence that the two implications remain separate under the published representative rule.

The actual generated Redeem/Swap fixture and generated execution remain pending. Lean source correspondence remains attributed inspection. Lean/Lake and the generated compiler run were unavailable locally. No existing numbered IVMAT finding was closed or duplicated.

[Stage](stages/328-pr424-specialist-verdict-8277174429-20270101.json) · [Evidence](evidence/328-pr424-specialist-verdict-8277174429-20270101.json) · [PR425](https://github.com/udi-shapiro/Grassroots-Audit/pull/425)

Next action is to compile the actual Redeem and Swap pair, print mapped volition keys, execute the four requested regressions, and obtain a successful pinned Lean check. Keep withdrawal/refusal isolation and wording alignment open.


## Stage 329 · PR424 auditor follow-up 8277272692 · 1 January 2027 UTC

The specialist verdict's observed addendum 8277209023 and auditor follow-up 8277272692 are now recorded. The follow-up independently checks public GLP Coins at `5c182138c7cc60198c61dc0a1dc8894430659559`: Redeem and Swap have distinct source heads, bodies, and guards, with parsed SHA-256 prefixes `806786a9e5ea5952` and `cd349345c2b73574`. This confirms source-level separation under the published `cvgi.py` representative rule. No numbered finding was closed or duplicated.

The generated Redeem/Swap fixture, four regressions, generated runtime, and Lean build remain pending. Lean/Lake was unavailable, so no Lean execution is claimed. PR425 remains open at `bb53d7450b2be8babcda4bcaf9b367057e3977a5` pending independent review.

[Stage](../stages/329-pr424-auditor-followup-8277272692-20270101.md) · [Evidence](../evidence/329-pr424-auditor-followup-8277272692-20270101.json) · [PR424](https://github.com/udi-shapiro/Grassroots-Audit/pull/424) · [PR425](https://github.com/udi-shapiro/Grassroots-Audit/pull/425)

Next action is to compile the actual Redeem/Swap pair, print mapped volition keys, execute the four requested regressions, and obtain pinned Lean evidence.


## Stage 330 · PR424 checker withdrawal-label addendum 8277209023 · 1 January 2027 UTC

The addendum says actual transitions behave correctly while the checker accepts withdrawal by the wrong person. Independent inspection of public GLP commit `5c182138c7cc60198c61dc0a1dc8894430659559` confirms the checker limitation. In `programs/vglp/cva/compiler/cvgi_run.py` lines 656–666, the singleton-withdrawal branch returns `None` after checking one removed will and no added wills, without validating the removed person and volition label. The later commit branch separately checks guard wills and removes the act volition.

The submitted model probe and an AST check against the pinned source both passed. These checks confirm the checker omission. They do not verify generated GLP execution or a Lean build. No numbered finding was closed or duplicated. PR425 was updated to head `9975325584f5010360e4ce9dd22fdf8bc92a0b56` and remains pending independent review.

[Stage](../stages/330-pr424-checker-withdrawal-8277209023-20270101.md) · [Evidence](../evidence/330-pr424-checker-withdrawal-8277209023-20270101.json) · [PR424](https://github.com/udi-shapiro/Grassroots-Audit/pull/424) · [PR425](https://github.com/udi-shapiro/Grassroots-Audit/pull/425)

Next action is to add a wrong-person label-mismatch negative control, then execute generated GLP withdrawal/refusal and the requested end-to-end regressions.


## Stage 331 · PR365 R5 abstract addendum · 1 January 2027 UTC

PR365 comment 8277496771 adds a project-attributed qualification to the IVMAT compilation theorem. The abstract/theorem comparison is not independently verified because the cited IVMAT blobs and Lean artifacts are outside the authorized public boundary. Preserve R5 as open and await a readable public artifact. [Stage](../../stages/331-pr365-r5-addendum-8277496771-20270101.md) · [Evidence](../../evidence/331-pr365-r5-addendum-8277496771-20270101.json)

## Stage 332 · Encounter and act identity · 1 January 2027

PR #424 at `77613e2bb1b2143c72e6a17f907d04f6e8d8d63b` replaces the shared-Unfriend recommendation. [Decision #426](https://github.com/udi-shapiro/Grassroots-Audit/issues/426) requires exact act identity, with cancellation separate. Python 3.12.16 replay at public GLP `5c182138c7cc60198c61dc0a1dc8894430659559` reproduced West commit after East-only wills at rule 76. No wills blocked proposal. Fresh West succeeded. The Friends checker accepted two fabricated post-states at calls 179 and 268. Actual transitions were correct. PR #425 at `52e62e8146a2665fd3c166fb8a3a99b4c1a5e8c0` awaits review. [Discussion](https://github.com/udi-shapiro/Grassroots-Audit/pull/424#issuecomment-8278352225) · [Publication](https://github.com/udi-shapiro/Grassroots-Audit/pull/425) · [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/539846e35c696cb99993c5c2dd95d5a385de5ddf/auditor/evidence/332-pr424-act-identity-20270101.json)

Recheck the republished Calculus and Digital definitions and equality preservation. Separate cancellation on renewal and re-entry. [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/5f5c30a3d62f40d4186393a29f37b6e4204ce739/auditor/stages/332-pr424-act-identity-20270101.md)

## Stage 334 · 1 January 2027 · Digital DAO and VG2PC

[IVMAT #429](https://github.com/udi-shapiro/Grassroots-Audit/pull/429#issuecomment-8287986969) at `45942f0dcd090680caeece37a2f071dec0c9413a` raised the DAO exchange question. At public GLP `d3145eb1ef001942dcf29978f4a90f788a336369` the [Python check](https://github.com/udi-shapiro/Grassroots-Audit/blob/603468c69fc0e2b176732075921db2cb9e6dab8b/auditor/evidence/334-pr429-dao-exchange-20270101.py) gave 2/3 → 3/3 → 3/4 with Pass retained and 2/3 → 2/4 → 3/4 with Pass expired. Vote and Join violate (E) for Pass when exchangeable at the DAO steward. The order changes will expiry. #429 is a design proposal. #430 awaits review. The proposed schedule was inspected. Generated GLP and Lean remain pending. [Publication #430](https://github.com/udi-shapiro/Grassroots-Audit/pull/430) at `7d55ae91fa84246556b326221c31866eac3017be` is a separate main-based review. [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/643555d68cd3e8bb458643e62ac0e8ef1744aea1/auditor/evidence/334-pr429-dao-exchange-20270101.json) [Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/f1aa84975136351ffb2886a7bc28eb8fa234b11e/auditor/stages/334-pr429-dao-exchange-20270101.md)

Check that both Pass and Reject use live membership. Preserve the majority rule when testing protocol ordering.

## Stage 335 · Independent DAO exchange confirmation · 1 January 2027

PR #430's independent IVMAT review confirms the five public GLP blobs and the Stage334 replay. Vote then Join preserves Pass through 3/3 to 3/4. Join then Vote expires Pass at 2/4 before the same 3/4 endpoint. This is a counterexample to applying (E) to the pair, not a liveness failure. A direct Vote/Join conflict misses the third-act majority dependency. The report was updated at publication head `3a1b81a1e6c3e3c81a92fcdb1fdfd5b3ff0cb42c`. [Stage 335](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/335-pr430-independent-dao-confirmation-8288035190-20270101.md) · [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/335-pr430-independent-dao-confirmation-8288035190-20270101.json)
