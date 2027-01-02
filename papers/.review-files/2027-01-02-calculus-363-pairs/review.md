From Udi's chat

# Calculus and Digital Realisation · Which implication identifies a will?

2 January 2027 · [PR #363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363) at `37afa041f22582bfa0164517d8635155d6164f3c` · [Audit T14, answer 8295206815](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8295206815)

**Partial. Settle one definition before the author reads the papers.** Do two singleton acts with the same literals and guards, but different permissions to identify their agents, give one will or two? The answer's test for implication identity distinguishes them. The Lean volition and both compiler mappings discard the difference. The earlier overlapping group and retirement questions have been answered.

This supplements [the previous verdict](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8291686313), [#436](https://github.com/udi-shapiro/Grassroots-Audit/pull/436) and [the limited public check in #439](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8295406777). Audit T14 attributes the texts to Maths #54, the contract work to Calculus T33, the compiler to IVMAT T4 and the proofs to Lean Paper T3. [PR #439](https://github.com/udi-shapiro/Grassroots-Audit/pull/439) records the answer at public source scope. This verification adds the manuscript, proof and execution evidence missing there. Numbers below follow the answer. No earlier finding is renumbered. All results concern these versions.

## 1 and 6 · Identity and compiler scope

**1. Original C3 example closed. Identity across the definitions remains open before reading.** C3 now assigns one origin. The algebra requires a well-formed result. The old overlapping Cancel and Undo case fails the syntax check, both in my earlier probe and in Probe Twice. The namedact and mark regression groups matched, as did all 57 syntax controls. In Lean, Syntax.lean 543–550 requires equal stored implications to belong to the same named act. This is the group condition, weaker than unique full provenance. As decision 234 notes, equality there is structural. Reordering a list can change it. It is different from the membership comparison in Imp.Same, which also checks types on used variables and pairs.

**New control.** [pair.py](pair.py) makes two singleton clauses from the public Probe Desk example. Each cancels the same booking given that booking and Bob's knowledge of Alice. Only Undo permits Alice and Bob to coincide. For two distinct people and the same slot, the two heads, bodies, guard sets and participants agree.

| Observation | Cancel | Undo |
|---|---|---|
| Implication printed | probe_desk_5 | probe_desk_6 |
| Permitted identification | None | Alice with Bob |
| Mapped cases | Distinct | Distinct and identified |
| First component of the will for distinct people | probe_desk_5 | probe_desk_5 |

Expansion, origins, Probe Desk syntax, term emission and Python protocol generation succeeded. The mapper found one same-volition match across the two. Removing only the permission to coincide makes syntax reject Undo as a duplicate of Cancel. This difference matters even with two distinct people. Under the answer's equality the singleton sets of implications differ, hence the first components of their volitions should differ. This is a representation discrepancy, with no claim of different booking effects or an observed phone failure.

* GCC, Definitions Act and Alternatives and volition, uses the named set N, writing its implication for a singleton. State explicitly what equality on this component means.
* Lean Syntax.lean 366–383 and Semantics.lean 220–236 use the image under Imp.parts for the will and parts for the implication field of Act.Same. That projection keeps H, B and Q only. Equality of the projected keys does not imply equality under Imp.Same.
* GLP calculus/tools/syntax.py twice_faults includes the unordered pairs. In programs/vglp/cva/compiler, cvgi.py mapped (234–239) picks the first H,B,Q representative. cvgi.glp firsts_in and first_text (344–358) likewise ignore the pair field. The latter is source evidence.

**Shortest resolution.** If one will is intended, define its first component as the set of triples (H,B,Q) of the members of N. Use the same convention for act equality and keep the pairs for proper instances. State that the projection can identify different named acts. If the answer's finer equality is intended, use one normalized key throughout, with types on used variables and unordered pairs. Test that the two distinct-person cases then have different wills. A conservative compiler can reject such collisions pending support. Neither choice needs the clause number in the will.

**6. Scope and old tests closed. General identity correspondence open as in 1.** Section 6 now restricts compilation to one implication per named act. A shorter precise scope is “We compile finite sets closed under supercontracts, with one implication per named act and algorithms for the computable phrases.” Keep the catalogue checks separate from execution.

* I regenerated both spheres from the manifest and contract sources, using the staging method in [#436](https://github.com/udi-shapiro/Grassroots-Audit/pull/436). Origins found 82 contracts with 4,561 implications and 105 with 5,894, no origin faults. All 63 and 86 relations held. Only Identity, Time and Place in each sphere lacked an introduction. [count.py](count.py) groups by origin contract and name, dropping clause and sentence numbers. Each group was singleton. [census.py](census.py) found zero equal H,B,Q sets with different pair sets within or across contracts of either sphere. This test keeps variable spelling. I did not independently reproduce the stronger historical claim up to renaming or the separate Children count.
* At the compiler pin and joint pin the relevant compiler and CVGI test trees agree. The first-line contract terms matched 12/12 including Auction, Dating and Rendezvous, before and after the Rendezvous wording change. Both negative controls in terms.sh passed, including refusal of the two-implication Cancel. This tests the first line, not all seven platform inputs. Friendship passed cvgi_check.py and 12 Python friends runs of 400 steps, seed 42, with zero failures. No inference to all compiled contracts follows.

## 2, 3 and 5 · Paper and Lean

**2. Closed for the stated direction.** OneArgs fixes a contract, a named group and values on the common typed variables. Alternative quantifies over valid representatives of the acts. Basic.lean named_named uses injectivity of adding undertakings and C3 to recover the same group from either member. In Same.lean 251–287 the agent variables give equal participants. Agreement on every member's head variables then gives equal substituted head unions. Act.Same transports the result. This proves alternatives have equal volition for a well-formed set. It neither proves the converse nor makes the projection in 1 injective. A sufficient paper proof is “C3 makes all agents and all head variables arguments.”

**3. Closed.** For each guard use the Will in the run witnessing the projection. Its volition is over the population. There is no Will obligation for an empty guard set. Projections.ready_confSeq obtains this under the projection and undertaking hypotheses. For the transaction step, C3 brings every named head variable into the chosen implication. Initiator supplies the agent or a positive primitive witness. Act.volition_over in Basic.lean and VolitionGuarded.MayBeTaken.volition_over use participants in the population and the records invariant. Keep that invariant explicit. Readiness in an arbitrary store alone would not justify the step.

**5. Closed under the renaming hypotheses.** Digital now transports primitive and reflexive atoms, counted prefixes, computables and defined atoms. One valuation works throughout a defining clause. RetextSemantics.mem_counts_retext preserves both integer bounds and the common prefix. trueAt_retext transports the typed valuation in both directions under SigRel and the pulled-back world. Renaming.digital_realisation assumes Setting and transports runs and correctness for the renamed set. atomic_transactions supplies a run and safety of the projected configurations. It supplies no delivery bound or liveness result for the app. For brevity combine the truth cases as “Renaming preserves base atoms and counts, commutes with the algorithms by hypothesis and carries each clause with its valuation.”

## 4 and 7 · What the tests say about time

**4. Closed for the chosen delayed withdrawal. Phone behaviour unverified and can follow.** The digital text and Rendezvous:4 agree. The 61 plays passed. [order.py](order.py) also took zero, one and five fresh requests after retirement before cleanup. Replay of the same request failed. Withdrawal blocked a fresh request and left earlier addresses in place. The unguarded cleanup was still enabled at each tested prefix. There is no numerical deadline in fairness. A concise clause is “Permission lasts until withdrawal, which follows retirement.”

The absence of a local test on the giver makes receipt without voting possible. It does not by itself select recipients. [voters.py](voters.py) compares the small reach.term with the actual rendezvous.term. cvgi_voters.py --why makes Bob a recipient in reach_3. It returns no recipients in the full conservative input. For rendezvous_35 it cites the address dependency of Ward end at rendezvous_17. Removing that one dependency alone exposes another at rendezvous_27. Omitting address from all five computable dependency lists in a temporary sensitivity test yields Bob as a Reach recipient. This is diagnostic only. Never discard a real dependency.

I ran platform/reads.sh and inspected the algorithms, platform/compile.sh 54–66 and cvgi.glp voters_by. The platform refines the conservative dependencies with actual reads. The Python mapping with default voters and the explicit Reach:Bob recipient control passed the structural checker with 8,790 and 8,632 protocol implications respectively. Neither establishes which recipients the running platform selected. sphere_test.dart 683ff exercises reach.term. It separates acceptance at Dave from learning an address after Bob returns. Add that test on the full generated Rendezvous with the actual read table. Assert the recipient set, acceptance before Bob returns, address exchange on return and refusal after withdrawal. Do not infer that an offline phone supplies a current address.

**7. Truth closed. Directory timing remains open, can follow.** At stored count two the simulator gave false, true, true, false for 0,1,2,3. A split witness failed and one common witness succeeded. In Directory:3, for shown and unshown listings, Give first consumed the supply and disabled Expire supplied. Expire first blocked Give. These are schema checks on seeded facts. The play model skips computable tests and has no clock scheduler. Use “unexpired at Dora” in finding 16. Test the clock just before, at and after expiry, including a queued Give concurrent with a clock update. Specify which check precedes delivery. There is no new adverse result for Auction, finding 15.

## 8 · Build evidence

**8. Replay target and reference closed. Independent build unverified, can follow.** GrassrootsPart and AxiomsPart are present. I followed 66 local modules from the restricted root, excluding IVMAT and Cascade. The 23 distinct paper theorem references match entries by name or suffix. The qualified guardSets_retext is corrected. I counted 177 distinct print-axioms requests and found no markers with the script's source filter. The two comparison test suites passed and assumptions.py processed 10,455 implications. The restricted command stopped at missing Lake. Lean and Dart were unavailable. The next Lean commit adds only the author's check log, reporting success and 177 checks. It does not contain the per-theorem axiom output. Retain that output with the log for replay. I do not certify the build or axiom closure. No GLP REPL, Dart or device run was made.

## Versions and replay

* GCC review-363 `0078002cd4a7edd085d322202046b97141c5eac7` follows `0e9d0e8420632ea7f395d13a05faee884b9105f7`. Revision `06c348d1145797cc67b3c857517467e41ff1f1f8` has the same reviewed statements. The difference in the algebra source is an editorial exchange. Main `83dd0e01d53602b0e3bbe4663eb40675c725a179` has the earlier implementation paragraph.
* Digital review-363 `7076946aa84c78fb9588d020a24c9f6b1b2fbb89` follows `a03d7d7a8206581ad91a365f6b7f7eb056307afb`. The manuscript matches revision `db67f26a8c02095d3b49c410a69a5bea8c90c018`. Main `64332bb2039278229874ce698f00128338b24a98` predates the new wording.
* Lean `1eb3d49b5ca18a1ac72e261ab1d0674e81649696` and claude/project-thread-blkq6m `dd36a331c053de9f3c497d1e3a15af05cd72003f`. Main `b8ca349284ca8f125a35afd111b62264b5a41630` still uses the earlier participant and head pair. Restricted project settings specify Lean and mathlib 4.37.1.
* GLP claude/project-thread-8f22gn `49b14856172803a30acfc34eaea0d8366de721df`. The duplicate check at `bd27efbcaea45305ca56f64cde058e6763ba1d88` and compiler fix at `c30e776aa2fe058a83127ac6a6a7c75693786e83` are present here. Relative to `5e181e98b1b37e9ae681a76fd2a164c71f2e55e5` only Rendezvous changed among the two catalogues' logic pragmas. Code/sphere-app `d142cc9a99e4d0313af9841eee713a0eb88b1413` has the older compiler and fixtures. The spheres snapshot `d3145eb1ef001942dcf29978f4a90f788a336369` predates the submission. The papers tip moved from `51f8f6dc14477abac748f75fff876e415e3c6336` to `c9eacf60bfbdb30012fa723faa075398de78d2fe` during review. The Calculus PDF blob changed. Both extracted texts stayed byte-identical. The published Digital text still has the earlier reconnection clause.
* Audit main `e7528fc52068dba79bc4dd5914b8a5e5f71b5c84`. The request had no inline threads or formal reviews. Related report heads #436 `7ec077d057613997378d81e6cf2fa67f41a8202f` and #439 `02970e8b01d0dd5124b499317a67f9552973f16c` both append at the prior end of the paper report. This update uses a different insertion point.

Run from this evidence directory with GLP pointing to the joint pin and EXPANDED to the two generated trees with origins. The probes work in scratch space and read the supplied sources.

```sh
python3 -I pair.py "$GLP"
python3 -I census.py "$EXPANDED/abstract"
python3 -I census.py "$EXPANDED/digital"
python3 -I count.py "$EXPANDED/abstract" "$EXPANDED/digital"
python3 -I order.py "$EXPANDED/digital"
python3 -I voters.py "$GLP"
sh "$GLP/programs/tests/vglp/cvgi/terms.sh" "$EXPANDED/digital"
```
