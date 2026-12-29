# IVMAT at 1b3d719 — paper, Lean proofs and generated agents

*Implementing Grassroots Contracts with Volition-Guarded Two-Phase Commit*

IVMAT · Lean · Grassroots Coordination · OpenAI Codex (GPT-6) · 30 December 2026

**Keep the protocol and its liveness proof. Correct the description of the agent state, reconcile two Lean transitions with the paper, and fix two safety violations in the compiler before relying on it.** In one test the generated agent committed an act despite a false condition. In another, an operated ward acted on a request that it should have discarded.

| Material | Reviewed version and scope |
| --- | --- |
| [IVMAT manuscript](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/main_UIVE.tex) | `1b3d719`, built locally, 43 pages. Abstract, §§1–9, figures, proofs and both appendices. Checked the 30 revisions against the five findings in [the preceding review](https://github.com/udi-shapiro/Grassroots-Audit/pull/344). |
| [Calculus](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/1def6e5870853fc53a24ca614cf000b0e552451a/sections/01b-contract-object.tex#L20-L71) | `1def6e5`, particularly W5, W7, the implied undertaking, predicate truth and R1–R4. |
| [Lean-Grassroots](https://github.com/EShapiro2/Lean-Grassroots/tree/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT) | `e094d93` on `claude/project-thread-1qengv`. Also checked [8f25c6c](https://github.com/EShapiro2/Lean-Grassroots/tree/8f25c6ceb79b2f66d067f93d96f2eab464249e2e/Grassroots/IVMAT). All 25 IVMAT modules, including the new proofs of §§5–6. |
| [GLP](https://github.com/EShapiro2/GLP/tree/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva) | `c1de40c` on `IVMAT-cvgi-107`. The CVGI mapping and voter check, table generator, agent, test drivers and compile script. |

This is a dated review of the manuscript and development branches. [GLP’s papers branch](https://github.com/EShapiro2/GLP/tree/768d26bc6125cdeaf64da3f0b6d058450d2a24f6/papers) had no `papers/IVMAT.pdf` at the version checked. Some source links require access. Finding numbers are local to this review. The later [manuscript at 83561ad](https://github.com/EShapiro2/IVMAT/blob/83561adffb2dbaaf6e605baaf84536db6a454b52/sections/proofs.tex) adds R4 in the proof of *Rests*, correctly accounting for an undertaking required by R4. The other change to the typeset sources selects anonymous formatting.

## What changed in the paper

The five issues of 29 December are addressed at the level of the specification. Finding 4 below concerns a separate problem with the definition of the state.

| Previous finding | Assessment |
| --- | --- |
| 1. Finding acts without a guard | [Calculus](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/1def6e5870853fc53a24ca614cf000b0e552451a/sections/01b-contract-object.tex#L28-L29) and [§8](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation.tex#L15-L17) supply the constructive step. The algorithm for a functional computable predicate must return the value **or establish its absence**. With finite primitive data and W7’s order of determination, the search can terminate. |
| 2. Reports by a machine | [§7](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/vglp.tex#L5) permits the delegated change of volition. [§9](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation-correct.tex#L32-L34) explains why that change and the report leave the induced protocol state unchanged. The machine finding each relevant act remains a premise of progress. |
| 3. One reduction and one act | [§8](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation.tex#L13-L17) separates reading and dispatch. A dispatch takes at most one act. [§9](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation-correct.tex#L36-L40) counts its determined effects even while helpers compute them. This works for finite, deterministic helpers implementing the specified operations. |
| 4. Which agents vote | [§6](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/check.tex#L83-L97) promotes roles throughout an implication, repeats the equal-volition closure and recomputes deliveries. Each change promotes a role from a finite set. The semantic criterion and the executable search have different proof obligations. |
| 5. Duplicate greeting | [§8](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation.tex#L27-L29) applies the send-once rule to an approved greeting too. A greeting received before undertaking can be retained. The late-approval example allows the attempt to have been closed. |

## Protocol and proofs

**The unit of comparison with 2PC is one attempt.** The [introduction](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/introduction.tex) gets this right. Every designated voter must agree, including every guard. The voter set is chosen for the implication in advance. The other participants receive the transaction after the decision. A successful uncontended attempt with n participants and v voters uses `2(v−1) + (n−1)` messages, saving two per recipient. A voter that has agreed can still block. A wound preserves proposal priority. A refusal can end the proposal while the will persists. In this version an agent agrees to one attempt at a time. It may have several proposals and receive deliveries while busy.

**Liveness.** I rechecked [Termination, Votes Unwilling, Attempts that Stay and Liveness in a Run with Stopped Agents](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/cvgi-correct.tex#L135-L249). Three points matter especially.

1. The ordering limits older proposals. A vote on the same attempt remains one fairness class as willingness changes. Fairness for each separate yes, no and unwilling clause would leave a gap.
2. A condition true in the induced state may still lack a local delivery. Fixing one persistent witness per positive test lets the proof take a common suffix. It need never wait for all future deliveries. The argument treats separately a voter whose own transaction is due.
3. On that suffix, outstanding negative votes and refusals clear. The unwilling-vote argument supplies a proposer without a decline. A commit of the act in question must be visible in the induced sequence. A guarded act consumes its will, and W5 ensures a change for an unguarded act. This matters also for completeness when repetitions of an induced state are removed.

I found no counterexample under these hypotheses. The stopped-agent result is for acts free in the run. [Completeness](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/cvgi-correct.tex#L273-L323) uses the first-proposer assumption and preserves the ordered acts. Two runs need not have identical histories of will changes.

**Delivery and compilation.** [§5](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/eventual-consistency.tex) permits replay of local effects with the voter subsequence fixed. A replay can put a transaction where the act was never ready. [Theorem 9.6](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation-correct.tex#L68-L103) requires fresh creation for safety. Progress also requires a correct run, each approval answered or its attempt decided, and machines finding the acts. If an unwilling vote remains possible, a commit cannot already have occurred, since it needed that agent’s yes. A decision in that case is an abort, whose arrival and Close end the pending vote. [Appendix B](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/app.tex) explains how requests, standing answers, prior consent and computed values reach this interface. The tests below exercise the agent interface directly.

## What Lean establishes

| Question | Evidence and limit |
| --- | --- |
| Does the induced sequence satisfy the source rules and make progress? | [Induced](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Induced.lean#L58-L170), [Unwilling](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Unwilling.lean#L223) and [Liveness](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Liveness.lean#L306-L586) connect run safety, the decline argument, freedom in a run, freedom of a stopped set and the empty stopped set. The domain is the formal protocol transition system. See Finding 3. |
| Are sufficient voters enough, and necessary? | [Complete](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Complete.lean#L417-L515) proves the forward theorem and all-voter corollary. [Insufficient](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Insufficient.lean#L76) gives the converse. The forward theorem takes finite agents, countable acts, `WF`, `Heads`, `HasDeliveries`, `Contracts`, `Firsts` and `Names`. An application of the result must supply these premises. |
| What is established about eventual consistency? | [Eventual](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Eventual.lean#L173-L210) proves eventual taking by each participant in a live run with no stopped agent and state reconstruction under permutations preserving the voter subsequence. This matches the two claims in §5. |
| How close is the result to the Calculus? | [OfCalculus](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/OfCalculus.lean#L117-L132) builds a system from Calculus acts and proves [reachability in both directions](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/OfCalculus.lean#L255-L346). [Check](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Check.lean#L461-L468) derives deliveries, stability of nonprimitive body tests and sufficiency from the ground check. `Rules` still supplies voter, initiator and local test data. `the_check` takes a proof of `PassCheck` and voter inclusion. |

The [subsequent Lean change at 8f25c6c](https://github.com/EShapiro2/Lean-Grassroots/blob/8f25c6ceb79b2f66d067f93d96f2eab464249e2e/Grassroots/IVMAT/OfCalculus.lean#L20-L52) gives irrelevant variables a fixed value so that one act has one representation, and [narrows the W5 premise](https://github.com/EShapiro2/Lean-Grassroots/blob/8f25c6ceb79b2f66d067f93d96f2eab464249e2e/Grassroots/IVMAT/Unwilling.lean#L18-L25) to ready acts in reachable states. This is the premise needed when showing that a commit is visible in the induced run. The protocol constructors in Finding 3 are unchanged.

I found no theorem in these modules proving that every output of the executable voter selector passes, deriving the full set of premises from the emitted tables, or verifying the §§8–9 dispatcher and composition. The next useful proof would show that generated tests and updates at each role agree with the Calculus on reachable stores. The following examples give concrete acceptance tests.

## Finding 1 — The agent commits although a derived condition fails

**High · Coordination · agent safety.** The small contract in [probes.py](probes.py) has one person. An act adds `ready`. The derived clause is `blocked ← ready`. The next act can add `flag` only if `¬blocked`. Both acts are guarded by Alice. She has undertaken the contract and requests both. No external algorithm, message race or voter optimisation is involved.

| Test after `p_1` has committed | Required | Observed |
| --- | --- | --- |
| `p_2` requires `¬blocked` | Refuse | `commits(e(alice, 3, 1), p_2(alice))` |
| Change only that test to `¬ready` | Refuse | `drops_refused(3, 0, p_2(alice))` |

[§3](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/cvgi.tex#L16-L26) preserves the derived clause. [The compiler](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/compiler/cvgi.glp#L198) recognises `is_derived`. [The table generator](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/platform/tables.glp.txt#L237-L249) falls through to the plain case and emits `lacks(blocked, [])`. [The agent](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/platform/agent.glp.txt#L171-L180) searches stored rows. The truth of `blocked` follows from the row for `ready` even though no `blocked` row exists. The second commit violates R1. The protocol proof assumes correct local tests.

**Correction and retest.** Evaluate a derived atom by its declared clause, with the required existential witnesses. Negate the result of that evaluation for a negative literal. Reject unsupported clauses during compilation until both signs work. Test both signs with and without a witness, including a witness with a local variable.

## Finding 2 — A ward executes a request made before it was eligible

**High · Coordination · agent safety.** The test runs two generated agents and forwards their network messages. Alice’s Willing starts the operated agent `z` before the transaction creating it commits. The operator submits exactly one request, just after `started`. No vote or decision is fabricated.

| Step | Observed at the two agents |
| --- | --- |
| 1 | Alice sends `started`. The operator requests `v_p_2(z)`. At this point `z` has the protocol undertaking and a maker, with an empty source store. |
| 2 | The ward records `wills(z, v_p_2(z))`, proposes `p_2(z)` and drops the proposal with a refusal. |
| 3 | The ward votes yes on Alice’s creation attempt. Alice commits it. The ward closes it, acquiring `ready` and the source undertaking. |
| 4 | The ward retracts its refusal, proposes again and records `commits(e(z, 2, 1), p_2(z))`. There has been no second request. |

The first error is at step 2. [§8](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation.tex#L19-L21) requires an ineligible request to be discarded. [§3’s presence test](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/cvgi.tex#L79-L82) requires a person or a source undertaking. [Starting an agent](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/cvgi.tex#L149) gives it only the protocol undertaking. Lean makes this distinction in [`Present`](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Protocol.lean#L93-L95) and [the Willing rules](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Protocol.lean#L112-L127). The code [sets a flag on `started`](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/platform/agent.glp.txt#L825), then [`may_will`](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/platform/agent.glp.txt#L838-L862) accepts an operated agent with the flag and no decline, without consulting the source store. At step 4 the condition holds, but the agent is acting on a will that it should never have retained.

**Correction and retest.** Keep protocol participation as its own test. For Willing, also require a person or a source `undertook(_)` in the local store. Apply this to requests and approvals. Replaying this trace should leave the ward idle after creation. A fresh request at that point should enable the act.

## Finding 3 — The Lean protocol admits different Will and undertaking steps

**Medium · Lean · correspondence of the transition systems.** [§2’s Will rule](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/digital-contracts.tex) restricts a volition to one of an act the agent guards. [§3](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/cvgi.tex#L142-L146) uses those rules for the protocol. [`Sys.Step.will`](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Contracts.lean#L141-L149) has this restriction. [`PStep.will` and `PStep.join`](https://github.com/EShapiro2/Lean-Grassroots/blob/e094d93942c19e126c99f55bdd1bc0aae036d419/Grassroots/IVMAT/Protocol.lean#L258-L264) differ in opposite directions.

* A person `x` can add a will for `.join y` from the initial state in Lean, even when `y ≠ x`. Only `y` guards that undertaking.
* Once `x` has joined, Lean precludes a second join. The [implied undertaking](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/1def6e5870853fc53a24ca614cf000b0e552451a/sections/01b-contract-object.tex#L46) and [R1–R4](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/1def6e5870853fc53a24ca614cf000b0e552451a/sections/01b-contract-object.tex#L68-L71) have no absence test. A person can will the undertaking afresh and take it again. The second act leaves the atom set unchanged but consumes the new will.

[IVMATReview.lean](IVMATReview.lean) checks these two facts about the constructors and the presence distinction in Finding 2. These examples concern the relation between two models. They do not refute any theorem proved about `PStep`.

**Correction and retest.** Define the eligible protocol volitions for each guard and use them in Will. Allow repeated undertaking as the paper does, or prove that erasing the extra steps preserves the induced sequence, fairness and the required existence of runs. A one-way inclusion cannot resolve both differences.

## Finding 4 — The state required to be ground contains a live writer

**Medium · IVMAT · §8 and Lemma 9.5.** [§8](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation.tex#L13-L15) puts the writer of the stream of own inputs inside the agent state and requires that state to be ground before reading. An open writable tail contains an unbound variable. Finishing every helper cannot ground it while leaving it available for future writes. [Lemma 9.5](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/sections/compilation-correct.tex#L58-L63) relies on eventual groundness to show that an input is read.

The [actual agent clauses](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/platform/agent.glp.txt#L1031-L1040) already give the intended separation. They carry `Own` separately and test `ground(S?)`. I suggest the following wording in §8 and using the same meaning of state in §9.

> The agent state includes a seed for the draws at random. The agent goal also has the writer of the stream of own inputs as a separate argument. The test that the agent state is ground applies to the data of the agent, excluding the stream arguments.

## Finding 5 — Links to different definitions and lemmas share PDF destinations

**Low · IVMAT · document navigation.** In the build of [the pinned manuscript](https://github.com/EShapiro2/IVMAT/blob/1b3d7198e4d68e3f34e68dc9557e4d73671740f1/main_UIVE.tex#L78), Definitions 2.1, 3.1, 4.1, 6.1, 7.1 and 9.1 all target `definition.1`. Lemmas 4.3 and 9.3 share `lemma.3`. The numbering looks right, but a link can lead to the wrong section.

**Correction tested.** In a scratch copy I added these lines just after `\begin{document}` and ran pdfLaTeX twice with the same bibliography. All 18 duplicate-destination warnings disappeared. The PDF remained 43 pages and the labels above had distinct section-qualified destinations.

```tex
\def\theHdefinition{\theHsection.\arabic{theorem}}
\def\theHlemma{\theHsection.\arabic{theorem}}
```

One wording suggestion for the abstract. “A guard of each act knows its other participants beforehand” leaves out the unguarded case and the exception for agents the act creates. I would use “We prove completeness when each guarded implication has a first proposer, a guard who can initiate the act and knows or can meet the other agents it needs, apart from those the act creates.”

## Reproduction and limits

**GLP.** I ran the [CVGI block of the test suite](https://github.com/EShapiro2/GLP/blob/601c606c8dcd474c8df379e98c293d15170657f9/test/run_all_tests.sh#L7574-L7603) in isolation at `601c606` with Dart 3.11.0. All 30 checks passed, including the generator comparisons, voter cases and 18 simulator runs. These are separate from the 30 manuscript revisions. The corresponding test and mapping sources are unchanged at `c1de40c`.

An earlier build issue is resolved. The [old script](https://github.com/EShapiro2/GLP/blob/601c606c8dcd474c8df379e98c293d15170657f9/programs/vglp/cva/platform/compile.sh#L10) failed with `Undefined procedure: tables/2`. [The revised script](https://github.com/EShapiro2/GLP/blob/c1de40c8b0fffc4a468cfdf2a7b94f1004de6c12/programs/vglp/cva/platform/compile.sh#L9-L24) passes the third argument and can print offers. I retested through that script at `c1de40c`. Both safety failures persisted.

With a writable GLP checkout at `c1de40c` and its `glp_runtime/bin/glpc` ready, run [probes.py](probes.py) from this review directory.

```sh
python3 probes.py /path/to/GLP --samples
```

This is a reproducer. Exit zero means it saw both failures and the expected control result. With `--samples`, it also requires six fault-free summaries for each of Friendship and Coins (two and three people, seeds 1–3, 35 requests). The harness reported 166 and 191 acts in total, respectively. The test goals use `send_to_user` for observation, which the REPL flags for certification. It can report suspension after printing the summaries. These observations concern finite traces. Certification, unbounded liveness, UI correctness and the accuracy of machine reports are outside the test.

**Lean.** From the Lean-Grassroots checkout, with the pinned toolchain and manifest, run [IVMATReview.lean](IVMATReview.lean) as follows. The module list comes from the imports of the check file.

```sh
review=/path/to/IVMATReview.lean
lake build $(awk '$1 == "import" {print $2}' "$review")
lake env lean "$review"
```

**Result.** I checked the 25 IVMAT modules at both `e094d93` and `8f25c6c` with Lean 4.37.1 and the pinned dependencies. In both runs the 15 project declarations selected in the file listed only `propext`, `Classical.choice` and `Quot.sound`. None listed `sorryAx`. The three additional propositions in the audit file compiled at both revisions. Their proofs concern the exact protocol constructors in Findings 2 and 3.

**Build detail.** The commands above give the standard reproduction path. On this machine repeated Lake warnings and traces exhausted the available temporary space during the build. I cleared intermediate files, compiled the remaining and affected modules directly with `lean -o` against their compiled dependencies, and ran the import and axiom checks on those outputs. Both checks succeeded with identical results. I did not obtain a clean uninterrupted Lake build or test the rest of the Lean repository.

**Disposition on 30 December 2026.** Findings 1–2 require changes to the generated program, 3 concerns Lean correspondence, and 4–5 concern the manuscript. Each is open for a project answer and subsequent verification against a versioned change. All proposed changes are confined to this audit.
