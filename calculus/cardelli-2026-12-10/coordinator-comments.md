# Comments of the coordinator on Luca Cardelli's mail of 2026-12-10 23:18 UTC

Written 2026-12-11 15:35 UTC by the coordinator of the project Grassroots Overview, at Udi's word (15:30 UTC: "can you prepare a parsed and decoded version of Luca's email, plus all your comments on it, a a pr to the audit repo?").

## What was read

1. The mail, in full: its text (`mail-text.txt`) and its four images (`image-1.png`, Syntax; `image-2.png`, Operational semantics; `image-3.png`, Two notes; `image-4.png`, Reductions).
2. The Calculus paper, in full, in the copy of 2026-12-08 at `coordination/legal-framework-2026-12-08/calculus/` of the project files, which its READING-ORDER.txt names as GCC commit 6ef316a.  The coordinator could not clone GCC.  Luca read the paper in Overleaf on or after 2026-12-01, and his section numbers (Friendship §2, Knowledge §3, Guardians §5) are not those of this copy.
3. Not read: the VMAT paper (the copy's `lewis2026volitional`), which is probably Luca's [11].  Nothing below is about it.

## What the mail is

Luca asked Claude to write the calculus in a notation he knows.  The result is Section 3 of the Calculus, the syntax and the operational semantics, as a grammar, six conditions W1 to W6 on a rule, and three inference rules, Will, Unwill and Act.  It does not cite the VMAT paper: the transition relation is defined by the three rules.

## Where it agrees with the paper

1. A rule `Q H ← B` is a volition-guarded implication `H ← B guarded by Q` (Definition Volition-guarded implication).
2. W1, `H` not empty: the same definition.
3. W2, the body has `x:s` for each head literal `x:¬s`: Section 3.1, "The body has a:s for each head literal ¬a:s."
4. W3 is Agent provenance and W4 is Volition, with the same graph (Definition Agent provenance, Volition).
5. W5, with no guard each agent has a head literal: Section 3.1, "In an implication with no guard each agent has a head literal."
6. The introductory rule is Definition Introductory implication.
7. A fact `a:φ` of a system is an atom of the local state of `a`; a system without its wills is a configuration (Definition Local state, configuration).
8. An instance `θ` that is injective on agents is a proper ground instance (Definition Ground instance, participants, act).
9. `S ⊨ θB` is "the body holds", `S ⋉ θH` is "each literal of the head changes c", and `S ⊕ θH` is "the head produces" (Definition Induced transactions).
10. An intention `⟨A ⊢ η⟩` is a class of the equivalence of Definition Operational semantics: the transactions with the same participants and the same head.
11. A will `a ▷ ι` is in the volitional state of `a`, as Section 5 recalls it: "the acts it is willing to take".
12. His remark on Unfriend, that the instance guarded by `a` and the instance guarded by `b` have one intention, holds in the paper: the two transactions have the same participants and the same head.
13. His rejected rule, Acquaint with no guard, fails Volition in the paper as it fails W4.

## Where it differs from the paper

1. Act removes the will of every agent for the intention.  The paper's appendix recalls that the transition "removes its class from the volitional state of each guard".
2. Will lets any agent of `A` will the intention, a guard or not.  The copy does not say who may be willing; this is the VMAT paper's, not read.
3. `θ` is injective on the agents `A(C)` of the rule.  The paper's proper ground instance has no two variables over agents with the same value, the agents of the rule or not.
4. W1 also forbids `x:s` and `x:¬s` together in a head.  The copy does not state this.
5. W6, range restriction, is not the paper's condition.  The paper has the initiator (Definition Initiator) and proper computable atoms.
6. In Ward acquaint he writes a new variable `z` for the anonymous variable in an atom that is not negated, and says that the paper writes `has_guardian(_)`.  The copy allows the anonymous variable only in the atoms of negated literals of the body, as the last argument of an atom of a functional predicate, and has no implication of Guardians.
7. Runs and liveness are defined in the mail.  The paper takes them from the VMAT paper.  Not compared.

## What the mail does not have

1. Of Section 3: types; constants that are numbers and strings; the anonymous variable; primitive and computable predicates; reflexive, persistent and functional predicates; the time and the place of an agent; the initiator; the answer type of a head variable of a guarded implication.
2. Section 2, the grassroots language, and the two maps between a contract and its implications.
3. Section 4, the operations and inheritance.
4. Section 5, the grassroots theorem and the proposition No privileged agent.
5. Section 6, the implementation.

## On his three claims

He writes: "No distributed state, no atomic transaction, no equivalence classes".  Each fact of a system has its agent, so a system is a configuration written as one set.  Act changes facts of several agents in one step, which is the atomic transaction.  An intention is the equivalence class.  He says so himself: "of course all that is required for a sound distributed implementation of the rules".

## Not checked

1. The child-safe social network of his [11] §2.2.
2. His Deliver and his Friendship against the contracts in the repository; they agree with the two implications as the copy prints them.
