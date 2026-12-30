From Udi's chat

# Calculus and Digital Realisation · 30 December 2026

**Close the person conditions for the 14 changed printed acts. Keep the broader claim open.** The paper, the catalogue, expanded rules and fresh compiler output agree on the new checks. One missing check can escape the catalogue comparison. The older Rendezvous fixtures still allow the very substitution the revision prevents.

This is the Calculus and Digital verification on [#363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363), head `37afa041f22582bfa0164517d8635155d6164f3c`. Audit T14 submitted [8227503750](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8227503750) for Maths #54, Calculus T33 and Lean Paper T3, retaining [8225697882](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8225697882) from Calculus T33, Lean Paper T3, GO T21 and Code T51 in answer to [8225421102](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8225421102). This extends [#376](https://github.com/udi-shapiro/Grassroots-Audit/pull/376), [#380](https://github.com/udi-shapiro/Grassroots-Audit/pull/380) and the public Signing inspection [#383](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8227642964) at `79429d7bf2a59652e6a88059edd87c4065a42e8c`. It leaves the Children app review with its own session.

## What the Appendix now requires

The Digital change from 6c74619a to 3974f163 affects nine source lines in the Pragmas appendix and decision 80. No normative clause, definition, theorem or proof changed. The GCC revision advanced in documentation only for this comparison. I read the clauses against the names, preconditions, guards and effects. [paper.py](paper.py) independently compares all five corresponding blocks from the names onward, ignoring typesetting, structural numbering and spacing. All 2,742 tokens match GLP e1da192cf in order, including Anonymous Matching. Digital Identity is separate.

| Digital main.tex | Person required directly | Generated rule suffixes |
|---|---|---|
| Encounters, 307 | Alice opens the place | 5 |
| Rendezvous, 321–324 | Carol opens the server, Alice signs, Bob presents, both parties are persons for Permit, Bob withdraws | 27, 28, 30, 32, 34 |
| Directory, 343–345 | Carol opens, Alice requests verification and lists by either mode, Bob looks up by either mode | 35, 36, 38, 39, 44, 46 |
| Anonymous Rendezvous, 367 | Alice makes or learns the key | 35, 36 |

There are 15 conditions on 14 acts. In particular Permit still takes Bob's will alone. Alice's eligibility creates no additional veto. A name typed as an agent does not by itself enforce personhood. The body must test it or obtain it from a prior fact.

For a fresh run, trace each such fact back to its producers. Closing a place consumes evidence of opening it. Invitation requires the signed link. Exchange requires registration and a presentation. Reconnection uses the permission. Supply and delisting require a listing, and delivery requires listing, supply and lookup. Presentation uses the meeting key, and matching uses the presentations. Check inherited producers too, including the corrected Post. These arguments require the same initial state and producer set. They do not validate imported old facts. With that invariant stated, Encounter could omit the two repeated person tests implied by its two open-place facts. Retain them where old states can enter.

**Separate gap in decision 80(e).** For Open server and Open directory the prose calls the ward her service. A person who is its guardian satisfies the relevant positive tests for an ordinary ward too. [extra.py](extra.py) checks the bodies with all other premises supplied. This says nothing about reachability through an external enrolment process. Require a service fact issued at creation, or specify and enforce service eligibility at that boundary. Keep this separate from the now verified person conditions.

## Execution and limits of the comparison

I expanded the two selected spheres without the suspended Relay. The generator reported zero faults for 80 abstract and 103 digital contracts. The origin checks assigned one matching origin to each of 4,519 and 5,758 acts respectively. Each branch passed the 90 regression cases and 49 syntax self-tests. Full syntax still exits 1 with the same diagnostics, including both Auction C3 collisions and the missing introductory implications for Identity, Place and Time in both spheres. The Python comparison reads 10,277 implications from 181 contracts, excluding the two without implications. Only the two Auction C3 failures were reported.

I ran [plays.py](https://github.com/EShapiro2/GLP/blob/68e8e821e68e31f45dcd0c876a51fdc4df7f04ab/calculus/tools/plays.py) on fresh expansions. All 21 positive plays passed and all 22 substitutions were refused for the missing person condition, including both roles of Permit. On a21a9e985, 21 substitutions got through. Only Warded Groups Join already refused. The plays supply background facts and simulated will and omit computable checks. The Encounters control tests absence of personhood. Separate ground controls also verify the reverse guardian edge prevents removal in Ward end and Ward unfriend, and Bob cannot take Unfriend as a ward.

**Negative control.** [roles.py](roles.py) removes Alice's person condition from Sign link in all 18 expanded copies in a temporary tree. The play now admits the ward. The comparison still reports exactly the two C3 failures. Its optional role list flags Sign link as open and rises from 461 to 463 distinct act/name pairs. These are review candidates, not counts of defects. The checker considers declared person guards in contracts declaring guardian, infers some person-only positions and looks for a corresponding effect under guardianship or allowance, with exceptions. It misses acts without such a counterpart and does not in general check non-guards like Alice in Permit.

Narrow the conclusion in the assumptions documentation to “no matching guardian bypass detected”. Reuse a single table of act and role obligations for the direct checks and plays. Delete each required condition in turn and require the corresponding negative test to fail. Where producer induction discharges a role, record the invariant instead of duplicating the test.

## 4 · C1 remains open in the executable checks

The original seven #374 and seven #376 cases now give the intended outcomes in both columns on both branches. The new [probe_363.py](probe_363.py) isolates a shared reading error. Define a branch as a ward and declare First and Second together as branches. Substitute two numbers for them in the child. Compare with declaring each as a branch separately.

| Case | GLP syntax | Lean repository Python comparison | GO parent argument types |
|---|---|---|---|
| Plural branches → numbers | accepts | accepts | Any, Any |
| Separate declarations → numbers | rejects | rejects | Agent, Agent |
| Plural branches → distinct branches | accepts | accepts | Any, Any |
| Two numbers → wards | rejects | accepts | untested |

Foxes reproduces the first error. Pets is a passing control. Stripping the final s produces branche or foxe. Resolve against declared kinds using the shared names parser in gcsas.kinds_line, the comparison and the compiler. Reject unknown or ambiguous readings. Require singular and plural declarations to give identical types. The comparison also permits a forbidden merge in the plural case. With singular wards it rejects the merge until the arrow is reversed, when the malformed rule can disappear without failure. Reconcile all input act IDs with parsed implications and reject unmatched lines. If checking both directions of agent typing is intended, say so explicitly. The one-way Lean premise alone does not require the converse. A shorter paper formulation is “a typed term without _ for each universal variable”.

## Lean scope

The proof root imports the SuperInstance, FullText and Digital.Renaming developments absent from the corresponding main root. The five changed Digital Lean files update source references. No Calculus proof body changed from f08241b. The root also gained CSSN imports. Imp.Terms.over constrains images of agent leaves and one controls identification. Contract.WellFormed.superInstance derives coverage of a foreign effect under formal well-formedness assumptions. The definitions and proof do not certify the English parser. Digital.Renaming transports runs via the pulled-back world under the setting hypotheses. The atomic transaction safety argument uses volition_guarded_safe for the projection. None of these results checks the Python role search, the particular compiled fixtures or phone execution. No extra theorem is needed for a source-reference change. Remove the unused lams and epss simp arguments in Realising.lean if still unused on rebuild.

I reran the Python comparison tests and the 194 Calculus and 13 Digital table rows on verified source snapshots with local revision labels. These check quotation and sentence correspondence. The [earlier CI job](https://github.com/EShapiro2/Lean-Grassroots/actions/runs/52780072313/job/163366417571) passed the build and 198 selected axiom checks, restricted to propext, Classical.choice and Quot.sound. Lean Paper T3 reports 230 at f4ac4392. The [new CI job](https://github.com/EShapiro2/Lean-Grassroots/actions/runs/52792315842/job/163408452818) ended in failure without recorded steps or a usable proof log. Local check.sh passed the Python tests then stopped at missing Lake (127). **230 remains unverified.** Rerun that job. There is no evidence here of a failed proof.

## Join, 14 and release checks

**Join input provenance closed.** I applied the [pinned patch](https://github.com/EShapiro2/GLP/blob/1e661b1374662d37473150478120213c1e91340b/programs/tests/vglp/cvgi/inputs.patch) to GLP `5dc43c1f62d6013cabbe538040f5939abf6319fe`, expanded the digital tree and ran term.sh with cvgi.py. Organisation, Constitution and Disputes matched the three submitted terms byte for byte. The Organisation SHA-256 is `aed141f403c7358da1652b8c889d9047b2d9b1f19ad88f426145a6e27f604a83`. The earlier two unrecorded field edits are no longer required. I repeated the three comparisons for the newer GO fixtures. All match, with Organisation SHA-256 `ccbefcf35e205672d9fb612d15179511aa0a819416cb883ee2283a290dcc2ee3`. Automate this byte comparison.

**Organisation person checks partial.** The separate GO update `3f08f7c356e65da25d089108199f5c5239bd171b` adds just the missing Bob person condition to the three tested bodies of Join, Leave and Vote. The ward controls fail there. These tests are absent on the submitted and plays digital-revision snapshots. Bring the correction into the canonical inputs and run all three substitutions there. [traces.py](traces.py) also checks the Join target, vote cleanup and both immediate and post-Leave replay on the submitted abstract and digital expansions.

**14.** I emitted fresh terms with the GO compiler from the revised digital expansions. [link.py](link.py) tests the generated Rendezvous rules 30 and 31 over 128 combinations, serial competition, expiry between acceptance and exchange, cleanup and replay. Removing the issuer exclusion lets the issuer reserve the link while the distinct-party exchange cannot finish. Keep that condition. A separate control uses a link registered to person A at server D and a distinct ward B who knows D. The new term refuses B. The older [cascade fixture](https://github.com/EShapiro2/GLP/blob/ab550af2b1053c9f38db27ac91dfbc0490ee20e4/cascade/Rendezvous/ivmat-program/rendezvous.term) and [GO fixture](https://github.com/EShapiro2/GLP/blob/7bcb8dc58cfb160f658caa37cec3209712a5429d/programs/tests/vglp/cvgi/rendezvous.term) allow presentation and then issue an address. Regenerate the fixtures and downstream programs together and require this negative case before release.

This is a finite sequential test of bodies and updates with prerequisites and will supplied. It does not model concurrent transactions, the transport or the Dart runtime. The earlier scene assertions stand. Code T51 reports forwarding the request to identify the waiting person and step on timeout. No live app, timeout or Dart run was verified here.

**16 remains open.** With person facts supplied, [traces.py](traces.py) still demonstrates delivery from a second directory after use through the first, and delivery after expiry from one directory, in both modes. Subsequent use fails. The fault is stale delivery. The proposed single durable reservation per (issuer, link), set atomically on either supply and independent of directory, mode or email, handles reuse across directories. Validate freshness at supply and lookup and prevent stale handoff if delivery is a separate step.

**15 remains open.** Both Auctions redeclare is_at via Local Overlay and Place. Drop direct Place if the inherited interface suffices and the undertaking change is intended. Rerun both C3 checks. **10 remains pending** approved publication. The inspected public Digital PDF and spheres snapshot still lack revised checks. Include the issuer exclusion in the spheres release check. Earlier bounded closures of 7 and 11–13 stand.

## Reproduction and source record

Use trusted local checkouts, Python 3 and enabled assertions. In each generated sphere copy the selected logic pragmas into gr with the contract filenames, omit suspended Relay and run tools/origins.py, which invokes gcsas. Run the plays with the digital tools in that expansion. For the controls use the command lines in the accompanying scripts. roles.py and probe_363.py deliberately exit nonzero when they expose a missed case. For link.py use the fresh term first and each old fixture second. The tests are synthetic and contain no source snapshots.

| Source | Earlier submission | Reviewed submission | Active at comparison |
|---|---|---|---|
| GCC revision | `568615b4ad0d224be47e68ca2c63593b654215d9` | unchanged | `a7a470127651d24cf8b1ad5cff742b238e149312` |
| Digital revision | `6c74619a5aad1833b485873e5d4cf514ec6c29ed` | `3974f163c8e8dd55a207cdb84aed6a9cdaf2a099` | same |
| Lean claude/project-thread-blkq6m | `f08241bcfa59391756ddc26a17031719c663e372` | `f4ac4392ab8fa23d02a8b4b835cf41a4cb311d86` | same |
| GLP calculus-revision | `f4f60fc2a3879e73d67657775590e62a42642a97` | `9efe6e87299c725e5cd9ab42130067184873586e` | `d45c5d750d4cf15e61e02e38c2698d3f09bf2ab1` |
| GLP digital-revision | `19720935210ae10442dd4803af615ead7b90d783` | `e1da192cf0abb01c1f8ecdfc26bc71796c33ac97` | `68e8e821e68e31f45dcd0c876a51fdc4df7f04ab` |
| GLP claude/project-thread-2rzqab (GO) | `1e661b1374662d37473150478120213c1e91340b` | separate GO update above | `7bcb8dc58cfb160f658caa37cec3209712a5429d` |
| GLP code/rendezvous-use-link | `ab550af2b1053c9f38db27ac91dfbc0490ee20e4` | unchanged | same |

The pre-play control is GLP `a21a9e985841efbf6795e4f0ae27449d86b9752a`. Both later GLP revision heads add the plays without changing contracts. The focused GO comparison from `a0d838f610df3aa12d53673a2067a9368b0f8351` leaves the relevant compiler and fixtures unchanged. Additional baselines were Lean main `b8ca349284ca8f125a35afd111b62264b5a41630`, GLP spheres `e3b7282394bfbfb97811742ae74a516e23dda1ae`, papers `9abbc1f3b8c8c2832c755a80803c73597aec24d9` and main `4969091420a849872e5fbd858073bd07b15ce812`. These are scoped comparisons, not builds of those branches.
