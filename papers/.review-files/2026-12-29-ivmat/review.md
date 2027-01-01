# IVMAT review of the 29 December 2026 revision

*Implementing Grassroots Contracts with Volition-Guarded Two-Phase Commit*

| Review record | Version |
| --- | --- |
| Project and auditor | IVMAT · OpenAI Codex (GPT-6) · 2026-12-29 |
| Manuscript | [IVMAT at 4063aa2](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/main_UIVE.tex), abstract, §§1–9, figures and Appendix A |
| Companion definitions | [Calculus at cf6c870](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/cf6c870a5993685e2f9f6a16b16d91d0875a8dd3/sections/01b-contract-object.tex) and [vGLP at 86764f3](https://github.com/EShapiro2/vGLP-Compiling-it-to-sGLP-dGLP-and-fGLP/blob/86764f3cb394022052e729c26d001bb238f91c9d/sections/vglp.tex) |
| Publication check | [GLP papers at d4f2264](https://github.com/EShapiro2/GLP/tree/d4f22642a5eebbc0d139675cf7415869b6bacd5a/papers) and [catalogue at b20a023](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/servers/peoplesweb/tools/papers.py) |

IVMAT is in preparation. This review uses the manuscript source. Its links and those to companion manuscripts may require access. The finding numbers below are local to this review.

## Verdict

**Keep the protocol and the revised liveness argument. The compilation theorem still needs work.** The main contribution is the criterion for when a participant can safely be left out of a vote, together with a way to prove it from the contracts. The important case is a recipient whose state matters. The payer's own record can establish that the payee accepts the payment. That explains why the payee can be left off the critical path.

The revision separates three questions well. Section 4 asks whether committing on the voters' evidence is sound. Section 5 asks what a recipient may learn later and in what order. Section 6 asks how to certify the choice of voters. The gap in §§7–9 is whether the proposed agent can actually perform the stipulated work in vGLP. I would settle findings 1–3 before claiming that result. Findings 4–5 have local repairs.

## What I rechecked in the protocol

- **[Safety, Definitions 4.1–4.2 and Proposition 4.7](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi-correct.tex#L13).** A commit takes effect for everyone at Decide. A voter with a transaction still due cannot expose a fresh abstract will for its volition. At Close, even a voter who does not guard this act must clear the corresponding willingness. This matters for the two directions of ending a friendship. The revised rule handles it. Deliberately omitting that clearing step in the small model makes the abstract will reappear.
- **[Termination and liveness, Lemmas 4.9–4.13 and Proposition 4.14](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi-correct.tex#L133).** Induction on the finitely many older proposals bounds retries. A voter cannot defeat the fairness premise by alternating between willing and unwilling because its three votes on the attempt form one class. Once an act stays enabled, a fixed delivery witnessing each positive primitive test suffices. The stronger restriction on derived and computable tests in Definition 4.4 is used here. Retain it.
- **[Alternating withdrawals](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi-correct.tex#L227).** If Alice and Bob can each end the friendship, their acts have the same volition and different guards. Bob can will his act before Alice withdraws, and conversely. Each abort releases the withdrawing proposer. Throughout the cycle *some* act is enabled, but neither *fixed act* is continuously enabled. This schedule satisfies the distinction made by Definition 2.2. It gives no counterexample to Corollary 4.16. A two-sentence example here would prevent readers from expecting fairness per volition.
- **[Completeness and necessity, Proposition 4.17 and Theorem 4.18](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi-correct.tex#L272).** Completeness preserves the ordered acts. A person's will can enter the constructed run later. The first proposer assumption is doing real work in starting a round. The necessity argument can replay a finite prefix of ready acts before committing the offending one. It need not assume correctness of the implementation on arbitrary prefixes.
- **[Eventual consistency, Proposition 5.1](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/eventual-consistency.tex#L32).** The permutation argument works for applying the effects at one agent while retaining its voter order. Moving a credit later can make an earlier test of that credit fail on replay. Say explicitly that the claim concerns the resulting state only. Keep the occurrence identifier when two commits instantiate the same ground act.
- **[The ground check, Proposition 6.6 and Appendix A](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/proofs.tex#L15).** The positive test follows the implication from the voter's fact to the recipient's. The negative test needs the reverse implication and contraposition. The exclusion of implicit facts as the starting point of a direct edge and the restrictions on counted atoms matter to this argument. The issue in finding 4 concerns how voter sets are chosen.

### The latest change to Theorem 9.6(2)

The [revised approval premise](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation-correct.tex#L101) is justified in the Vote case. Bob may have an open question, independently request the same act, vote yes, and see the attempt committed. A response to the old question is then unnecessary. Conversely, in the proof's remaining case Bob's vote unwilling stays enabled. A commit would have required his yes and disabled further voting on this attempt. A decision in this case must therefore be an abort, and Close disposes of the pending vote. Keep the weaker premise. It applies to questions about attempts. The separate meeting question in finding 5 has no such attempt.

## Finding 1 — A finite set of enabled acts need not be computable

**High** · [§8, Own acts](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation.tex#L34) · [Lemma 9.5](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation-correct.tex#L55) · [Calculus W7](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/cf6c870a5993685e2f9f6a16b16d91d0875a8dd3/sections/01b-contract-object.tex#L28) and [Truth](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/cf6c870a5993685e2f9f6a16b16d91d0875a8dd3/sections/01b-contract-object.tex#L61)

W7 lets a functional computable predicate supply its final argument. Truth gives a decision procedure on a *ground atom* and uniqueness of the output when it exists. Before reading an input, the scheduler needs to know which acts it can put up, including when there are none.

Fix an arbitrary machine M. Declare a functional predicate `firstHalt(t)` true exactly when M on blank input first halts at step t. This is a terminating test on every supplied natural number t. At most one t passes. Consider a one-person contract with ordinary primitive `done` and the unguarded implication

> x adds `done` if x is a person, x lacks `done`, and `firstHalt(t)` holds at x.

W5 is met by the absence test. W7 supplies t. After the protocol and source undertakings, with no other work pending and `done` absent, [Propose for an unguarded act](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi.tex#L93) tests that body. There are zero or one such proposals. A uniform terminating procedure that produces the complete set would decide whether M halts. Ground readiness remains decidable throughout. The obstacle is finding the bindings.

**Repair.** Require a terminating procedure producing the value or reporting absence for every functional call used to supply a variable. State the requirement at the Calculus–compiler boundary and prove finite effective generation in dependency order. Predicates used only as tests can keep their present definition. A different scheduler could search incrementally, but would need a new fairness argument.

## Finding 2 — The machine report has no corresponding autonomous transition

**High** · [Definitions 7.4–7.5](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/vglp.tex#L23) · [§8, Approvals and Facts that a machine finds](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation.tex#L21) · [vGLP, Volitional Soundness](https://github.com/EShapiro2/vGLP-Compiling-it-to-sGLP-dGLP-and-fGLP/blob/86764f3cb394022052e729c26d001bb238f91c9d/sections/vglp.tex#L67)

Section 8 gives a clock report to a third volitional procedure and lets the machine supply the answer. Both §7 and the current vGLP paper require a volitional answer to be willed by the person. Consider a clock tick when the person wills no answer. An ordinary Reduce cannot reduce that question, and the machine cannot take the guarded Answer on its own. The hypothesis that the machine eventually finds an act restricts runs. It supplies no transition producing the report.

**Repair.** Give reports a separate machine input stream with an explicit producer or environment transition. State its admissible contents and progress assumption, and show in §9 that receiving a report by itself preserves the induced protocol state. If a realisation supplies a corresponding volition change, define that construction and show whose volition the change represents.

Keep the related case of prior consent distinct. An ordinary procedure can derive an internal approval from a recorded authorisation. Specify which earlier act grants that authority and what ends it. A fact added only at booking and required at cancellation can also simply establish that the booking exists. Those two syntactic properties alone do not tell the compiler that the guest authorised cancellation.

## Finding 3 — The proof assumes the dispatch operation it needs to implement

**High, proof gap** · [Definition 7.3](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/vglp.tex#L19) · [§8, The agent goal](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation.tex#L13) · [Lemmas 9.3–9.5 and Theorem 9.6](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation-correct.tex#L36)

Even with effective generators, §8 describes an algorithm at a higher level than the single clause reduction used in §9. A dispatch can search the state, choose the longest waiting class, compute changes and continue through arbitrarily many missed minutes. A finite batch for each report gives a termination measure. It does not yet give a vGLP clause whose one reduction performs that batch. Lemma 9.3 appeals back to the description for this very step. Lemma 9.5 also needs the next read to occur after the internal work.

**Repair.** Give a clause scheme or a separate refinement lemma. A direct construction would keep the input and old state while helper goals perform the finite search, then publish one act and its outgoing messages together. Intermediate reductions preserve τ. Iterate with a decreasing count of unprocessed facts in a report. Show that no other input is dispatched midway, that helper reductions finish in correct runs, and that the stream writers satisfy the single-reader/single-writer conditions. Show how the oldest class is selected without relying on a probabilistic fairness assumption.

This preserves the useful proof about the abstract dispatcher. If the paper ends there, state Theorem 9.6 for that dispatcher and identify its realisation in vGLP as the remaining step. Corollary 9.7 then has the same scope.

## Finding 4 — The ground procedure can assign two voter sets to one implication

**Medium** · [Definition 3.4](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi.tex#L51) · [§6, Finding the voters and The check on the implications](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/check.tex#L82)

Take the payment example with two voucher tags, red and blue. Keep the opening that establishes the recipient's prerequisites. Add a local act at the payee, which votes on it, requiring the absence of a red credit from any payer. No act tests for the absence of a blue credit. Give the payment a single implication with a tag variable.

The third step of the ground procedure promotes the payee on red payments. Blue payments have different volitions and can still pass with the payer alone. The resulting ground choices meet the check, but Definition 3.4 assigns voter roles once per implication. Closure under equal volitions alone does not impose that uniformity.

**Repair.** Start with voter roles per implication. When a role is promoted, propagate it to every instance, close again under shared volitions and recompute deliveries. Repeat to a fixed point. For the symbolic version, overapproximate possible matches, including permitted identifications of roles and the resulting normalised heads. If the ground procedure is only explanatory, label it a relaxation and state how the symbolic procedure enforces uniformity. In this example a uniform rule uses both voters. Splitting the two tags into separate implications allows the cheaper blue case.

## Finding 5 — A late approval can send a second greeting

**Medium** · [§8, Meetings](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation.tex#L26) · [Definition 9.2](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation-correct.tex#L19) · [Theorem 9.6, greeting cases](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation-correct.tex#L79)

Both persons have undertaken the protocol. Let q send x a greeting. The following order is possible.

1. x receives it and asks for approval.
2. Before answering, x independently requests a meeting with q. The agent sends its greeting.
3. q receives that greeting and records having met x.
4. x answers the outstanding question affirmatively. The approval branch sends another greeting.

The proof says q has yet to record x when x sends. This fails at step 4. The corresponding pair is already absent by Definition 9.2. The duplicate can leave τ unchanged, so this refutes that proof step without establishing an unsafe source run.

**Repair.** Share the same send-once test between both branches, recheck it at dispatch and retire stale questions. Also specify what happens to a greeting read before the receiver undertakes the protocol. If discarded, q can undertake later and send its own greeting. Both wills for q to record x then exist under Definition 9.2, but q lacks the receipt needed to offer Meet. Retain early greetings and process them on undertaking, or ensure the handshake starts after both undertakings. The early-arrival issue depends on that choice.

## Three wording changes

1. **[Abstract](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/main_UIVE.tex) and [Definition 4.12](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/cvgi-correct.tex#L200).** State the progress claim for correct runs and acts free in the run. A stopped voter, an indefinitely due transaction and an indirect dependency all matter. The final compilation sentence should carry the fresh-creation hypothesis of Theorem 9.6(1). The stronger liveness conclusion also requires the machine discovery hypothesis and, for every attempt approval question, an answer or a decision of that attempt.
2. **[Table 1](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/introduction.tex#L27).** For 2PC, use “A resource manager may abort before preparing if it cannot perform its part.” Failure to write the log is one example. See [Gray and Lamport, §§2–3](https://lamport.azurewebsites.net/video/consensus-on-transaction-commit.pdf). For VG2PC, use “A guarding proposer that remains unwilling cannot commit. Another guard that voted yes stays bound until it closes the attempt.” Withdrawal permits abort, and renewed willingness before Decide can still permit commit. The successful-attempt saving of two messages per recipient checks out.
3. **[Cancellation in the Befriend example](https://github.com/EShapiro2/IVMAT/blob/4063aa29150c0307b6e47a782a0310a1abe6d700/sections/compilation.tex#L39).** Identify the ordering in which Bob drops his answer. If he handles it while the attempt is still in his record, he can become willing before the abort is processed at his agent. A later abort can leave that will in force. This is a useful illustration of the paper's opening distinction between a will and an attempt.

## Evidence and limits

The manuscript built locally to 39 pages with no unresolved citations or cross-references. Run the [independent checks](checks.py) from the audit repository root with Python 3 and assertions enabled.

```sh
python3 papers/.review-files/2026-12-29-ivmat/checks.py
```

The shared-volition projection explores 22 states and 50 edges. Its negative control catches a missing cleanup. The other checks cover alternating guards, the three arrival orders when a particular negative vote decides the abort, two payment tags, both greeting schedules and all 12 permutations preserving a pair of voter operations. These are selected rule models. The computability argument is mathematical. This review makes no claim of exhaustive model checking, executable compiler conformance or verification of the companion papers as a whole.

All five findings await a project response and independent verification against a subsequent revision.
