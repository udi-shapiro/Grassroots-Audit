# Contract scope and the limits of a subcontract

**Mathematics review · 20 December 2026 · Maths #40, file 73**

**Decision.** Adopt the new scope rule. Keep the migration on hold until the rules for changing a supercontract's facts, enforcing a party's commitments and acting for a ward pass the three examples below. All three use ordinary finite sets of literals. None depends on the implementation of numbers of notes, roles or bulk deletion.

I compared all 26 items in the [submitted text](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/08bf8d3339fdc72f11261b69c9b2e1307a5c9fb9/docs/marked-changes-73-2026-12-19.md) with the [reworded text](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/c93d4e909ad860bae0761a912ffdbdfe94265b78/docs/marked-changes-73-2026-12-19.md). The attachment matches the first. The changes to items 2, 13 and 14 leave the formal rules intact. I used decisions 215, 223–225 and 285–286, [file 72](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/c93d4e909ad860bae0761a912ffdbdfe94265b78/docs/marked-changes-72-2026-12-19.md), the [Calculus sources](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/c93d4e909ad860bae0761a912ffdbdfe94265b78/sections), [Digital](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/54362e314c0589be018bc3b29592c4cfc0e4b2ff/main.tex) and [GLP spheres](https://github.com/EShapiro2/GLP/tree/bd2b23696f99505c14280e138a56ad680c0501df/calculus). File 73 is a proposal. The examples concern what its rules permit. They make no claim of an exploit in a deployed application.

**Update for [the 23-item revision at 119c17b](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/119c17b3ef23de0d857f1c2cb5eff96aed5dea5e/docs/marked-changes-73-2026-12-19.md).** C1, R3 and the scope rule are unchanged in substance. Tests 1 and 2 still apply. Test 3 against the original draft is now blocked. The new rule still admits a person unconnected to the ward as a replacement guard, as shown in test 4. The objection to lifting a declared guardianship is retired. Item numbers below refer to the submitted 26-item text except where the revision is named.

## What to keep

When H inherits from G, an act copied into H uses H's copy of a locally declared predicate. When H is a subcontract of G, a reference to G's predicate uses G's facts. This gives a concrete test for each first line. Should a friendship, an authority, or a balance acquired in one contract be usable in the other? If so, identify the contract that owns it and preserve that reference. Copying a definition alone gives a new relationship or balance.

This also separates two questions the revision still treats together. **Which act permits this change? Which undertakings restrict the agent who makes it?** An act may have its own name and several underlying permissions. An origin used to identify a citation cannot by itself answer both questions.

## Tests before adoption

From this report’s directory run `python3 scope_checks.py` with the [companion checker](scope_checks.py). I ran the four original variants and the new ward test. The checker evaluates the indicated finite fragment with explicit checks for deletion, guard subjects, variable provenance, the initiator and connected components. Typing, predicate ownership and the C1 witnesses are specified here. It does not implement a general parser or check the whole theorem.

For tests 1–3 take three distinct persons x, y and z. Root G has the ordinary introductory Acquaint, a one-time Issue for x that adds a ticket and an issued flag, and Pay. G owns the acquaintance, ticket, issued and credit facts. All predicates here are ordinary primitive predicates. Each person first undertakes G and the indicated subcontracts. Let x get acquainted with y and z and issue one ticket. The only way G can give anyone a credit from x is

```text
Pay    ¬x:ticket, y:credit(x) ← x:person, y:person, x:knows(y), x:ticket
       guarded by x
```

The tests start separately from this reachable state. All indicated guards will the whole act. There are no creations or additional undertakings in the tested steps.

### 1. A single debit can justify two credits · items 2, 10, 14

A subcontract Batch takes the union of Pay to y and Pay to z. It includes both bodies and all guards. Its head is

```text
¬x:ticket, y:credit(x), z:credit(x)
```

The two renamed copies share the payer x. Each Pay embeds in Batch by a one-to-one variable renaming. Each parent literal has the witness C1 requires. The two deletions of the same ticket are one literal because the head is a set. R1 succeeds. W2 finds the ticket in the body, W7 gives x both recipients from the head, and the other formation conditions hold. Both credits are added. Neither order of the two payments is possible under G. The invariant “one ticket funds at most one credit” has failed.

**Repair.** Retain the occurrences of the underlying acts and their bindings before taking the union of their heads. Require a legal joint change under each affected supercontract. A sufficient first rule is that the component effects can be performed in some order, testing each on the state left by its predecessors, with the same final change. Keep the combined act atomic and have its guards will its full head. This is an internal validity test. There need be no intermediate public states or separate wills. An explicit joint act of the supercontract can authorise genuinely simultaneous changes. Check the rule again for ground instances, where different expressions may coincide.

For Community Market, test two deposits with independent funds as a positive case and two uses of the same funds as a negative case. The latter is the general C1 counterexample. It need not arise in the particular two-party Order.

### 2. Direct payment fails while a booking succeeds · items 12–14

Let L and B be sibling subcontracts of G. L cites Pay with the extra condition `x:approved`, which is false. B offers Book, which includes Pay and adds `x:booking(y)` and y's guard. Everyone has undertaken both. L owns the approval and B owns the booking.

| Attempt | Outcome under file 73 |
|---|---|
| Pay in G | R3 blocks it because x undertook L. |
| Pay in L | R1 fails because approval is absent. |
| Book in B, origin Book | Ready. L is not a subcontract of B. |
| Book in B, origin Pay | Still ready. Changing the origin does not change the subcontract relation. |

This is the issue with the **proposed** Stays and Mutual Credit as subcontracts of the same Coins. The checked-in contracts still have different first lines and the Mutual Credit schema has a denomination. The example isolates the rule without assuming a live common balance.

**Repair.** Treat a mandatory restriction on a party's exercise of Pay as applying whenever that party exercises Pay, directly or as part of another act. Follow the underlying permissions from test 1. Check all applicable mandatory conditions on the appropriate bindings. Book need not suppress ordinary Pay merely because it uses Pay. If Gigs and Lodging deliberately offer alternative ways to recommend, make them optional uses of Recommend. If both were mandatory promises, picking either would break the other.

A separate effect of R2 is worth deciding explicitly. Under the proposal a member may lose the ability to pay a nonmember even inside the limit. Requiring the payer to observe a limit and requiring the issuer to join the agreement are distinct decisions. R3 also has no effect on an act with no guards. If restrictions should reach such an act, say whose undertaking triggers them.

### 3. Original person substitution · fixed in the 23-item revision

V declares γ a guardianship. Its ordinary local act Assign and its ward form of Pay are

```text
Assign   x:γ(z) ← x:person, z:person, z:knows(x)
         guarded by z

WardPay  ¬x:ticket, y:credit(x) ← x:γ(z), z:person, y:person, x:knows(y), x:ticket
         guarded by z
```

Assign uses only V's own head predicate. The parties have undertaken V. The acquaintance joins x to z. In WardPay, z knows both other variables from the head under W7. The two body edges connect all three agents. V can give WardPay its own origin and use the ward form as its C1 witness. Both acts can be taken with only z willing them, although x is a person. Observation Consent still holds because x undertook V. The stronger promise that G requires x to guard this payment has failed.

**Repair.** Require the represented agent to be a nonperson. Require a current authorisation recognised by the contract whose permission is being used, for the particular act. A local declaration of γ alone cannot confer authority over someone else's facts. For Guardians, merely having a guardian does not establish that one guardian may decide alone. Specify what happens to a passive person occurrence when the replaced variable was never a guard.

Check W1–W9 again after the substitution. For example, if only x's body supplies an extra variable t absent from the head, replacing the sole guard x by z can leave z without t. A fresh guardian variable also excludes a guardian who is already a participant, or one person representing both wards, under properness. Give those intended cases explicit well-formed variants.

### 4. Who may act for the ward? · revised items 7, 8 and 12

The new `¬x:person` excludes the person in test 3. It is also an improvement to distinguish a passive participant from a guard. There is still no formal link between the new guard and the ward. Consider the following act of G and its ward form in V, a subcontract of G.

```text
Confirm      x:confirmed(y) ← x:person, y:person, x:knows(y)
             guarded by x,y
WardConfirm  x:confirmed(y) ← ¬x:person, y:person, x:knows(y), z:person
             guarded by z,y
```

Let x be a nonperson with sole guardian a. Let y and z be other persons, all distinct. The starting state is reachable. Include an introductory Acquaint in G. Let a, y and z undertake G, and y and z undertake V. A Create in G guarded by a and y with body `a:person, y:person` can create x with `x:guardian(a), a:ward(x), x:knows(y)`. Creation supplies its undertaking of G. In G, a can have x undertake V by the ordinary guarded Undertake using the two guardian facts. No relationship between x and z has been established.

The new form passes W7 because z gets x and y from the head. It passes W9 because the x–y component has guard y and the singleton z is a guard. The guards z and y can now confirm for x without a. The checker verifies that adding a required `x:guardian(z)` blocks this instance.

The note after the 23 items intends contracts to add precisely such a condition. This is sufficient for the particular case if the relation is authoritative and any one guardian may decide. The calculus itself guarantees only that a person guards. Keep the calculus neutral about the name of the relationship. Let the supercontract specify which relation or decision authorises this mode, and require the subcontract to preserve that condition. Otherwise weaken the general statement in items 2 and 12 to match the formal rule. The bare form of a one-guard act can also fail W9. Test well-formedness after adding the required relationship.

## Consequences for the proofs

| Result | Assessment for the submitted rules |
|---|---|
| Consent, First act, Functional predicates, Persons | The existing proofs still apply. Persons is conditional on every writer satisfying its premise. A ward form can invalidate the premise for a particular predicate. |
| Runs and activities | The induction still sees every write to G's own and supercontract predicates and every undertaking. R3 now reads only guards' undertakings. Its test is vacuous for guardless acts, so the second hypothesis excluding strict augmentations of guardless implications can be dropped for this proof. Retain the separate hypothesis about equal-volition guardless instances. |
| Extension, Records, A guard on each side, Grassroots, No privileged agent | The new R3 remains local to participants. W8, W9 and the protection of introductory acts by C3 remain essential. I found no new counterexample to the main Grassroots theorem. Its conclusion gives an opportunity to interact and independence under interleaving. Neither conclusion proves preservation of a balance or a consent requirement. |
| Wards | The stated proof concerns Guardians and its actual acquaintance rules. It does not establish that every ward substitution is authorised, or that a ward under one contract is recognised by another. |
| Algebra and the two maps | Revise the definitions and proofs as below before claiming the full set of results. |

If the repairs introduce tests that read another contract's facts, revisit Runs and activities. Every write that can affect readiness must be visible in the relevant projection. In particular, checking B’s use of G against L’s local approval could make B depend on a fact that B’s present projection omits. Either keep the evidence in the shared contract or extend the projection and its proof. The interleaving proof also needs the tests to use only the participants' states, or an explicit new locality argument.

### Scope and operations · items 6–7 and 15–26

1. **Separate ownership and provenance.** S3 makes the declaring contract the owner. Items 10, 15 and 17 retain predicate origins. Keep source information for resolving a common inherited declaration if needed. Do not use it to index state. Distinguish a local declaration from a reference to a supercontract. In a canonical writing keep `person` and `undertake` global, write local declarations by name, and qualify external predicates by owner. Show that expansion and the two maps preserve that distinction, including in origins.
2. **Specify union after copying.** Two paths to the same original declaration may share one local copy. Unrelated declarations of the same name can collide inside the result even when the input contracts had separate scopes. A safe simple choice is to reject an ambiguous union. Test Groups and Agora's two meanings of `member`. Say how references are rebound when union absorbs a former supercontract. Remove the old answer about renaming before union.
3. **Repair the closure proof.** Item 18 omits the ward-form case of C1. The objection to lifting a guardianship in the submitted version no longer applies at 119c17b. The proof in revised item 15 still needs to include the ward-form case. Recheck C1 on union and lift as well as addition and augmentation. Checking all outputs is a simple conservative definition. A preservation theorem that avoids the checks needs a proof about the witnesses.
4. **Give the construction a starting point.** For a pure subcontract such as Friendship, there are no inherited operands. Item 24 needs an initial declaration environment with its supercontracts, or an explicit base case. Item 21 should preserve the binding and origin of every cited act. Explain how a contract can copy definitions from A while directly using B's facts if neither relationship follows from the other. The current first-line grammar offers only one of the two relations at a time.
5. **Define what counts as an act of G.** Book remains an act of Stays under the definition of an act paired with its contract. Its payment component can realise Pay issuer. An activity under Coins sees Book because it writes a Coins predicate. That does not automatically make its participants count as participants in an act of Coins. State the intended distinction in items 2, 14 and 25.

## Contracts and tools

These are tests for the proposed migration. The reference schemas come from GLP `spheres` at `bd2b23696`.

- **Stays and Notes.** File 72 proposes using Bob's earlier consent to Book for Cancel. The current Pay of Notes:3 has Bob as a guard. The volition of Book is removed when Book happens. It cannot serve as Bob's will of a later refund with a different head. If Bob need not act again, give the supercontract a refund or escrow rule using specific, unspent authority recorded at Book. Also handle an already known issuer. Book requires Bob to know Alice. Adding that same knowledge again in a refund would fail R1 if both use the same facts. Including Alice's knowledge of Bob is insufficient.
- **Groups.** For the Lapse approach of decision 215, test Unfriend, Befriend, then attempted delivery to an old member. If Lapse needs the friendship to be absent, re-friending can disable it before it runs. Fairness guarantees only continuously enabled volitions. If old membership must end irrevocably, tie it to that occurrence of the friendship or end it atomically. Test the same case for Labelled Overlay.
- **Ward and Guardians.** Decision 286 makes Guardians a new use of Ward's text. A ward created solely under Ward will not thereby have a Guardians guardian. Undertaking Guardians cannot copy that fact, and R4 precludes creating the same agent again. Where later expansion is desired, create the ward under Guardians with one guardian initially, or define an authorised transition.
- **Warded Signing.** In the current schemas Sign has a guard and no explicit person premise. Ward sign has no guard and uses Allow and judgement. Item 9 cannot derive the latter from the former. If Warded Signing writes Signing's shared item predicate, Signing must permit that mode. If it owns a separate item predicate, say which contracts recognise its items. W7 alone cannot settle this question.
- **Digital.** Change the map in §3 to take each predicate of Digital G to the corresponding predicate of G by declaring contract, preserving supercontract references, act origins, authorisation bindings and typed contract constants. This removes my earlier concern about chasing external predicate origins for state. Prove preservation and reflection of the final readiness test. The theorem still covers the translated family only. In §4 test whether Child acquaint and Child befriend should give usable relationships in Digital Identity and Digital Friendship, including after Of age. A local copy under Digital Children will not do that. Qualify the control facts explicitly. Keep the general appointment rule giving Digital Identity to a person appointed by Create as well as by Appoint.
- **GLP.** I found explicit renaming pragmas in Organisation, Digital Organisation, AI Agents, Rehearsal Rooms and Tennis Courts. Decide separately how human wording and logical references change. In the existing expansions the same two-person Acquaint schema appears in 52 of 71 abstract and 77 of 96 digital contracts. Test which of these are meant to write the same acquaintance. Check the identity of predicates beyond the printer through generated state access and the digital projection.
- **Counts.** The 102 cases reported in decision 285 are a triage list. The measurement checks a single matching head, skips person premises, and does not require an injective variable map. It can miss a valid combination and accept an invalid substitution. It cannot certify a migration or a rigorous upper bound. Recount after the rule is fixed.

## Suggested first step

Keep the scope change independent of the new permissions. For the first implementation allow a subcontract to exercise one identified supercontract act at a time with added conditions, effects on its own facts and guards. Use an explicit joint act for multi-payment operations until the composition test is proved. Apply binding restrictions wherever the underlying act is exercised. Allow representation only under authority the supercontract recognises. Start with Pay issuer, Book, the credit limit and Ward sign before changing the catalogue.
