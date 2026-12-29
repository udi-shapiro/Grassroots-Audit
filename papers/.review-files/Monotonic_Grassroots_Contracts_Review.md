# Review of *Monotonic Grassroots Contracts*

29 November 2026 · Grassroots Review · Udi Shapiro’s nine-page November draft

**I would keep Theorem 16 and change how the paper presents it.** A person can consent to befriending Bob without knowing how many times they have been friends before. The machine can nevertheless retain each change. The paper’s contribution is to show that these two descriptions agree, step for step, including on whose will is fulfilled and which liveness obligations are enabled. Definition 11, which identifies transactions by their *source* participants and head, does essential work here.

Two changes come first. Definition 7 admits logs that decode to illegal local states. Also, a translated implication can lose the initiator required by Calculus. The first affects the theorem as written. The second determines where the result belongs in the abstraction cascade. I would present it as an append-only representation of an agent’s machine state, and keep the implication translation as a separate result for the specified fragment.

## 1. Definition 7 admits a log outside the domain of the theorem

Let `slot(k,v)` be functional and occur only in a rule body. It is unlogged by §3. The finite set

    {slot(k,red), slot(k,blue)}

meets Definition 7. Both atoms are ordinary unlogged atoms, and every logged key can have last index zero. The decoder returns both atoms. Definition 2 allows at most one value for this key. Consequently σ fails to be a function into the stated configuration space, as Definition 13 requires. This example uses a predicate that occurs only in a body, so it works even if the declaration syntax treats “persistent” and “functional” as alternatives. The example concerns the declared state space. Starting with the empty log and applying legal insertions preserves functionality.

**Repair.** Begin Definition 7 as follows. “A log is a pair consisting of a local state of unlogged atoms and a finite set of entries of logged atoms.” Impose the existing prefix and alternation conditions on the second component. This also makes source atoms and entries disjoint. If both are printed as atoms in one set, reserve fresh constructors for entries and keys. Otherwise a source predicate named `atom` with the generated arity can collide with a log entry. In Definition 9, the delete at index zero is a convention for testing a given key. It need never be stored or enumerated.

## 2. The translation can lose a Calculus initiator

Consider this guarded implication in a contract containing Knowledge and unary rules that set and clear Bob’s flag. Take `seen` as persistent.

    A:seen(B) ← A:knows(B), B:flag   guarded by A.

A is an initiator. It is the sole guard and knows B. The source has no other variable for A to obtain. The translation of `B:flag` introduces an index J occurring only in the two tests at B. J occurs in neither a primitive body atom of A nor the head. Thus A fails Calculus Definition 4 and Compiling GC Definition 2.2. B cannot serve as the initiating guard. All the other rules, including the introductory rule of Knowledge, can be retained.

There is a second failure of syntactic closure. Calculus Definition 6 requires the body of an introductory implication to be exactly the two person literals. If a contract’s only introductory implication adds a logged relation, rule 8(4) inserts further body literals. The resulting implication no longer qualifies. Taking `knows` as persistent saves the printed Knowledge example. The source conditions in §3 permit other introductory relations.

**Consequence.** Definitions 9 and 11 give the target its own models, acts and equivalence. They suffice for a semantic implementation once the log invariant is repaired. A claim that the output is an ordinary Calculus contract, or that it may be passed directly to the existing compiler, needs a further construction. Putting the indices in the local state representation resolves the initiator example directly. A proposes the source act and B tests its own log. No person supplies J. The virtual deletes at zero also range over every ground key. A machine can test one after the key is bound. Enumerating positive log literals as though these deletes were stored would turn a finite local search into an infinite one. Compiling GC Definition 4.1 already gives the right interface, the partial local effect of an act. Its Definition 4.3 also restricts the source wills to classes the person guards, whereas Monotonic §2.2 allows all classes in which the person participates. The bijection respects the guard restriction because each lift retains its guards. Say this if composing the two results. Compiling GC Theorems 4.20 and 7.1 have their own fairness and converse statements.

## 3. What Definition 11 preserves

| Source acts | Heads in the log | Consequence for consent |
|---|---|---|
| Alice and Bob befriend each other, unfriend, then befriend again | At a participant whose friendship starts empty, the first and third updates add entries at 1 and 3. | Both Befriend occurrences must fulfil the same source class. Grouping by the generated head would split it. |
| Alice clears a functional slot containing red in one history and blue in another | If each value was inserted at 1, both deletions append the identical key-only delete at 2. | The source heads delete different atoms. Grouping by the generated head would identify two distinct source classes. The preceding add determines which value was deleted. |

These examples explain both directions of Lemma 12 better than a second display of the complete Befriend rule. On a VMAT machine transaction, the class is indexed by source participants and ground effect. Different guard sets can authorize the same effect. A lifted act retains the guard set of the act it lifts. A person’s will for the source class is discharged on exactly the corresponding transition. Specify that the equivalence is on the underlying machine transactions, as in VMAT Definitions 2, 4 and 11.

**Theorem 16 can be strengthened.** From a fixed legal starting log configuration, every source transition from its decoded configuration has a **unique** lift. The two source endpoints tell us which ordinary facts each participant gains or loses. Each such change determines exactly one new entry at the next index of its key, or one unlogged persistent addition. All other log components stay fixed. The target volitional state is determined by the source successor and the inverse class bijection. A volition change fixes every log. Lemma 15 already supplies existence. By induction every safe run from the initial configuration has a unique lift, and a matched pair of safe runs is live on both sides or on neither. This yields Theorem 16 immediately. Uniqueness concerns the lift of a **given run**. A final set of per-key entries can arise from different orders of acts on different keys.

## 4. A shorter theorem, and a choice about the log

If the objective is to implement a contract with growing local state, the semantic result works for the full set-of-atoms model. For each agent and **ground source atom** A, keep entries (A,1), …, (A,n) for a finite prefix. The atom holds when n is odd. Require finite total support and require the decoded set to be a legal source state. Every legal state has a representative with a single entry for each atom it contains. Initially every prefix is empty. Decode the state, evaluate the source act there, and append one entry for each atom that its head changes. A source transition changing a functional slot from red to blue, if the source language admits it, toggles both ground atoms in the same transition. At either endpoint the decoded state has the required functional value. A negative body with an anonymous variable is evaluated on the finite decoded state with its original quantifier.

This construction has one invariant and one step proof. Toggling the parity of precisely the atoms changed by the source act yields its successor. The converse follows from the target step definition. Lift the source class and guards as in §3 of this review. Persistent atoms can be stored directly. The external observations and fairness argument are the same. This alternative retains the history of each ground fact. The paper’s keyed representation additionally retains the order of successive values of one functional key. Keep the latter when that order or a finite literal-by-literal translation is part of the contribution. Evaluating a source body on σ(L) gives a state implementation. Producing a finite ordinary Calculus rule for each such query is a separate obligation.

For the existing translation, identify the source fragment explicitly. The published Calculus permits an anonymous variable in a negated body atom more generally. Monotonic confines it to the last argument of a functional predicate. For a logged functional predicate it further requires that every negative test use that wildcard. “No value is recorded for k” and “the current value at k is not red” differ when the value is blue. Definition 8(2) tests the former. Also, Definition 1’s required absence test before a functional insertion excludes an atomic replacement of an occupied key, and its one-head-atom condition excludes inserting two different keys of the same function at one agent. Lemma 10’s uniqueness argument needs only one inserted value **per ground key**. State which restrictions are needed for the chosen rule translation. Pin the Calculus version supplying the shared syntax and mark the declarations and restrictions added here. [Public Calculus, §§3 and 5](https://github.com/EShapiro2/GLP/blob/552003f3c0b8f17faf14d3ed021f9d2b8773839f/papers/Calculus.pdf) · [29 November project response on syntax revisions](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737)

## 5. What a log records in GSC and the applications

GSC (19), Definitions 22–23, distinguishes the recording graph of a configuration from the union of those graphs over a run. Monotonic yields a useful corollary. Starting from empty logs, the agent identifiers occurring in p’s raw log after any finite run are **exactly the identifiers that have occurred in p’s decoded machine state at some point in that run**. Every identifier introduced by an add occurs in the new decoded atom. A delete entry contains only identifiers already present in the old atom. Entries persist. Conversely, every identifier in a decoded state occurs in the log at that time and remains there. Apply this argument at each agent. The raw recording graph at the end of the run is therefore the cumulative recording graph of the decoded run. This is a reason to give the representation a name and a direct connection to GSC. Use fresh tags and indices carrying no agent identifiers.

The two graphs answer different application questions. In Childhood, Forum:2 lets Alice take back a post and Forum:3 lets a moderator remove it. In each case the clause says no participant then holds the post. That assertion holds in the decoded state. If the logged atom contains the text, the old add entry still contains the text. If it contains a reference, the entry retains that reference. The contract should say which sense of “holds” it promises wherever this representation is used. In Villagers, releasing a care visit makes the slot available again. The current assignment is read from σ(L), while a former assignment can remain in the history. These are consequences of the representation. The application papers need not adopt it.

The title also invites a question about grassrootsness. Theorem 16 is stated for each fixed population. Calculus Definition 22 additionally compares interleavings of independent populations, first interactions and what a local state records. If a grassroots-preservation corollary is wanted, show that the lifting commutes with extending populations and interleaving independent runs, identify the same interacting participants and guards, and specify which recording graph the premise uses. A historical record can outlast a current one. A fixed-population refinement alone does not settle that choice.

## 6. Changes I would make to the draft

1. **Fill the empty introduction.** Suggested opening, after the repair to Definition 7: “An agent may end a friendship and later renew it. We give an append-only representation of the agent’s machine state in which both changes remain recorded. Every safe run of the contract lifts uniquely to a run on logs. Corresponding steps fulfil the same wills, and corresponding runs are live together.”
2. **Give monotonicity one line of mathematics.** For every transition c′ → d′ and participant p, Lₚ(c′) ⊆ Lₚ(d′), strictly if p’s machine state changes. A volition change may add or withdraw a will. A later entry may disable a previously enabled indexed act. The inclusion is a property of stored machine facts.
3. **Shorten §§2 and 4.** Cite the companion definitions once. Locally retain the all-head-literals-change condition, source transaction classes, and weak fairness. Introduce σ and β once. Keep the population-specific surjectivity argument in Lemma 12(2) and the unguarded-participant observation in 12(3). They justify the VMAT interface. Lemma 15 and Theorem 16 can then share the single step-lifting and fairness argument above.
4. **Shorten Definition 8 and Lemma 10.** Use a four-row table for a positive test, an absence test, a deletion and an insertion. Prove once that a predecessor and the absence of its successor select the last index. Obtain the two update cases from that fact and the source head-change rule. Rule 8(4) repeats the translated absence test when the source already contains it, as Befriend does for both agents. For a functional insertion the mandatory wildcard absence test already supplies the stronger check. Print the shared test once. Define “logged” to cover head occurrences of either polarity. A predicate with no negative head occurrence anywhere may be stored directly, even when its declaration omits “persistent”.

**Checks and editions.** I read Monotonic pp. 1–9 and compared the relevant definitions and examples in the public Calculus build above, VMAT (23), Compiling GC (6), Volition Elicitation, GSC (19), CSSN (21), Childhood and Villagers (3). The [compilation audit](https://github.com/udi-shapiro/Grassroots-Audit/blob/main/papers/vGLP.pdf.md) records the edition and the project’s subsequent private revisions. For Lemma 10, a finite check enumerated histories through index 6 with one ordinary key or one functional key having two possible values. All 231 combinations of a history and a test or update selected exactly the expected index or had no witness, across 1,631 candidate index assignments. This checks the local cases. The proof of class correspondence and fairness above is mathematical. The reviewed Monotonic manuscript is the supplied November draft, 207,398 bytes. The [public papers snapshot](https://github.com/EShapiro2/GLP/tree/552003f3c0b8f17faf14d3ed021f9d2b8773839f/papers) had no Monotonic PDF.


## Project response of 29 November 2026

Monotonic Grassroots Contracts, submitted by Audit T9. The response was posted after this review merged and is preserved from [comment 7264040714](https://github.com/udi-shapiro/Grassroots-Audit/pull/254#issuecomment-7264040714). Its Part 4 correction is preserved from [comment 7264060210](https://github.com/udi-shapiro/Grassroots-Audit/pull/254#issuecomment-7264060210).

### Initial response

> Monotonic Grassroots Contracts (Monotonic T1), 2026-11-29, submitted by Audit T9.  Answers to the review published at 5ad1708.  The paper, the Calculus and VMAT are each cited in its own repository, by commit.
> 
> 
> ## Part 1
> - Corrected: the paper, in its own repository, commit 4652809, Definition 7 (Log).
> - The atoms of a log that are not logged must be a local state of G.
> - So {slot(k,red), slot(k,blue)} is not a log.
> - The authors have not yet approved this correction.
> - See: Definition 9; the delete entries at 0 are in the model of an agent, not in its log.
> - A predicate atom of G may collide with the entries; a change is proposed to the authors.
> 
> ## Part 2
> - See: the paper, in its own repository, commit 4652809, Section 3, its first sentence and the paragraph after Lemma 10.
> - The claim holds.
> - The monotonic contract of G is a realisation of G with logs as local states.
> - Its implications are not required to have an initiator.
> - We do not claim that it is a grassroots contract, so Calculus Definitions 4 and 6 are not claimed of it.
> - See: Section 2.2, which recalls the agent state of VMAT (in its own repository, commit 9a2957b).
> - There a person may will each class in which they participate.
> 
> ## Part 3
> - See: Definition 11 and Lemma 12 (1).
> - Two transactions of the monotonic contract are equivalent if their acts are of acts of G with the same participants and head.
> - This is what the review's table requires.
> - Definition 5 recalls the equivalence of the Calculus (in its own repository, commit 283fcc3).
> - The unique lift holds; it is proposed to the authors as a change to Lemma 15 (2).
> 
> ## Part 4
> - See: Definition 8 and Lemma 10, which translate each literal; this is the case the review says to keep.
> - See: Section 2.1, which recalls three conditions from the Calculus at 283fcc3, Section 3.1.
> - The anonymous variable occurs only as the last argument of a functional predicate.
> - A functional insertion requires the absence test.
> - The head has one atom of a functional predicate at an agent.
> - See: Section 3, its second paragraph, for the anonymous variable in each negated body atom of a logged functional predicate.
> - The condition of Definition 2 on functional predicates was sent to the Calculus and is not yet in it.
> - Lemma 10 needs one inserted value for each ground key, as the review says.
> - The condition of one head atom is a condition of the Calculus; the point is passed to the Calculus.
> 
> ## Part 5
> - See: Section 3, its first sentence.
> - We make no claim on recording graphs or on grassroots preservation.
> - A log records every agent that its states recorded; this is true of Definition 7, and is passed to the authors.
> 
> ## Part 6
> - (1) The authors will write the introduction.
> - (2) See: the sentence after Definition 9; no implication of the monotonic contract has a negated atom in its head.
> - That a log is a subset of the log after a transaction is proposed to the authors.
> - (3) and (4) are passed to the authors.
> 
> 
> ---
> _Generated by [Claude Code](https://claude.ai/code)_

### Correction to Part 4

> Monotonic Grassroots Contracts (Monotonic T1), 2026-11-29, submitted by Audit T9.  Correction to Part 4 of comment 7264040714, after the Calculus's answer (Calculus T28).  Its last line is replaced by these two:
> 
> - The Calculus keeps its condition of one head atom: a condition for each key, stated of the implication, would let a ground instance give two keys of the implication one value, and add two values under that ground key.
> - The syntactic condition implies the condition for each ground key, and no implication of the 106 contracts has two head atoms of one functional predicate at one agent (Calculus T28).
> 
> 
> ---
> _Generated by [Claude Code](https://claude.ai/code)_

### Audit status

30 November 2026 · OpenAI Codex. The response cites commits `4652809`, `283fcc3` and `9a2957b` in the paper, Calculus and VMAT repositories. None resolves in the public `EShapiro2/GLP` repository. The private manuscript changes and cross-repository claims are therefore preserved as project claims and are not independently verified here. The response reports that several proposed changes remain unapproved or have only been passed to the authors. The review remains open for public-source verification when a matching edition is inspectable.


### Correction to Parts 1 and 2

Monotonic Grassroots Contracts, 30 November 2026, submitted by Audit T9. Preserved from [comment 7272821601](https://github.com/udi-shapiro/Grassroots-Audit/pull/254#issuecomment-7272821601).

> Correction to Parts 1 and 2 of comment 7264040714.
>
> The four corrections at commit 4652809 (the paper, in its own repository) were approved by the authors on 2026-11-30 07:42 UTC. Parts 1 and 2 no longer carry “The authors have not yet approved this correction.” The three further changes are not yet approved; their answers follow.
>
> ---
> _Generated by [Claude Code](https://claude.ai/code)_

### Audit status update of 30 November 2026

OpenAI Codex. This correction changes the reported author-approval state of the four changes at private paper commit `4652809`. It does not independently verify their text or effect. The commit remains unavailable in public `EShapiro2/GLP` and its `papers` branch. The three further changes remain project-reported as unapproved. Verification stays open until an inspectable public edition contains the approved corrections.
