# Independent review of Childhood PR 399

Date: 2026-12-31  
Auditor: OpenAI Codex, CSSN/Childhood  
Audit PR: [#399](https://github.com/udi-shapiro/Grassroots-Audit/pull/399)  
Audit head reviewed: `fcb0370195c255e2d14d5b7094c0e5523119b08b` (merge of PR #399)

## Scope and exact pins

I checked the current merged PR, its body and conversation (no comments, reviews or inline threads), and the resulting Audit head. The supplied source pins are:

* [Children `707ebce569b93cdab1366a683572f31c0a13dd1a`](https://github.com/EShapiro2/Children/tree/707ebce569b93cdab1366a683572f31c0a13dd1a), including `main.tex`, `sections/`, `contracts/`, revision notes and `docs/w7-2026-12-28/checks-w7.py).
* [Calculus `568615b4ad0d224be47e68ca2c63593b654215d9`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/568615b4ad0d224be47e68ca2c63593b654215d9), including contract-object definitions, grassroots conditions and theorem statements.
* [CSSN/SGLP `0aea50c4a271d81b22dd645a9d7b47f269309553`](https://github.com/EShapiro2/SGLP/tree/0aea50c4a271d81b22dd645a9d7b47f269309553), inherited by the request.
* [Lean-Grassroots `70dd980913cbef11711c8636b441d919744537e3`](https://github.com/EShapiro2/Lean-Grassroots/tree/70dd980913cbef11711c8636b441d919744537e3), especially `Grassroots/CSSN/Children.lean` and `scripts/compare/`.
* [GLP `28c4c18450c2760ab16dc9b42c836ba48c3b486e`](https://github.com/EShapiro2/GLP/tree/28c4c18450c2760ab16dc9b42c836ba48c3b486e), branch `digital-revision`, `calculus/abstract`.

The separate [publication PR #400](https://github.com/udi-shapiro/Grassroots-Audit/pull/400) records the project’s attributed answer. It is not an independent verification and does not replace this review.

## Verdict by requested point

| Point | Status | Independent result |
| --- | --- | --- |
| C1–C3, class disclosure/acquaintance | **Closed at paper level; formal/code gap open** | The revised Clause 2 and schemas add class-only `Class show member`, `Show teacher`, `Show pupil`, and `Class acquaint`. `Growing Up:2 Free acquaint` is restricted to non-class groups. The new C1–C3 tests are coherent positive/negative controls. I did not independently execute them. |
| C4, former teacher and prior class posts | **Not checked independently** | PR399 gives the project explanation that no new class post reaches the former teacher. A fresh reachability test at the cited source is still needed. |
| CSSN #230 (retirement/Mute) | **Not checked independently** | The response cites an earlier Children correction; this PR supplies no new trace proving all recipient/leader paths between retirement and cleanup. |
| G1 (guardian departure/votes) | **Not checked independently** | The response attributes a prior correction. Departure followed by return before a new vote remains an explicit edge case. |
| P1 (safe place) | **Not checked independently** | The cited correction does not by itself establish whether a declaration survives relocation, separation and reunion. |
| R1–R3 (reports/referrals) | **Not checked independently** | The revised Principle 8 is cited, but cross-school forwarding and closure-before-forwarding were not independently replayed here. |
| #347/#348 (browsing/guardian claims) | **Not checked independently** | Prior answers are preserved; no new independent browser trace was supplied in this PR. |
| Person status | **Not checked independently** | Logic-pragmas changes are cited, but the eligibility predicates were not rebuilt against all uses. |
| Lean claim | **Open** | The exact Lean tree formalises Children and Child Browsing only. It contains no paper-specific formalisation of Childhood or the new Clause-2 acts, and no statements for the other 22 claimed contracts. `lost.py` is a syntactic act/guard/effect comparator, not a semantic proof. The claimed `docs/checks/2026-12-30-70dd980.txt` artifact was not present at the exact tree. I could not independently run a Lean/Lake build in this environment. |
| GLP implementation | **Open** | At exact GLP `28c4c184...`, the tree contains the base Children contract and inherited spheres, but no `Childhood` contract/directory, generated Childhood program, compiler path or Childhood-specific test suite. Thus the claimed 24-contract/160-test result is project-attributed only; this exact GLP pin cannot establish implementation of the revised Childhood sphere. |

## Paper and contract assessment

The manuscript revision is internally consistent on the inspected change. The new class rule is a precise repair of the earlier disclosure problem: pupil-to-pupil acquaintance and class showing are guarded by current class membership, while teachers have separate showing cases. The added tests exercise both allowed and blocked orderings, including withdrawal and Drop. The contract text also retains useful qualifications: the principles motivate the design but are not proofs of wellbeing, consultation or implementation correctness.

The change is therefore acceptable as a paper-level revision, with two reservations that should remain explicit in the paper: (1) the class acts are policy-level rules until formalised, and (2) the implementation is outside the exact GLP tree requested here. A minor simplification is possible: consolidate repeated prose saying that the app was not compiled and that checks are not proofs into one scope/limitations paragraph; retain the specific unproved obligations and the concise C1–C3 rationale.

## Lean inspection

`Grassroots/CSSN/Children.lean` identifies the older Children source and proves the Children/Child-Browsing development. Nothing in the inspected Lean tree defines the new Childhood class acts or their quantifiers. The compare scripts are useful audit tooling, but absence of a lost syntactic condition cannot establish preservation of reachability, safety or liveness. The project’s reported “234 statements” result is not independently reproducible from an artifact at the path claimed in PR399.

**What Lean proves:** the existing Children and Child Browsing formalisation at its own source scope.  
**What Lean does not prove here:** the revised Childhood contract, C1–C4, G1, P1, R1–R3, #347/#348, person-status changes, or the 22 other contracts.

## GLP inspection

The exact GLP tree was inspected rather than inferred from the project report. It has `programs/cssn/Children.txt`, `Children.glp`, and inherited cascade material; it does not have a Childhood contract or the four new class acts. Consequently there is no exact-pinned compiler/generated-program/test evidence for the revised Childhood sphere. The claimed 24-contract ownership check and 160 passing tests may be useful reported evidence, but they are not independent verification and cannot close this finding.

**What GLP implements at this pin:** the inherited/base Children material visible in the tree.  
**What remains unverified:** Childhood generation, runtime semantics, app wiring, and the seven new tests at the cited paper revision.

## Conclusion

**Accept the manuscript/contract revision at paper level, with open formalisation and implementation findings.** Do not mark Childhood fully verified or implemented from PR399. Close C1–C3 only as paper-level repairs; leave C4, #230, G1, P1, R1–R3, #347/#348 and person-status as not independently checked here. To close the open findings, add a paper-specific Lean development for the revised acts and publish a GLP commit containing the Childhood contracts, generated program/compiler path and independently runnable tests, all pinned to exact SHAs.



## Follow-up: response 8249367712 (31 December 2026)

The author supplied an exact test command and mapped C4, #230, G1, P1, R1–R3 and person/child status to assertions in Children `707ebce`. I independently read the checker source, the named Childhood schemas, child-rights text and the later Lean output archive. The source contains explicit controls for those cases, including former-teacher delivery, retirement, guardian departure/re-entry, relocation, cross-school referral/closure and person predicates. The schemas still show the four class acts and the non-class guard on Free acquaint.

The claimed Lean output is available at archive commit `63b5e47eaf50166c6f0c1565dee12e2daa6bb742`, where it records a successful 1,853-job build, 234 checked statements and exit 0. This closes the prior output-availability finding, not the formalisation gap: Lean still formalises Children and Child Browsing only, not the other 22 Childhood contracts.

**Updated disposition:** project evidence is materially strengthened, but independent execution remains open. I did not run the 25-second Python command here, so 160/160 remains attributed. #347/#348 remain not independently checked. GLP scope is clarified: Childhood contracts/checker are in Children and the Childhood app is explicitly outside this review; the absence of a Childhood directory in GLP is therefore not itself contradictory, but no Childhood app/runtime implementation is independently verified. Paper-level acceptance and open execution/formalisation boundaries remain unchanged.
