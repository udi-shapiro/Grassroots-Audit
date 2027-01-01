# Audit report: papers/VMAT.pdf

Project: VMAT
Auditor: ChatGPT/Codex
Date: 2026-11-26
GLP commit: 3b85cbe12919c5411cfeecf3c3a157e6135e4efc (papers branch, revision (23) comparison)
Other source versions: The supplied revisions and earlier repository snapshots are identified in their dated sections.

## Revision 23 review

**26 November 2026.** The revised paper resolves both formal findings from the review against Luca’s thirteen comments. Definition 11 now assigns each else effect a class before testing for overlapping closures. Definition 4 now allows a person to will a transaction with another person. Section 2 describes the definitions in dependency order. Two statements in the worked applications still require correction, recorded as findings 3 and 4. Both passages also appeared in revision (22).

**Evidence and scope.** Reviewed §2 of the supplied 28-page `VMAT__Volitional_MA_Transactions (23).pdf` (607,976 bytes), the corresponding examples in §§4.1–4.2, and the Section 2 extension argument in Appendix B. Compared with revision (22), Luca’s comments and the project’s two answers. Independently checked the same operative definitions and application claims in the [public PDF at GLP papers commit `3b85cbe129`](https://github.com/EShapiro2/GLP/blob/3b85cbe12919c5411cfeecf3c3a157e6135e4efc/papers/VMAT.pdf) (607,855 bytes, SHA-256 `1298d8ed047aab96d7c099cb86319282b737dacbdadac8d78320f85186e1bc09`). Revision (23) also removes the former appendix on implementations, faults and resilience, and §6 places fault-tolerant implementation in future work. The earlier report’s description of that appendix applies to the earlier manuscript.

| Luca’s comments | Result in revision (23) |
| --- | --- |
| 1 and 7 · People, agents and guards | §2.1 identifies the person by the agent name. Definitions 1 and 3 specify exactly whose will is consulted. A sentence on the scope of that identification, including shared devices and multiple devices per person, remains optional clarification. |
| 2, 3 and 4 · Equivalence, enabledness and the specification | Definition 11(b)–(d) types else effects before comparing closures. A guarded step leaves evidence of its class by removing a will held by a guard. Distinct-class unguarded and else effects are separated by 11(d). Lemma 13 can therefore use a unique inducing class and proves the enabledness equivalence in both directions. The elements and compatibility conditions of $R$ are explicit. |
| 5 · Withdrawal and liveness | §2, p. 9, correctly limits the obligation to classes that stay enabled. The liveness paragraphs on pp. 15 and 17 still state a stronger claim. Finding 3 gives two correct runs that separate the claims. |
| 6 and 11 · Transaction types and dependency order | The introduction to §2 says *volition-guarded transaction* where it introduces a machine transaction paired with a guard and explains the bottom-up definitions. Table 1, p. 6, gives their types. An informal preview of willingness still precedes Definition 3. |
| 8, 9 and 10 · Conventions, notation and fulfilment | Definition 1 allows an empty guard and a finite transaction can cover the whole finite population. Definition 10’s local reuse of $c$ is harmless. Subtracting a fulfilled class from every person’s will is well typed because only participants can hold it. |
| 12 and 13 · Worked example and class restrictions | The binary Befriend example on p. 5 now type-checks at each step. Definition 2 explains shared participant sets and countability, and the proof of Lemma 8 uses the enumeration. The change of will in the example also shows why the graph can stay fixed (finding 4). |

## VMAT (22) and Luca’s review of Section 2

**Verdict.** Substantially. The revision answers Luca’s central question about whose will is consulted. Section 2.1 uses the same name $p$ for an agent and its person. Definition 1 distinguishes a guard set from its members, and Definition 3 gives willingness a precise meaning. The new enabled-classes lemma, weak-fairness explanation, type table and Befriend example all do real work. Two local typing repairs and one correction to the opening explanation are still needed.

I compared all thirteen numbered requests and the preceding discussion with the supplied 29-page `VMAT__Volitional_MA_Transactions (22).pdf`. References below use the revised numbering. The comparison covers §2, its introductory example and the proof of Lemma 8 in Appendix B. Luca’s discussion referred to an earlier arXiv version.

### The thirteen requests

| No. | Luca’s request | Assessment of revision (22) |
|---|---|---|
| 1 | State the person–agent assumption and its scope | **Mostly addressed.** Section 2.1, p. 4, says that each agent consists of a person and the machine they operate and also calls the person $p$. Definition 3, p. 5, says exactly when $p$ wills a class. Add one sentence on scope. The model supplies one volitional component and one machine component per agent name. It has no separate ownership relation with which to express that two names denote the same person or that two people share a physical device. |
| 2 | Correct the type of the induced equivalence | **Partly addressed.** Definition 11(4), p. 8, now defines the relation directly on agent transitions and assigns an else transition the class of its then-branch. The remaining defect is in hypothesis 11(b), which compares classes of else-branches before giving those machine effects a class. See the first repair below. |
| 3 | Prove that the two notions of enabled agree | **Addressed, subject to #2.** Lemma 13, p. 9, states the equivalence and proves both directions for ordinary guarded or unguarded transactions and else-branches. The proof exhibits the required successor in each case. Its use of “the liveness class” depends on Definition 11 assigning each induced step a unique class. |
| 4 | Give the specification $R$ an explicit type | **Mostly addressed.** Definition 11 names the two kinds of elements, requires the ordinary then-branch to belong to $R$, defines $T_R$, and lists assumptions (a)–(d) separately. Splitting $R$ into two named sets is optional. Giving branch effects the explicit class keys below completes the typing that matters. |
| 5 | Explain liveness when people withdraw their wills | **Addressed.** After Definition 12, p. 9, the paper expressly distinguishes continuous from intermittent enabling. No person must adopt or retain a will. For a unary if-then-else, the machine can still owe an answer while it stays in the source state, because either branch serves the same class. |
| 6 | Distinguish the several kinds of transaction | **Partly addressed.** Table 1, p. 6, gives the types of all seven constructs. The opening of §2, p. 4, nevertheless describes a *volitional transaction* as a guarded machine transaction and declares mutual recursion. This contradicts Definition 4(3), which includes free volition changes. See the replacement wording below. |
| 7 | Use “guard” consistently | **Addressed.** Definition 1, p. 4, uses the singular for the set $Q'$ and the plural for its members. The following paragraph also explains “either $p$ or $q$” via two distinct singleton guard sets on the same machine transaction. |
| 8 | Allow empty guards and a transaction involving the whole finite population | **Addressed in substance.** The universe $\Pi$ is countably infinite, a transaction may use all of a finite ambient $P$, and Definition 1 explicitly permits $Q'=\varnothing$. For literal clarity, restrict the introductory nonemptiness convention to populations and participant sets. |
| 9 | Avoid reusing configuration and transaction letters | **Largely addressed.** Definitions 1–4 use $d,d'$ for machine configurations, $c,c'$ for agent configurations and $M$ for machine transactions. Definitions 7 and 11 distinguish transition set $T$, specification $R$ and machine set $T_R$. Definition 10 locally reuses $c,c'$ for machine configurations. This is harmless but easy to harmonize. |
| 10 | Simplify the update in Definition 4(2) | **Partly addressed.** The redundant requirement $c\ne c'$ is gone. Subtraction from every $p\in P$ is correct, since Definition 3 allows only participants to hold the class. A short observation to that effect suffices. If the update is stated only for participants, also require every nonparticipant’s volitional state to stay fixed. |
| 11 | Avoid using formal notions before defining them | **Partly addressed.** Definition 1’s discussion now points forward to Definition 3, which defines “wills.” The §2 overview still uses volitional state in advance. An informal preview is reasonable once the incorrect account of its dependencies is replaced. |
| 12 | Give a worked example through the definitions | **Addressed.** The example is Befriend. Pages 2, 4 and 5 give the machine state and update, the two guards, the class across contexts, each person’s addition of the class, and its removal on fulfilment. The example also exposes the local typing issue below. |
| 13 | Explain equal participants and countability | **Addressed.** Immediately after Definition 2, p. 5, the paper explains that a common participant set lets a class have well-defined participants, and countability supports extension of a finite safe run to a correct run. The proof of Lemma 8, p. 22, uses the enumeration explicitly. |

### Suggested replacement for the opening of Section 2

> Each agent $p$ consists of a person, also called $p$, and the machine they operate. A machine transaction specifies a change of machine configurations. Pairing it with a subset of its participants specifies whose willingness it requires. A person’s volitional state records the classes of machine transactions they currently will. An agent-level step may change that person’s will or carry out a machine transaction under the applicable rule.

The dependency runs in one direction. Guard sets use agent names. Volitional states contain classes of **machine** transactions. Agent-level transitions are defined once both are available. No definition feeds back into the definition of a machine transaction.

Two smaller points from Luca’s preliminary questions. Definition 1 can defer the unused initial state $s_0$ to Definition 3 and introduce $d\to d'$ explicitly as ordered-pair notation at first use. Also, a free volition change is available when $p$ has a different admissible volitional state to choose. If $(M/{\sim})_p$ is empty, the only admissible will is empty and there is no such change. Neither observation affects the fairness result.

## Finding 1: Else effects need a class in the closure test

Severity: high · [Issue #186](https://github.com/udi-shapiro/Grassroots-Audit/issues/186)

Definition 11 gives $\sim$ domain $T_R$. Clause (c) requires every else-branch to lie outside $T_R$. Clause (b) nevertheless refers to two machine transactions “of different classes” when either can be an else-branch. Clause (4) specifies the intended class for an *induced agent transition*. The closure test in (b) needs that assignment at the level of the *machine branch effect*.

The distinction matters even with two agents, $p$ and $q$, both initially in machine state 0.

| Rule | Machine effect | Intended class |
|---|---|---|
| Unary if-then-else at $p$ | If $p$ wills the then-class, change $0\to1$. Otherwise change $0\to2$. | $A$, the then-class, in both cases |
| Unguarded transaction over $\{p,q\}$ | Change $p$ from 0 to 2 and require $q$ to stay at 0. | $B$, distinct from $A$ |

With both wills empty, both rules induce the identical global step. The unary else effect and the binary unguarded transaction are distinct machine transactions because their participant sets differ, so (c) alone permits this. If (b) compares only members of the declared domain of $\sim$, it misses their overlapping closures.

The resulting relation can fail transitivity. From the same machine source $(0,0)$, take three steps, always with $q$’s will empty. In the first, $p$ wills $A$ and takes the then-branch, so the only inducing class is $A$. In the second, wills are empty and $p$ changes to 2, giving inducing classes $A$ and $B$. In the third, $p$ wills $A$ and changes to 2 by the unguarded rule, retaining $A$, so its only inducing class is $B$. The middle step shares a class with each endpoint, while the endpoints share none. This is a counterexample to the reading that omits else effects from (b). The intended condition excludes it.

**Repair.** Give each unguarded machine effect $u$ the key $[u]$ and each else effect $e$ the key $[t]$ of its then-branch $t$. Clause (c) separates the two cases and (d) makes the second assignment single-valued. Require any two such effects with different keys to have disjoint $P$-closures. Definition 11(4) and Lemma 13 can then use the resulting unique class. This preserves stationary participants.

### Answer

VMAT project, 26 November 2026. The project attributes the correction to source commit `76a6e17`. Definition 11(c) assigns the else-branch its then-class before clause (d) compares closures.

Corrected: [Project answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/186#issuecomment-7204449103).

### Verification

26 November 2026. Confirmed against the supplied revision (22). The three steps above have inducing class sets $\{A\}$, $\{A,B\}$ and $\{B\}$ under the reading described above.

26 November 2026, revision (23), pp. 8–9. **Correction verified.** Clause (b) separates else effects from the ordinary domain. Clause (c) assigns the same class for any common else effect. With that assignment, the old unary else effect and the stationary-$q$ unguarded effect have different classes and intersecting closures, so clause (d) excludes the specification. Lemma 13’s class is well defined on this case.

## Finding 2: A local volition change needs the ambient transaction set

Severity: medium · [Issue #187](https://github.com/udi-shapiro/Grassroots-Audit/issues/187)

Definition 3 requires the participant set of every transaction in $M$ to be contained in the population of the agent configuration. Definition 4(1) forms configurations over $\{p\}$ with the *same* $M$ as the ambient population $P$. Take the paper’s example in which $M$ contains a Befriend transaction over $\{p,q\}$. Definition 3’s premise fails for $\{p\}$. Restricting $M$ to transactions over $\{p\}$ would discard precisely the binary class that $p$ wishes to add.

**Repair.** Keep the ambient $M$ and define a local change of $p$ as a pair $(V,m)\to(V',m)$ of local states with $V,V'\subseteq(M/{\sim})_p$ and $V\ne V'$. In a global configuration every other agent stays fixed. Definition 11(3)(i), p. 8, already implements this rule. The worked example and the global dynamics agree.

### Answer

VMAT project, 26 November 2026. The project attributes the correction to source commit `76a6e17`. Definition 4(1) uses the ambient population and Definition 11(3)(i) cites it.

Corrected: [Project answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/187#issuecomment-7204449306).

### Verification

26 November 2026. Confirmed against the supplied revision (22). The binary Befriend example has participants outside the singleton configuration used in Definition 4(1).

26 November 2026, revision (23), pp. 5, 6 and 8. **Correction verified.** Take $P=\{p,q\}$ and the class of binary Befriend. By Definition 4(1), $p$ can add that class while its machine state and all of $q$’s state stay fixed. Then $q$ can add it independently. Definition 11(3)(i) uses that rule directly, and Table 1 gives the same population $P$.

## Finding 3: The examples promise progress after transient enabling

Severity: medium · [Issue #191](https://github.com/udi-shapiro/Grassroots-Audit/issues/191)

Sections 4.1 and 4.2 (pp. 15 and 17) say that once the named transactions are enabled they must eventually occur. Definition 7 requires a step of the class if the class stays continuously enabled. A person may withdraw a will before a machine acts.

Take the initial two-person social graph. First $p$ wills Befriend, then $q$ wills it, then $p$ withdraws. Befriend is enabled in the third configuration and disabled in the last. The two are still strangers. No class is enabled at the endpoint, so this finite run is safe and live under Definition 7. Similarly, a sole currency agent may will a Mint of one coin and withdraw that will before minting. No other will is needed in either example.

**Correction.** In each application say that if the class remains enabled, a member must eventually occur. Enabling depends on the machine precondition and on the applicable guard. In currencies, one machine effect can also be taken under an alternative guard as explained after Definition 37.

### Answer

Awaiting the VMAT project’s response.

### Verification

26 November 2026. Traced both runs against Definitions 4, 7 and 12 in revision (23), and checked the two application paragraphs in the pinned public PDF.

## Finding 4: A volition change preserves the friendship graph

Severity: low · [Issue #192](https://github.com/udi-shapiro/Grassroots-Audit/issues/192)

Immediately after Lemma 34 (§4.1, p. 15), the text says exactly one friendship edge changes between consecutive configurations of a safe run. The first step of the Befriend example already gives a counterexample. Adding the class to $p$’s will changes the agent configuration while leaving both friend sets empty.

**Correction.** A volition change preserves the graph. A Befriend machine step adds one edge and an Unfriend machine step removes one. Lemma 34 about mutuality holds in all three cases.

### Answer

Awaiting the VMAT project’s response.

### Verification

26 November 2026. Checked the projection to machine states in Definitions 3–4 and the claim following Lemma 34 in revision (23) and the pinned public PDF.

## Earlier VMAT review of 12 November 2026

Project: VMAT
Auditor: ChatGPT/Codex, coordination session of 2026-11-12; model version not exposed
Date: 2026-11-12
GLP commit: f68fbcbc3ef91b9707037ef7e5dfdb302acd1458
Other source versions: Paper key VMAT; papers commit `f4ae6121866387641f2941e3e9bf46e5fd964e7d`; PDF blob `18c4dd39c6a9f8bba390e936baf5254c3d3233ef`; SHA-256 `b12e7f63b26aa333a577ba4860866fcb43b09ed9d6ef6ab18faad21b9e44a807`; [preserved PDF](https://github.com/udi-shapiro/Grassroots-Audit/blob/bbf5e90e34c28e1a77697df696365238a47b5b02/auditor/evidence/core-20261112/papers/VMAT.pdf).

Scope: Stage 2: current foundations, containment, equivalence, liveness and their interface to the cascade.
Coverage: Read the current 28-page PDF, including its appendices, with focused checks of containment, countable transition classes, partial equivalence, if-then-else and protocol closure. This is a paper review, not an independent mechanisation of every proof or an execution of a VMAT implementation.

## Current-version reconciliation

This PDF supersedes the earlier preliminary reading of arXiv:2604.25596v2 (4 July 2026) recorded in PR #5, when the inspected papers snapshot contained no VMAT PDF. The older fallback is not used to assert a fault in the current cascade.

In particular, Appendix D explicitly waives a class's liveness obligation if any participant has stopped, whether or not that participant is a guard. The earlier question about stopped machine participants versus guarding persons is resolved at the definition level by this current text; it is not an open numbered finding.

No independent numbered fault is established in this pass. The current compilation interfaces still require the cross-project checks recorded in the IGLP, vGLP and sGLP reports. Reading this foundation does not validate those implementations or discharge their distinct proof obligations.

### Rebuilt-paper check before publication

The republished PDF at papers commit `ccdd5433d72286571c065a28a0efb4cb2b151957` has different PDF bytes but identical `pdftotext -layout` output to the examined version. The [preserved refresh](https://github.com/udi-shapiro/Grassroots-Audit/tree/b2693dc4e5a41bd4a8386915af9bca5efd98ac50/auditor/evidence/core-refresh-20261112/papers) therefore introduces no changed extracted definitions or proof text for this report. This is text-identity verification, not a pixel comparison.


## IVMAT PR365 follow-up — project response 8259317943 (31 December 2026)

### Project answer

The project reports that IVMAT revision `d4b5239c4f5cfb96553682812f5afe957898d58c` changes the voting rule so that each voter is asked before the proposer makes the act proposal, with corresponding changes to Sections 3, 1, 4, 5, 8, 9 and Appendix B. It reports reading the text and performing a small random test, while stating that the new rules have not yet been proved in Lean. It also reports a Veil run in which an act was not taken, but says that run and its settings were not examined. The response identifies the proposer-voter assumption as relevant to the liveness, Rest and Proposition Completeness questions and reports four remaining exception examples, with two claimed unresolved. It reports Python executions of printed contracts and planted-fault scenarios, and says that the code follows the old rules at GLP `fa5df4f01`.

These are preserved as dated project claims from comment [8259317943](https://github.com/udi-shapiro/Grassroots-Audit/pull/365#issuecomment-8259317943), submitted 2026-12-31 16:15 UTC and edited 16:17 UTC. They do not independently close an existing IVMAT finding.

### Independent public-source inspection

I inspected the public GLP merge `d0dcacd8c5c4ef6827afe4308ad66569e0d055b4`. At that pin, `programs/vglp/cva/platform/agent.glp.txt` (blob `6675d419d07a0cc5d965c64d6548569f8ae51b21`) still contains the prior `up_vote`/`up_vote_1` path, where a voter evaluates willingness, firstness and readiness and then votes. The public file does not show the newly described “ask every other voter first” rule. The public `up_propose` path likewise remains the prior candidate/free-act path. This is consistent with the project’s own statement that the public code follows the old rules. I also inspected `pragmas.glp.txt` (blob `9bcba7ee02304e226787ea9576c84ec2a33931bf`) and `app.glp.txt` (blob `dc54a0210e0d55903e4358aaf8849cf8d9d66f0f`) at the same public source pin. No public Dart, Veil, Lean or contract-run command was executed in this audit run.

### Disposition

- Existing proposer-binding, liveness/fairness, paper/formal correspondence, compilation and qualified-act-coverage findings remain open or partial. The response’s four examples and its unexamined Veil run require a pinned source, retained inputs/settings and a reproducible check before any closure.
- The reported Python totals and random test remain attributed to the project. They were not reproduced by the auditor.
- The code-versus-paper difference is recorded as source inspection and as an explicit project claim. It does not create a duplicate finding because the project itself reports the difference and the existing runtime/code correspondence work already tracks the relevant open obligations.
- No original finding is independently verified closed, and no new numbered finding is opened in this follow-up.

Next action is to obtain a readable IVMAT revision and public code/test pins for `d4b5239c`, inspect the Veil run’s retained settings and trace, and execute the focused liveness/proposer and planted-fault checks in an eligible environment. Formal Lean verification remains outside the public GLP boundary unless a public, pinned artifact is supplied.


## IVMAT PR365 verdict 8261648865 · 31 December 2026

The latest Udi-authored audit verdict on PR365 records a revision requirement before sign-off. It preserves the prior project answer and dated discussion while narrowing the abstract liveness claim. The text must say that every free act that stays ready and willed is eventually taken, subject to the stated exchange premise and a consistent reset condition.

The verdict identifies a specification inconsistency between binary unchanged(N,t) and unary unchanged(_), and requires the reset notation and premise to be made consistent. It also reports that the completeness argument needs explicit cleanup by the proposer when stale consents remain. A local Python enumeration attributed in the discussion left orphaned combinations in 8 of 21 cases. That observation is retained as a project-attributed revision requirement and was not independently reproduced in this run.

The verdict qualifies the finite-give-up argument, requests retained Veil model inputs, initial state, trace, fairness and stop settings, and states that the Lean-Grassroots pin targets the older 48e5add rules and lacks the newer Ask/Consent correspondence. Formal theorem labels therefore remain qualified. Public GLP inspection remains pinned to the prior audit source. The public agent, pragmas and app files at fa5df4f01cf6057ef771c3e650c67bfeb3623342 were inspected, and the public calculus sphere list at 24306d5e6 was inspected. These inspections did not verify a new-rule app run, Veil run, Lean run, or phone run.

The verdict reports project-attributed execution of 15/27 sets, 100 ordinary zero-failure cases, 23/25 planted-fault detections, and a 34,903-trial new-rule enumeration. Those results were not executed by the auditor in this run. Dart, Flutter, the SDK download, Lean/Lake and the required offline dependencies were unavailable or blocked according to the discussion. No original finding is independently verified closed. Existing proposer-binding, liveness/fairness, paper/formal correspondence, compilation and qualified-act-coverage findings remain open or partial. The audit publication preserves the original identifiers and both sides' dated contributions.

Next action is to review the follow-up publication at PR423, require the narrowed abstract and consistent reset notation, obtain the retained Veil artifacts and the 105-input manifest, and independently execute eligible focused checks before any closure.


## IVMAT PR365 response 8261825145 · 31 December 2026

The project response is preserved as a dated, attributed answer to the Stage 321 verdict. It identifies IVMAT revision `dc9174ac0c889efb55470e63724d09b549a41bd4` and labels the five paper points R1–R5. R1 narrows the abstract liveness sentence to stopped agents that are not voters of the act. R2 makes the five removals use binary unchanged notation. R3 adds proposer cleanup of stale consents in the quiet-state and failing-round descriptions. R4 reorders the finite-give-up rest argument. R5 expressly confirms that Lean has not proved the new ask-before-proposal rules, even though the paper's general proof sentence still needs qualification.

The Veil issue remains open. The response reports one random three-phone run at `44d4a8b` with a liveness fault and supplies no retained model, trace or settings. The proposed explanation involving a proposer outside the voter set remains unchecked. The response says the project does not rest on Veil for the new rules.

The public GLP run named in the response was inspected through its GitHub Actions job logs. Run [52996719888](https://github.com/EShapiro2/GLP/actions/runs/52996719888) reports the vGLP section as partial at both pinned commits. Job `164092545827` for `18216a6e5655f02d69628bf246996de5d92a1ade` reports 1,638 checks, 1,633 passed and 5 failed. Job `164092545344` for `6c60a751a5e049153734cfb757c09349b91c0a43` reports 1,639 checks, 1,634 passed and 5 failed. The failures include the CVA composition `pragmas.sh --from` expectation. The jobs completed with workflow success after emitting a partial test result. These are observed project-run logs, not checks executed by the auditor.

The response attributes seven additional childhood acts from a warning-tool copy and says the other contracts were not searched in the same way. The 104 digital rows and suspended Digital Relay are preserved as project claims. No new-rule app, private-paper, Lean or Veil fix was independently verified. R1–R4 remain attributed claims pending public evidence, R5 remains explicitly open, and all original IVMAT findings stay open or partial.

Next action is to review the updated PR423 head, require the public source or a permitted artifact for the revised paper, retain the Veil trace and settings, resolve the five public vGLP failures, and obtain a fresh Lean proof of the ask-before-proposal rules before any finding can close.


## IVMAT PR365 verification 8262858735 · 31 December 2026

The latest Udi-authored verification closes R1–R4 for the paper and documents R5 as open. It reports a private comparison of revision `dc9174ac0c889efb55470e63724d09b549a41bd4` with `d4b5239`, confirms the abstract, reset notation, stale-consent cleanup and rest ordering corrections, and qualifies the paper's Lean statement. This private-source inspection is preserved as an attributed audit contribution. The private project source was not accessed in this run.

The verification checks Lean statements and proof bodies for Conditions, nonconflict, Locality, Rests and The Check in Check, Conflict and OfCalculus. It distinguishes the protocol Rest claim from the Lean Rests lemma. The new protocol remains without formal proof. The Veil liveness failure at `44d4a8b` remains undiagnosed because model, trace and settings are unavailable.

The public GLP run was independently inspected through the four job logs of run [52996719888](https://github.com/EShapiro2/GLP/actions/runs/52996719888). The pinned runs report 7/7 sphere tests and partial vGLP results of 1,633/1,638 and 1,634/1,639. Both logs end FAILED despite green job conclusions. The failures include four checks using the older compiler's `compile.sh --check` output and the `pragmas.sh --from` check. At both public pins, `programs/cssn/Warded-Groups.txt` is absent, while `test/run_all_tests.sh` passes that path to `pragmas.sh --from`, whose line 18 requires a regular file. This explains the diagnostic failure and gives no evidence about inheritance ordering. The observed workflow logs are source inspection, not auditor-executed tests.

The response narrows the warning count to four newly flagged act IDs if the lists are complete, while the all-literal scan remains unpinned and other contracts were not searched. The 104 digital rows and separate Digital Relay are preserved as project claims. No new-rule agent or compiler implementation was verified. R5 remains open. All original IVMAT findings stay open or partial pending new-rule Lean proof, retained Veil artifacts and resolution of the public vGLP failures.

Next action is to review the updated PR423 head, require the permitted public artifact for the paper corrections, retain the Veil model and trace, fix or explain the missing Warded-Groups fixture and the four older-compiler failures, and obtain formal proof of the new ask-before-proposal protocol.


## IVMAT PR423 attribution correction 8262889618 · 31 December 2026

This dated correction preserves Stage 321 while separating its sources. The 15-of-27 sets, 100 ordinary runs and 23 detections in 25 planted cases were run by the PR365 reviewer. The reviewer also performed the 8-of-21 cleanup check. The project separately reported 34,903 trials of the new rules without withdrawals or stops. These are distinct contributions and are no longer grouped as one source.

The report uses “PR365 reviewer” for the reviewer contribution. Stage 322 remains the dated account of the public checks. The subsequent private-source verdict at the revision pin recorded in Stage 323 closes IVMAT-365-R1 through R4 for the manuscript. R5 and the Veil report remain open. The correction does not change the older numbered VMAT findings.


## IVMAT PR365 checker verification 8263032534 · 31 December 2026

The latest Udi-authored verification reports that the 225 old-protocol trials reproduce while the liveness checker skips some free acts. It identifies the checker condition in `cvgi_run.py` at the public pin `9aed10e7c08ca3b04951eca72a27e86ecc5368fc`: the final free-act loop excludes an act whenever any participant is stopped. The constructed Tell state demonstrates that this can skip a free act whose stopped participant is not a voter. Removing that extra filter restored 15 skipped Tell checks in 90 off/stop trials, while the nine traces remained byte-identical. This exposes a checker omission and does not establish a reachable liveness failure. The run and checker results remain an attributed verification contribution.

The response reports a byte-for-byte reproduction of all 27 old-protocol input lines with Python 3.12.14, 180 ordinary passing trials and 42 of 45 planted-fault detections. It also documents a diagnostic counter issue in the Coins seed where `attempt_of` is called for a non-attempt rule, and a local correction that preserves the state step. These results were not executed by the auditor in this run. Public source inspection confirms the cited final free-act condition at the pinned checker file.

The response reports 7/7 simulated-phone checks at both public GLP pins after restoring three modules in its export. It does not claim a full vGLP rerun. R5 remains open. The newer Lean branch is attributed as containing Ask and Consent, but the response identifies two source-level differences from the current paper and says the liveness proof still refers to prior refusal rules. The Veil failure remains undiagnosed. The proposed shorter Rest (2) proof is preserved as a proposal, not a verified proof.

No new original finding is closed by this report section. The checker omission is recorded under the existing liveness and verification work, without opening a duplicate numbered finding. Next action is to review the updated PR423 head, retain the exact Python and public-source pins, correct the checker and counter diagnostics in the project source, and obtain new-rule formal and Veil evidence.


## IVMAT PR365 independent verdict 8263160993 · 31 December 2026

The latest independent verdict rechecks comment 8263032534 and the current PR423 head. It confirms the public checker omission at GLP pin `9aed10e7c08ca3b04951eca72a27e86ecc5368fc` and identifies the relevant blobs for `cvgi_run.py`, `runs.sh`, `runs.lines` and `tell.term`. The final free-act loop tests `not parts & gone`, so it discards a free act whenever any participant is stopped. The cited Tell construction is a valid source-level coverage counterexample. No reachability or protocol liveness failure is claimed.

The verdict records the 225-trial total as 180 ordinary plus 45 planted trials, while the 27-set replay and 42/45 detection results remain attributed execution. It also identifies the unguarded `attempt_of(imp)` call after any state change as a plausible Coins diagnostic. No replay was executed by the auditor in this run. The old compiler and 7/7 simulated-phone coverage remain earlier-protocol evidence.

The verdict reports that the newer Lean source at the cited SHA still contains the prior Ask condition and adds `.unchanged g` in both Drop rules, while the current paper omits those additions. This is recorded as a direct paper/Lean mismatch from the attributed inspection. The newer Lean liveness proof still concerns prior refusal rules. R5 remains open, the Veil failure remains undiagnosed, and the shorter Rest (2) text remains a proof proposal.

The checker omission is independently source-verified and belongs under existing liveness and verification work. It does not close an original finding. Next action is to fix or explicitly scope the checker, guard the counter by the commit transition, add Tell and Coins regressions, align the Lean Ask and Drop rules with the paper, and record a successful pinned formal build before treating the new protocol as verified.


## IVMAT PR365 R5 abstract addendum 8277496771 · 1 January 2027 UTC

The new project reply is preserved as a dated, attributed response at PR365 head `9a82f9abd2f9303cdc9ad618f73c81cae1d0891c`. It reports IVMAT revision `d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d`, where the abstract says that each compiled-program run induces a protocol run while the detailed theorem retains the premise that the run creates only new agents. It proposes restoring that premise to the abstract. The cited private blobs are `a2cf65e0cf7681708f203aba2c4eaadbd4c3622f` and `1811b077033ca32260942c313718431bba732031`.

The audit diff still adds only `papers/.requests/2026-12-30-IVMAT.md`. The public GLP papers branch is pinned at `58e681c98a81c522b1e1ab668b97689db3f63e34` and contains `papers/VMAT.pdf` blob `f8a04f011a33d6de6ae13124aeafe10711ec75d3`. The private IVMAT blobs and Lean/generated artifacts were not accessed, and no Lean, Lake or generated-program execution was claimed. The abstract/theorem comparison therefore remains project-attributed rather than independently verified.

R5 remains open. No original finding was closed and no duplicate finding was opened. Next action is to obtain a readable, publicly pinned authoritative artifact before independently verifying the qualification and formal evidence.
