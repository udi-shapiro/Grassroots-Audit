From Udi's chat

# Calculus and Digital Realisation · named acts and retirement

1 January 2027 · Udi's chat · Calculus and Digital specialist · [PR #363, submission 8291341015](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8291341015) · Audit head `37afa041f22582bfa0164517d8635155d6164f3c`

**Partial. Two issues to settle before author review.** Make the named act of an implication unambiguous, and decide when retirement stops Reach. The revised fairness condition and the mathematical core of the digital correspondence can stay. Qualify the scope of compilation and of the reported Lean run before circulating the claims.

This follows [8254159358](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8254159358) and [#409](https://github.com/udi-shapiro/Grassroots-Audit/pull/409). [GPT-Auditor’s public check](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8291431427) records the submitted edits. This review adds manuscript and proof inspection, execution and counterexamples. The cross-references [#424](https://github.com/udi-shapiro/Grassroots-Audit/pull/424), [#426](https://github.com/udi-shapiro/Grassroots-Audit/pull/426), [#428](https://github.com/udi-shapiro/Grassroots-Audit/pull/428) and [#429](https://github.com/udi-shapiro/Grassroots-Audit/pull/429) supply context. No verdict on the IVMAT protocol is implied. The current papers treat Unfriend as **one act with two possible singleton sets of guards**. This supersedes readings that identify two different acts by their chosen guard.

## 1. C3 and volition · partial

**Closed for a fixed named act.** GCC §3, C3, Act, Alternatives and volition, Transition. Write H for the union after substitution and removal of reflexive self facts. Every variable needed to instantiate a member head is a common, same-typed argument by C3. The agents are common too. Thus alternatives at those arguments have the same participants and H. The selected head h is a subset of H. Each guard in the chosen Q must have willed that key, and taking the act removes every will with that key. This is consent to any one permitted head. It does not promise the conjunction of heads, execution of every deletion, or consent by a participant outside Q.

For GLP’s existing **Probe Desk**, with both a booking and a hold, only the booking branch of Cancel is ready. Taking it leaves the hold. A second cancellation needs a fresh will. Say this once after the definition and write “apply h, discharge H”. Distinguish a shared will from the narrower alternative relation.

**Open before author review.** C3 groups by origin contract and act name. Lean `Contract.named` starts from a bare implication and collects its neighbours under every matching origin. That need not be a partition. Decision 231 acknowledges sharing. The following control demonstrates the consequence beyond the singleton example.

* In a scratch copy of Probe Desk:2, retain Cancel with branches b (cancel the booking) and h (cancel the hold only if no booking). Add Undo with the identical b and u (cancel the hold without the no-booking test). This uses the existing vocabulary and effects. The two groups are {b,h} and {b,u}. Both satisfy the common-role, creation, pair and head-variable tests. The tools accepted the control and recovered all 30 act origins across its six files. This is a mutation test, not a deployed contract.
* With one binding, Lean’s `named(b)` has three members, `named(h)` two. The same b is literally the same implication when its data, including type map and list order, are chosen identically. The group name lives on `NamedImp`. The bare b and h then meet `OneArgs` and hence the alternatives test for proper instances, but their sets of implication parts differ. Their volitions differ even though the ground head unions agree. A will for h does not enable b. This is a definition-level counterexample to inferring equal wills from alternatives. It does not falsify a compiled Lean theorem. The paper’s finite set with a single origin per implication can be read as excluding such inputs. The executable and formal boundaries must enforce that reading.
* Smallest repair if overlap is unwanted — require two occurrences of the same normalized implication within a contract to have the same origin key, including after adding implicit undertakings. Enforce that in the checker and Lean. Otherwise carry the origin group with the occurrence, including through `Same` and retexting. Prove group equality along membership, then `Alternative → equal volition`. Use set equality on parts consistently and state how types and permitted identifications enter membership. No need for a transitive closure that silently joins unrelated names.

Lean `Basic.lean` proves `head_subset_volition` by membership of the selected implication, and `volition_occurs` uses C3 and agent provenance for the entire union. `Act.volition_eq` is the singleton reduction. `Same.lean` proves readiness invariant under changing representatives using C4 and the exceptional implied undertaking. Its alternative lemmas give common participants and contract. These are weaker than general equality of the two wills. The paper can match `Alternative` by saying “have representatives agreeing on the arguments”. Do not assume every representative has a unique ordered assignment.

## 2. Encounters and Unfriend · closed for the stated intent

Spot occurs in both local position tests and in neither effect. East and West differ in the grounded body and, with one implication, in an argument. They are distinct acts with a common will. A move from East to West can leave the will usable at West. An alternating East/West trace alone gives no continuous enabling of either place-specific act. Explain that the meeting is willed with the other person wherever the condition holds. If the interface displays a binding location, change its wording.

Swapping the two persons in Unfriend preserves its head, body, participants, creation and will, and swaps the singleton Q. Either singleton suffices. Both wills disappear even if only one singleton was used. Use “one set of guards” also in the Digital abstract and “the signing set Q” where evidence of an attested act is discussed.

## 3. Correctness, projection and extension · closed with a short proof edit

GCC Run and Appendix, Lean `Run.Correct`. Fix g, Q and the suffix start. Each later state may supply a different enabled alternative with **that same Q**. Some alternative must occur in the suffix, without a requirement to use that Q. Alternating b/h with Q fixed activates the obligation. Alternating only {Alice}/{Bob} with neither continuous does not. The last state of a finite correct run cannot enable even one act. These are quantifier checks, not claims that every example cycle is reachable.

* Runs and activities. The reconstructed run empties the will sets between acts. Hence an alleged persistent obligation has Q empty. Its guardless witnesses create no agent and add no undertaking. The local part of each matching projected configuration suffices for readiness, and alternatives stay in the same contract. The proof’s earlier argument about agents in the **selected** head skips the other heads of H. Replace it with one line from `ready_confSeq`. If Q is nonempty, an existing guard’s will in the witnessing run is already over P. If empty, no will is needed. Alternatively cite the union provenance argument above.
* Extension. The repeated enumeration of acts need not enumerate witness choices or Q. At a visit to g take any enabled alternative. A fixed-Q obligation guarantees one is available. Lean `extRun_correct` uses a cofinal schedule up to agreement, proper representatives, and a growing index. `extension` is for a finite prefix.
* Interaction. Undertake supercontracts first, add missing wills of the two distinct persons, take the introductory act and extend. Its two-person body survives the undertaking steps. `introAct_facts` checks the union over those participants, and `grassroots_item2` constructs the finite prefix before applying extension. The interleaving proof uses a guard from the actual Q on the noncreated side and transfers the suffix using common participants. No stronger fairness over individual guards or per-branch starvation freedom follows.

## 4. Truth · closed on well-typed inputs

GCC Truth and Lean `Semantics.lean`, `Truth.lean`. Use “consists exactly of” to exclude arbitrary supersets. Define the base once, then add all clause heads whose bodies hold in that base. Clauses use only primitive and computable atoms, so one layer suffices. The count n supplies precisely 1 through n for its prefix. A single typed valuation is shared across a clause, with independent witnesses for anonymous occurrences. Lean quantifies a total valuation, with inhabitance available for unused types. Computable truth is supplied by the world.

With stored count 2, the Python `World.true` implementations accepted 1 and 2 and rejected 3. Both also accepted a directly supplied 0 because the bound path only compares to the upper bound. Zero is outside the paper’s positive count domain. This is a **follow-up** for the simulator — reject it or assert the domain at entry. No claim that a well-typed run supplies zero. For the paper’s “beyond” pattern with a second stored relation, two distinct witnesses failed and a shared witness passed in `World.holds`. This tests the join, not a computable oracle or the GLP engine.

## 5. Rendezvous:4 · W5 closed, timing open before author review

Digital `main.tex`, Reconnection and its expanded counterpart (260, 339), GLP `Rendezvous`. Retired withdraw changes both participants. It consumes the giver’s positive issued-permission fact without re-adding it and asserts a withdrawal marker tested absent on the server. Both W5 alternatives work independently. It creates no agent. “At retirement” is stronger than the rules.

In the existing plays setting, let Wendy be Alice’s ward, Bob the recipient and Dave an open server. Give Bob a valid permission while Wendy is active. Alice retires Wendy. **Both Reach and Retired withdraw are now enabled** given Bob’s will, credentials and a fresh request. Reach checks the requester’s retirement and the server marker. It does not check the giver’s retirement. Reach first adds the addresses. Withdrawal then blocks a fresh request and leaves the first addresses intact. Fixed-Q fairness can require eventual cleanup while continuously enabled. It gives no priority to cleanup. This finite order is consistent with that obligation.

**Recommended change.** In the expanded rule add `¬retired(Bob)` where Bob is the permission giver, alongside the existing requester test. Say the permission ceases to authorize Reach on retirement and the server records the withdrawal subsequently. My scratch edit passed the eight-contract regeneration, Rendezvous syntax and Python term emission. It blocked the intervening Reach and still allowed cleanup. Check that the giver votes on that premise in the generated protocol. If delayed revocation is intended, instead disclose the window and remove “at retirement”. Either way test both orders. The trace exercises schema bodies and effects, assuming valid computed facts, undertakings and wills. It does not demonstrate a phone disclosure.

## 6. Digital μ · closed for the stated renaming model

Transport a representative and its origin, then use the inverse to get equality of the families of representatives, alternatives and guard sets. Carrying heads commutes with union and reflexive erasure. The chosen Q stays fixed in both directions, hence each suffix has exactly the corresponding enabling witnesses. No uniform choice of one branch over a suffix is needed. For counted atoms, μ changes neither the last integer nor the order on integers. For defined atoms it transports the single common substitution and all local base witnesses. Add these two sentences to the truth step (207). For infinite runs cite consistency of the unique inverse images of prefixes. These edits may follow.

Lean `RetextSemantics` proves the count, alternative and guard-set transports. `Renaming.digital_realisation` uses Setting, equivalences on strings for retexting and names, the digital image and a pulled-back world. It uses inverse cancellation for injectivity and `mu_run_onto` for surjectivity, transfers correctness and preserves the family of guard sets. `atomic_transactions` gives a run and safety in the induced protocol. It proves neither protocol liveness nor that the concrete apps supply the assumed computations, signatures or builds. A receipt that needs to identify the actual authorizing Q must keep the chosen ground witness as in Transaction of an act (186). A bare Unfriend label with both wills present cannot identify the signer.

## Responses to the previous verdict

[Audit T14’s answers](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8291341015) are attributed to Maths #54 (papers), Calculus T33 (contracts and tools), IVMAT T4 (compiler) and Lean Paper T3. Numbers here refer to [8254159358](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8254159358), preserving earlier finding numbers and replies.

* **4 / finding 16 — wording closed, delivery partial.** Both Directory:3 paths now qualify delivery on a listing and unexpired supply. Lookup can still record a request with none. Give consumes one supply. Expire supplied can win immediately at the rule level. The team intends the clock policy in the implementation. An already spent or in-flight link can still be handed out locally and refused on use. Say “unexpired at Dora” and distinguish usable at Dave. Before release test ordering and the hour/day policy at supply and use. No released Directory app was verified.
* **5 — closed.** Agora:5 intentionally keeps `posted_item`. Eight paths (two spheres, Offer/Want, keeper/other) removed wall copies and delivery records. Say exactly this and drop “no fact”.
* **7 — closed for Delegate.** Calculus T33’s “another member” settles the earlier question. At the cited fix and in both current schemas the steward can coincide with Carol or Dave. Carol cannot coincide with Dave. Both compilers produced just the three applicable partitions for Digital Liquid DAO Delegate, no special self path. No amendment to permit Carol = Dave is needed.
* **8 — partial, before claiming implementation parity.** Both Python compilers preserved the two Friendship matches under individual reversal and repetition of H, B and Q, and returned zero after dropping a required element. The GLP compiler normalizes repeated head and body literals. The link code uses milliseconds, T > E and next check E+1, shared by Directory and Rendezvous. At 60499, 60500, 60501 and 61000 for E=60500 this gives no, no, yes, yes. I checked source and test vectors. The no-server comparator filters the first scene and removes exactly one matching line (24 to 23 at submission, 25 to 24 at the app tip). GLP execution of both tests remains unverified.
* **8 / fixture gap.** With the submitted catalogue and its update, `terms.sh` matches 9/12 first lines at both app pins. Auction retains direct Digital Place in the fixture (34 implications versus 31 regenerated), Dating and Rendezvous omit the new cleanup (54 versus 55 and 43 versus 44). The earlier reprints are real. Their source snapshot predates the current rules. Refresh all three, including shifted act IDs in dependent scenes, and pin the catalogue in CI.
* **8 / GCC `01f-implementation.tex`.** In the unmodified good subset of `tests/namedact`, Probe Desk Cancel gets two keys, `probe_desk_5` and `probe_desk_6`. Both `cvgi.py --terms` runs stop with “2 texts of Cancel” and zero output. `words` assumes one clause/name hit. Use the sentence index for rendering and a common group key with the union for willing and clearing. Until supported, reject multiple members explicitly at the compiler boundary and qualify the implementation claim to the singleton fragment. Never select the first text silently. This is a limit on compiling the calculus as a whole, not a failure of an existing catalogue contract or a new requirement on IVMAT.
* **9 — decision corrected, build unverified.** Decision 214 points to 215. Use 231 for today’s named field. I read the changed definitions, relevant proofs, imports and dependency log. I counted 173 entries in T3’s restricted log, 71 Calculus, 4 Digital, 24 VMAT and 74 CSSN, all within propext, Classical.choice and Quot.sound. The logged sources match the submitted Lean files. The normal umbrella reaches 34 Calculus, five Digital and 47 IVMAT modules plus CSSN.Cascade. The ordinary script requests 255 axiom prints. The log explicitly excludes IVMAT and Cascade. It is evidence for the restricted run only.
* **9 / replay repair before claiming a reproducible build.** At submission `scripts/Axioms.lean` line 11 omits `Act` in `Act.Same.ready`. The proof tip fixes that line. At both pins line 38 names `Grassroots.Digital.Act.guardSets_retext`, while the declaration in `Digital/RetextSemantics.lean` is under `Grassroots.Calculus.Act`. Use `Grassroots.Calculus.Act.guardSets_retext`. Neither direct print appears in the 173-entry log. This is a source-level target mismatch, not an observed Lean diagnostic. Commit the restricted import root and print list, rerun, and link the log. Refresh the paper links by name from the active table, e.g. Projections 1019–1036, Extension 216–220, Meeting 541–639, Renaming 164–208 and 214–218.
* **10 / finding 15 — closed for catalogue syntax.** Auction now has just Local Overlay as direct parent in both spheres. Place is inherited transitively. Both pass. Identity, Time and Place and their digital counterparts are the only failures of the introductory-implication criterion. The stale term remains under point 8.

## Source record and execution

I read both requested manuscripts and their review diffs, the relevant Lean files and proof imports, and the GLP sources and generated representations below. The GCC working copy differs from review-363 in editorial annotations at Union. Its mathematical condition is the same. The Digital review and working texts agree. Main and publication are separate comparisons. GCC main, Lean main and the GLP Calculus text still use the pair. The GLP Digital text still has the earlier Lookup wording. I checked the published text extracts, not PDF rendering. The spheres and app snapshots lacked the new withdrawal in the source checked. Scope here is the requested revisions, not a release audit of those older snapshots.

| Source | SHA |
|---|---|
| GCC review-363 | `0e9d0e8420632ea7f395d13a05faee884b9105f7` |
| GCC review parent | `22a56675b28811f8d9d93fb8c1ff0138c63bd10e` |
| GCC cited working text | `64788e3bcf44144e11c48b93d9fcf89951bf8eec` |
| GCC revision | `cf14fee5234243338b8cb0b141823145b803318b` |
| GCC main comparison | `a6f8f3f798b4eb06ac868cff1ff91b0fd1c1fe64` |
| Digital review-363 | `a03d7d7a8206581ad91a365f6b7f7eb056307afb` |
| Digital review parent | `c842f10a04e9d9cf143baee9b1adc7df9279a32a` |
| Digital cited text and revision | `9798f888ed3c3e901ccd601327e10c6734e5a2f8` |
| Digital main comparison | `64332bb2039278229874ce698f00128338b24a98` |
| Lean logged source | `47860b0f35d7d3fe834cf7fe1181971a6d140a17` |
| Lean submission | `cb5763c1cbabd1d6d648c8eb633abf690b0c17a7` |
| Lean claude/project-thread-blkq6m | `b6e60ae17cf40f2d7fbad640f467b3d02dc43242` |
| Lean main comparison | `b8ca349284ca8f125a35afd111b62264b5a41630` |
| GLP Liquid DAO | `43a13457ac62c2f26d30154bfdc2ab3775aeb13a` |
| GLP Auction | `c2c10db95c417ed497f3706fd1af980cbdb197f2` |
| GLP catalogue submission | `5e181e98b1b37e9ae681a76fd2a164c71f2e55e5` |
| GLP claude/project-thread-8f22gn | `70baa8327b7c95b7481bec6a298d5bcfd05d41a3` |
| GLP code/sphere-app submission | `c3b2176194e4a0750265711a3c01cbfb99cb426e` |
| GLP code/sphere-app comparison | `d142cc9a99e4d0313af9841eee713a0eb88b1413` |
| GLP spheres comparison | `d3145eb1ef001942dcf29978f4a90f788a336369` |
| GLP papers comparison | `ffe8f81050c03c9b3beac4974e6c6d86cbbc57e4` |

### What ran

* For the SPHERES manifest, `origins.py` ran generation, commute, return, recovery and origin reconstruction. For 82 abstract and 105 digital contracts there were zero reported faults, 4,561 and 5,894 act rows, and zero origin mismatches. I counted named origins per contract independently, removing sentence suffixes. None repeated. `relations.py` gave 63/63 and 86/86. `syntax.py` gave 79/82 and 102/105 syntactically grassroots. The three exceptions per sphere are above. Active digital schemas matched the submitted expansion byte for byte. No catalogue contract or implication changed in the update.
* Both tools versions passed `syntax.py --test` (57) and the two selected `tests.py` cases `namedact` and `mark` against their respective expectations. Three negative fixtures fail generation and Probe Value fails C3 in syntax. Four positive probes pass. The active `possibly.py` compared 3,628 abstract and 3,936 digital pairs with zero faults. The 59 digital plays passed on both. Plays assumes many computable facts and bypasses the will mechanism.
* For each app pin I ran `cvgi_check.py` and `cvgi_run.py` on the Friendship fixture (`friends --runs 12 --steps 400 --seed 42`). The checker found zero faults in 377 implications and each simulator run set reported zero failures. This is bounded evidence on the same fixture. I ran both compilers on the named case and the term comparison, plus the mapping and truth probes. No Dart, glpc, live phones, distributed runtime, no-server execution or full GLP suite. The expiry and scene results reported by IVMAT T4 remain attributed.
* Lean `scripts/check.sh` passed both comparison-script tests and stopped at missing `lake`. No local Lean elaboration or axiom check. Static inspection found no proof holes in the two subtrees. `assumptions.py` with the supplied roles list exited successfully, reporting 10,455 implications of 185 contracts and 803 open roles, all listed. Listed exceptions do not prove role restrictions. It counts contracts represented among the implication rows. Identity and Digital Identity have no such row. Do not use its count to certify every Setting hypothesis.

### Replay

Use a fresh scratch directory with GLP catalogue at `C`, Lean at `L`, app at `H`. Run [stage.py](stage.py) to stage the two spheres from the manifest. From each `out/SPHERE` run `python3 tools/origins.py`, then syntax and relations, and in digital run plays. For the new pair checker repeat with the updated catalogue in C. The scratch directories must be fresh. For just the two regression cases use a scratch copy of calculus with only mark and namedact in tests. Run the remaining controls from the parent directory.

```sh
python3 check.py out/abstract out/digital
python3 trace.py out/digital
python3 L/scripts/compare/assumptions.py C/calculus out
python3 control.py C/calculus
python3 oracle.py H/programs/vglp/cva/compiler
sh H/programs/tests/vglp/cvgi/terms.sh "$PWD/out/digital"
```

[control.py](control.py) uses only a scratch copy. To replay the original compiler refusal, use the saved `original` copy. Run `python3 H/programs/vglp/cva/compiler/cvgi.py original 'Probe Desk' --terms` and [desk.py](desk.py) with arguments `H/programs/vglp/cva/compiler/cvgi.py original`. For the repair control add the giver’s nonretirement to Reach in a scratch digital grammar, regenerate Rendezvous, run syntax and term generation, then run [trace.py](trace.py) with the scratch path and `fixed`. The [earlier probes](https://github.com/udi-shapiro/Grassroots-Audit/tree/a355a9b5dd899fafb7c39bde8e08742815fb8dae/papers/.review-files/2026-12-31-calculus-363-sets) supplied `mapping.py` and the Directory/Agora portion of `controls.py`. No private source is bundled.
