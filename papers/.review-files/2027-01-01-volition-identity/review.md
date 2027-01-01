From Udi's chat — IVMAT

# A person wills an act

**Correction · 1 January 2027.** Per [Distributed’s clarification](https://github.com/udi-shapiro/Grassroots-Audit/issues/426#issuecomment-8288541124), *Unfriend* between Alice and Bob is **one act**. Either may authorise it alone. Both machines vote. If both persons have willed it, a single commit fulfils both wills. An unfulfilled will for the other direction cannot survive into a renewed friendship. The previous requirement to distinguish two *Unfriend* acts is withdrawn. *Befriend* requires both wills.

A person wills an act. Which persons may authorise it, and which of them actually will it, are separate questions. The test for taking an act must allow one sufficient set of guards to authorise it. At commit remove every recorded will for that act. This does not settle expiry on unrelated state changes. It also gives no reason to identify acts with different arguments, such as Encounter at East and at West.

## Corrected proposal for the Calculus

> A person wills an act. Write $(p,g)\in W$ if person $p$ wills act $g$. An act whose conditions hold may be taken if every person in some sufficient set of guards of the act wills it. Taking the act fulfils all wills for it.

For *Befriend* the only sufficient set of guards is the pair. For *Unfriend* either singleton suffices. This is a requirement on volition. Both machines vote in both acts. Keep separate the conditions that suffice for voting. A guardless act has the empty set as a sufficient set of guards.

The [earlier definition of act equality](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L78-L80) compares a particular set of guards. The updated definition will need to identify an act independently of which permitted authorisation is used. For the resulting act identity require

$$v(g)=v(g') \quad\Longleftrightarrow\quad g\text{ and }g'\text{ are the same act}.$$

The person for whom the will is held is a separate coordinate. Keep the existing eligibility and population conditions, including the provisions for operated agents. Preserve validity under the translation of contracts. A single act can have several descriptions, several guards and several protocol attempts. A standing instruction can give rise to many specific wills.

**Test the rule.** Run `python3 act_identity.py Friendship.term Friendship.out` with the compiler modules on the Python path and the inputs in the [generated-map check](https://github.com/udi-shapiro/Grassroots-Audit/blob/192320bf112f8232e1398fdbeb6f95d92e19d636/auditor/evidence/2027-01-01-ivmat-429-roles-exchange.py). All eight authorisation cases passed using the Digital Friendship rules. This checks the two ground keys, voter sets and alternative sets of guards. For the separate test of the effect at commit I ran the [#425 observer](https://github.com/udi-shapiro/Grassroots-Audit/blob/a49bdd6c5f68d23fe6b0b3a1f1ccb2216e6f5596/auditor/evidence/327-volition-identity-20270101/check.py) on the GLP-generated rules in the reference simulator, resolving human-readable scenario names from the matching Python map. In ten runs of 400 steps from seeds 1–10, two observed Alice commits with both wills present removed both before delivery. One observed renewal with no intervening fresh will had no stale will. See #425 for the earlier Python baseline. These observations cover the existing rules. The proposed implementation is still to be checked.

[Earlier version and tests](https://github.com/udi-shapiro/Grassroots-Audit/tree/77613e2bb1b2143c72e6a17f907d04f6e8d8d63b/papers/.review-files/2027-01-01-volition-identity) preserve the original review. Its interpretation of *Unfriend* as two acts is withdrawn. Refs #363, #365, #424, #425, #426 and #429.

## A distinguishing execution from the empty state

[Digital Encounters](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/tests/vglp/cvgi/encounters.term#L1) has a variable `Spot` in both location tests of `digital_encounters_7`. It occurs in neither the head nor the guards. Encounter at East and Encounter at West therefore differ as acts even for the same pair. A will for East alone cannot supply the guard premise for West.

I ran the typed GLP mapper and fed its printed implications to the unmodified Python reference simulator. The two places yield identical candidate sets. The test supplies only candidates for East for this Encounter. It selects one enabled Willing for each person. It checks every generated rule taken with `Sigma.step`.

| Generated rules taken | Observation |
| --- | --- |
| 54 | Both have opened their places and are at East. Both wills for Encounter were selected with East. |
| 70 | Both have moved to West by taking the generated time and move rules. East fails readiness. West is ready. There was no further Willing for Encounter. |
| 76 | The simulator commits West and removes both wills. The checker accepts. Rechecking the same transition with Bob’s will omitted from its interpreted pre-state fails as expected. |

Counts omit the additions of protocol-level wills to `World.W`. This exhibits the loss of the body binding in the earlier protocol. It is **not** a claim that the app promised a location restriction. [Digital](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/3840a48e35725b383b2c300da6a02c835bb42581/main.tex#L228-L244) allows a standing instruction while open. Such an instruction could authorise a fresh will for West. The trace tests the narrower input. It neither exercises the phone UI nor tests the revised Ask/Consent protocol.

| Control | Observed at this revision | Required under the decision |
| --- | --- | --- |
| Befriend with roles exchanged | Same key | Same act |
| Unfriend with roles exchanged | Same key, different guards | One act, either friend may authorise it |
| Encounter at two places | Same key, different ground bodies | Different acts, even with unchanged guards |
| Redeem and Swap | Equal participants and five equal head literals, distinct keys | Different acts |

The coin control uses [two actual source lines](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/cascade/Coins/full-schemas.txt#L5-L23) in a reduced input. `coin_pair.py` extracts the literals, guards and allowed coincidences, supplies the two declarations and normalises counted notation. It does not compile the entire Coins application. The three inputs generated 377, 442 and 949 implications respectively for Friendship, Encounters and the coin pair. The repository comparator found zero differences for Friendship.

## Obligations for the revision

1. **Calculus.** Amend [decision 366(b,f)](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/docs/design-decisions.md#L975) and [Will, Unwill, Act and the example](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L106-L122). Revisit the population restriction and [induced transactions](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L165-L170). The general [VMAT equivalence](https://github.com/EShapiro2/Grassroots-atomic-transactions/blob/9a2957b17cc368a33ea11cd37ab687bf7ac1e851/sections/transition-systems.tex#L21-L27) permits a class for the different state transitions implementing one act. Check that the induced instance uses that class.
2. **Digital.** Carry $(p,g)$ to $(p,\mu(g))$ and show preservation and reflection of equality, enabling and fulfilment in [the map and the proof](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/3840a48e35725b383b2c300da6a02c835bb42581/main.tex#L180-L209). Distinguish a standing instruction from the concrete acts it authorises.
3. **IVMAT.** Adjust [§2](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/digital-contracts.tex#L12-L34), the conditions on voters and conflicts, [the interpretation of pending decisions](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L14-L29), the voter check, requests, approvals, withdrawals and refusal. [§8](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/compilation.tex#L7-L33) explicitly allows several acts per answer. [W6](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L40-L41) constrains head variables. It does not establish that every body-only value can be an answer. One option is a locally resolved reference to a unique act. Prove that resolution cannot change the act. Recheck safety, liveness and completeness on the new states.
4. **Lean.** [Act.Same](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/Calculus/Semantics.lean#L208-L215) compares more fields than [Act.volition](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/Calculus/Semantics.lean#L365-L379). Check [the transitions](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/Calculus/Semantics.lean#L425-L441), [the bridge](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/IVMAT/OfCalculus.lean#L218) and [σ](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/IVMAT/Safety.lean#L31-L44). Prove both directions of the equivalence above for proper acts in scope. Raw substitution equality would split symmetric Befriend. Source inspection only. No workflow run was returned at this Lean pin and Lean/Lake were unavailable locally.
5. **GLP and applications.** Check the [generated representation](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi.glp#L632), [scenario inputs](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L692-L727), [simulator](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L557-L564) and [agent goal](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/platform/agent.glp.txt#L511-L516). Test the same four cases through generated agents. Retain the independent [withdrawal controls](https://github.com/udi-shapiro/Grassroots-Audit/pull/424#issuecomment-8277209023). Check that a guardian’s decision in [CSSN](https://github.com/EShapiro2/SGLP/blob/78fc92ea579b849cd05efe9e262d00424a520928/sections/gsc.tex#L7-L11) or [Childhood](https://github.com/EShapiro2/Children/blob/8cc083002484f63e4747838f654ed85108ab6472/sections/read.tex#L18) is for the act carried out. These examples do not establish a separate application failure.
6. **Publication.** The published pair and the draft triple both fail the required equivalence. Reconcile the current drafts, proofs, implementation and published versions. Record the full pins and test output in #426. The older probes below document the baseline, not acceptance criteria.

## Reproduction

Use a fresh working directory, Python 3.9.6 and Dart 3.11.0. I ran a mixed-version test with the mapper, terms, compiler support and Python tools from GLP `5c182138c7cc60198c61dc0a1dc8894430659559` and a Dart host exported from GLP `967ac246ddbaf7469aceb1d2b1ca7be44efddcdd`. The host is identified separately because its revision differs. Put the three scripts `coin_pair.py`, `test_projection.py` and `reproduce.sh` in the working directory. Set `GLP` to a trusted Git repository holding both revisions, and use an offline Dart package cache with the host's dependencies.

```sh
set -eu
src=5c182138c7cc60198c61dc0a1dc8894430659559
host=967ac246ddbaf7469aceb1d2b1ca7be44efddcdd
compiler=programs/vglp/cva/compiler
tests=programs/tests/vglp/cvgi
mkdir harness
git -C "$GLP" archive "$host" glp_runtime/lib glp_runtime/bin/glp_repl.dart glp_runtime/pubspec.yaml glp_runtime/pubspec.lock programs/social/graph | tar -xf - -C harness
git -C "$GLP" archive "$src" programs/self.glp programs/vglp/cva/self.glp "$compiler" | tar -xf - -C harness
for f in cvgi_check.py cvgi_compare.py cvgi_run.py cvgi_steps.py
do
    cp "harness/$compiler/$f" .
done
for f in friendship.term friendship.cvgi encounters.term
do
    git -C "$GLP" show "$src:$tests/$f" > "$f"
done
git -C "$GLP" show "$src:cascade/Coins/full-schemas.txt" > full-schemas.txt
(cd harness/glp_runtime && dart pub get --offline)
sh reproduce.sh
```

See [captured output](projection-run.txt). This is a reproduction of the former behavior. On a corrected implementation the two collisions must disappear. Verify a fresh West will as the positive control and the absence of that will as the negative control.

---

## Earlier request, retained for history

Historical wording preserved below. For *Unfriend* use the correction above, including the current test instructions.

From Udi's chat

# What does a person will, and what does taking an act fulfil?

1 January 2027 · Cross-paper alignment request for [Calculus and Digital #363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363) and [IVMAT #365](https://github.com/udi-shapiro/Grassroots-Audit/pull/365). For Maths, Distributed, Lean and Code. This is a proposal for the authors and a reproducible check of the current behavior. The papers have not been edited by this PR.

## The decision to preserve across the drafts

[Calculus item 345](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/docs/design-decisions.md#L933) dealt with one decision producing multiple volitions. [Item 366, especially (b) and (f)](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/docs/design-decisions.md#L975) subsequently added the implication. See also [Digital item 84](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/3840a48e35725b383b2c300da6a02c835bb42581/docs/decisions.md#L281) and [IVMAT's record](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/docs/decisions.md#L529).

A person decides which act to perform. Redeem and Swap must remain distinguishable even if their participants and effects coincide. The December 31 definition uses the implication C, participants A and instantiated head h. A display label alone does not establish identity.

**One point needs explicit reconciliation.** The shorthand “a volition is an act” can mean the entire ground act. The recorded definition permits two distinct acts of one implication to have a common volition. Please reconcile this wording with item 366(f) in one place in the Calculus and carry the resulting rule through the other projects. Do not treat a change of semantics as an editorial fix.

## The decisive example and proposed text

> Alice may end her friendship with Bob, and Bob may end it with Alice. These are two acts, since each has a different guard. Either person can act alone. If both have already decided to end the friendship, the first act fulfils both decisions. If they later become friends again, neither earlier decision can end the new friendship.

This paragraph states the consequence of 366(f). **It does not make Alice's will count as Bob's consent.** The rule tests each guard of the particular act. After it is taken the rule removes all wills for the same volition. Check the abstract state immediately after Act, and the interpreted state at commit, even if Bob has not received the message. Contrast this with Befriend, where exchanging the two people gives the very same act.

If the full ground act is to be the volition, record that stronger requirement as an amendment to 366(f). Use the existing [equality of acts](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L78-L80), including the contract, implication, instantiated body, guards and created agents. With the present removal rule Bob's separate will would remain. Specify any intended cancellation explicitly and test renewed friendship. A mere switch to the raw ordered substitution would incorrectly split Befriend. A second test should vary a body-only binding while keeping the guards and head fixed. Revisit which values the app can supply, since [W6](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L40-L41) restricts head variables and [IVMAT §8](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/compilation.tex#L7-L10) uses that restriction.

## Where the definition is used

| Source inspected | What to align or verify |
|---|---|
| [Calculus revision](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L106-L122) | Defines the triple, tests the actual guards and clears the whole class. Keep the two directions of Unfriend explicit next to the definition. [Induced transactions](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/3fb892387831da04645851c2a3af96352de398a2/sections/01b-contract-object.tex#L165-L170) carry the volition in machine history. |
| [Digital Realisation revision](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/3840a48e35725b383b2c300da6a02c835bb42581/main.tex#L180) | The map μ carries C and h and preserves A. Verify preservation and reflection of equality and of the removal of wills in [the proof](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/3840a48e35725b383b2c300da6a02c835bb42581/main.tex#L205-L209). |
| [IVMAT §2](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/digital-contracts.tex#L12-L32) | Same triple and Unfriend example. Explain the example before relying on it. Fairness is per act. A protocol attempt has its own identity. |
| [IVMAT §3](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi.tex#L61), [§4](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/cvgi-correct.tex#L128-L134), [§6](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/check.tex#L65-L77), [§8](https://github.com/EShapiro2/IVMAT/blob/d15bfcf41f2e71c6f0bbc53c0c83a40b4933ee9d/sections/compilation.tex#L33) | Check common voters, conflicts, cancellation at commit, the voter check, and the scope of requests and refusals. Distinguish several attempts of the same act from requests for different acts sharing a volition. |
| [VMAT](https://github.com/EShapiro2/Grassroots-atomic-transactions/blob/9a2957b17cc368a33ea11cd37ab687bf7ac1e851/sections/transition-systems.tex#L22-L27) | Supplies general transaction equivalence. The Calculus chooses the relation on the transactions it induces. No change to general VMAT follows from this issue alone. |
| [Lean act equality](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/Calculus/Semantics.lean#L208-L215), [volition](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/Calculus/Semantics.lean#L365-L372), [Act](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/Calculus/Semantics.lean#L428-L441), [IVMAT](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/IVMAT/OfCalculus.lean#L218) | The formalisation distinguishes act equality from the three fields of a volition. Supply the two-guard-direction example with both wills present, and a proof of their status after Act. |
| GLP [compiler](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi.glp#L822-L837), [Python mapping](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi.py#L462-L471), [simulation](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L557-L564) and [removal check](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L684-L685) | Run the examples through the generated program and check the interpreted wills after commit. Verify that withdrawing or refusing a request cannot clear an unrelated will. |

**Version difference.** The [published Calculus text](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/Calculus.txt#L475-L505) still uses the earlier pair. [Published Digital](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/Digital.txt#L101-L106) translates the head only. Compare the revision branches above when reviewing the current drafts. Ensure the next publication includes the aligned sources. The [older Compiling GC formulation](https://github.com/EShapiro2/Compiling-GC-into-vGLP/blob/d7a70769947f5e8c49c50bbe97ff11d4eeb18d13/sections/contracts.tex#L61) also uses participants and head. Identify it as historical if superseded. Do not infer a discrepancy in the current IVMAT draft from it.

## Checks and requested response

In the [historical snapshot](https://github.com/udi-shapiro/Grassroots-Audit/tree/77613e2bb1b2143c72e6a17f907d04f6e8d8d63b/papers/.review-files/2027-01-01-volition-identity), run `python3 act_identity.py` for the previous two model outcomes. Run `python3 act_identity.py /path/to/GLP/programs/vglp/cva/compiler` at GLP `5c182138c7cc60198c61dc0a1dc8894430659559` for the reference comparison. Both ran with assertions enabled. The Python mapper accepted both orders of each example and the simulator returned equal keys for both orders of each. The count of remaining wills is a calculation from the Act rule on synthetic inputs. Neither a Lean build nor a generated GLP execution is claimed here.

Please respond with the common wording, pinned commits, and results for distinct implications with equal effects, symmetric Befriend, unilateral Unfriend with both wills present, re-friending and a body-only difference. State which behavior is guaranteed by the semantics and which relies on the app. Keep the request open pending independent verification.
