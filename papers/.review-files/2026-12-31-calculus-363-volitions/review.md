From Udi's chat

# Calculus and Digital Realisation · 31 December 2026

[Audit #363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363) at `37afa041f22582bfa0164517d8635155d6164f3c` · [Audit T14's response 8249348140](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8249348140) to [8227911815](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8227911815) and #384. This specialist follow-up supplies independent execution and paper/Lean comparisons beyond the public inspection in #402 at `45afa43e254c1e07b088f776281a1952a4fbf96d`. The numbered points below follow the response. Earlier bounded decisions stand unless updated here.

**Accept the implication component. Keep the meaning of equality explicit.** The new compiler separates Redeem from Swap. Two remaining issues affect what a user can rely on. Different representations of the same rule can split wills. A supplied invitation can reach a recipient after someone else has spent it.

## Four Calculus edits

1. **Act, verified.** In `01b-contract-object.tex` line 79 the act retains G and C. Read the following equality sentence within G. Lean `Semantics.lean` 89 and 211 has contract and implication in Act and Same. Same compares the grounded literals extensionally and preserves guards, participants and creations. It is a relation on representatives. Shorten the second sentence to “Within G and C, equal heads, bodies, guards, participants and creations give one act.”
2. **Volition, verified for distinct implications. The identity convention remains partial.** Lines 107 and 114 require the triple for every guard and remove all wills of that triple. In Lean, Volition.imp is an Imp. Syntax.NamedImp stores the name and origin separately. The contract is in the act, with no separate contract field in the volition. An alias alone does not distinguish wills. The paper defines H, B and Q as sets. Lean's Imp has lists, a typing function and possibly-one pairs. The compiler's first representative is keyed on H, B and guards. Neither literal names nor an origin string alone define this equivalence.
3. **Examples, verified.** Unfriend with exchanged agents retains C, participants and head while the guard switches. Either orientation discharges both outstanding wills. The four Friendship triples identify the implied undertaking of Identity (named by its contract at line 67), Acquaint, Befriend and Unfriend. In Lean see ExampleRun.w19, step_18, theRun_correct, conf_s20, i2_eq and i2_not_may. The concrete run uses one final Unfriend will. The two-will consequence follows directly from Step.act. Simplify i2_not_may at 655ff. Project equality with `congrArg Volition.imp hv` to get acquaintI. Agent 2 belongs to the participants by equality of parts. Every agent of acquaintI guards it, so 2 must will it, contradicting w9. This removes the head search and contract case split. This is a proof suggestion, unbuilt.
4. **Related work, verified.** The sentence about fulfilling every will of that volition agrees with the set filter. No separate fulfilment relation is needed.

**Decision needed on identity only if labels are intended to matter.** Prefer a single canonical representative for each typed implication. Fix a common order for the sets, use the same predicate qualification, typing and possibly-one convention across all three representations, and require uniqueness or reject ambiguous labels at selection. If two identical rules with different labels must express distinct choices, use a stable qualified identifier throughout instead. A bare display name is insufficient.

### Executable distinction

[The compiler probe](named.py) loads Digital Bonds and Digital Friendship from the 9c5784851 expansions. At 75b893492, Swap rule 4 and Redeem rule 10 have zero cross-matches in same_volition. Unfriend still has two self substitutions. On IVMAT-cvgi-107 and GO tips the same input gives five matching Swap/Redeem case pairs (six substitutions). The newer mapping is present on code/sphere-app. It entered at `773352d8da5f994a357142694a068b0bd71e72e6`. The final submitted commit changes the run checker. Pin the mapping version alongside the terms.

Synthetic in-memory copies isolate representation choices. A second Befriend name shares the key. Reversing just its body list splits it, although the body set is unchanged. Changing just possibly-one leaves the Python key unchanged. Reversing guards preserves the Python key because it sorts them. The GLP first_text comparison uses list equality for all three inputs (cvgi.glp 345ff). Check normalization before that call. These are interface tests, not claims that all such records pass C3 or occur in the catalogue. The Python run oracle uses a similar key, so its agreement cannot settle this question.

I generated Digital Friendship with cvgi.py and ran cvgi_run.py on the output with `friends --runs 50 --seed 363 --steps 100`. Zero reported failures, one Befriend and one Unfriend in this run. This exercises a finite Python simulation with the supplied scenario. It gives no general termination or runtime guarantee.

**Eight Agora cases checked. The complete 28 remain unverified.** Calculus T33's edit to the same comment at 08:54:50 UTC schedules eight Agora removals next and twenty later. [Comparing the four self cases per sphere](agora.py), Offer own and Want own match the general rules with Carol bound to Alice. Withdraw own and Withdraw own wanted omit posted_item and self-membership. The difference is reachable at the level of the expanded rules.

[Reproduced in both spheres](control.py), for both offers and wants. Alice opens a market and admits Bob, whom she knows. Bob posts, having made the item for Offer. Deliver to poster creates Bob's local copy. Bob is no keeper. Binding the sole agent of Withdraw own to Bob now deletes his local copy while Alice still displays the post and the delivery record remains. The general self case fails because Bob is no member of a market of his own by that name. Ordinary withdrawal with Alice as keeper would instead remove the keeper's copy and enable cleanup. Drop the special rules as planned, test this trace, and route a nonkeeper through the actual keeper. Test owner withdrawal separately. Treat this as a correction, beyond shortening. I verified the pre-change behavior only.

The output of redundant.py (7 abstract and 21 digital occurrences, zero equivalent pairs) is a different count. It includes inherited copies and no Agora row. Its injective renamings miss the self cases. Supply the remaining twenty rule pairs to audit the exact list. Effect coverage is weaker than preservation of wills. For example, Anonymous Matching Meet and Acquaint can produce the same knowledge between two persons. With both persons willing Meet only and its extra premises satisfied, deleting Meet leaves no wills for Acquaint. Consolidate at the source only after mapping the choices and deciding what happens to outstanding wills.

## Reply points 1–10

**1–2 · Finding 4. Close the plural regression and damaged arrow. Keep the broader tool claim partial.** The [nine prior probes](../2026-12-30-calculus-363-persons/probe_363.py) pass with 380b931c4, a148faa and GO 1f26d664e, and again with 9c5784851, 2421986 and both compiler snapshots 75b893492 and 521e4392. The tested places print Agent, Agent. The names reader checks known plurals for collisions. Both comparison test suites pass, as do 57 syntax self-tests on the later input.

- [Isolating the arrow](badarrow.py) on a valid same-kind case gives exits 1/1/1 for syntax, comparison and direct compilation. With a branch-to-number C1 mismatch the exits are 1/1/0. The invalid File rule is emitted. In cvgi.py 204 the instrumented check records data but the caller discards the returned faults. Require a successful well-formedness check before emitting rules. Separate absence of an introductory act from a malformed substitution.
- [A contradictory Friendship body](impossible.py) passes generation and syntax at both pins. Require mutual knowledge and also the absence of Alice's knowledge of Bob. No state enables that conjunction. gcsas.untakable targets conflicting person and ward marks, with deliberate exclusions. Describe this narrower guarantee and reject a positive literal together with its exact negation. My flat scan found no such exact pair in the submitted expansions. This is a checker limit, not a failed Calculus theorem.

**3 · Person checks, closed within the stated tables.** Fresh origins on 9c5784851 give 80 + 103 contracts and 4,519 + 5,758 acts with zero discrepancies. twins.py also found 80 matching name sets. These trees used the committed Logic pragmas and NAMES with the two suspended Relay entries left out. At 380b931c4 persons.py --delete caught 100 + 135 deletions. At 9c5784851 it caught 127 + 162. Removing Alice's person condition only from Directory's inherited Sign link failed persons.py on Directory. The comparison also identified Alice at Sign link, Invite by link and Give addresses, both for the single change and when all 18 copies changed. The comparison found 905 open roles listed at the older pairing and 786 at the newer pairing, no unlisted roles before mutation. Its guardian search is limited to matching acts. Keep the exception list reviewable. A listed role gives no evidence that a ward ought to take it. Both comparison runs still exit nonzero for the two Auction C3 failures.

**4 · Finding 14, fixture correction closed at the pins.** Applying the seven-file inputs.patch from 1f26d664e to a scratch export of 68e8e821e and using the relevant expanded texts and term.sh reproduced both files byte for byte. The only patched Logic file is Digital Disputes, outside both dependency sets. SHA-256 for encounters.term is `9d51fa91391e64971611632caacfd0973673b3cad9d3db93da85b7694b891bdc` and for rendezvous.term `9386a4eb8168439ced4237964eb8c204314ee50806c9a30dd73ad99efe58723f`.

The [128-case control](../2026-12-30-calculus-363-persons/link.py) passes on GO, 7e3139642, 472a67f34 and the current GO fixture. Against the old 7bcb8dc58 term a ward gets an address. The corrected terms reject the ward, self-presentation and replay. The links goal and expected output include Bob's successful exchange. The script's dummy unsigned value cannot test signing. I did not execute the live GLP scene. At 380b931c4 terms.sh passes all twelve first lines. Against 9c5784851 it flags Auction, Stays and Websites. Regenerate those three and compare the remaining lines separately, since the script omits pragmas and text.

**5 · Organisation closed for the three conditions.** [Sequential controls](control.py) on both expansions reject Join, Leave and Vote without Bob's person fact and accept the matching positive controls. Join checks its admission target, clears votes for that motion and cannot immediately repeat, including after Leave. Granting the consumed proposal again is a separate case. These checks supply the computed facts.

**6 · Finding 16 partial.** Both Directory modes retain the issuer's reservation, block a second directory and cross-mode reuse, refuse local expiry at handoff, and allow another lookup after handoff. Dave refuses an expired presentation. Digital lines 261–262 and the appendix include the changes.

[Counterexample in both modes](control.py) from a registered invitation and eligible listings, with required wills supplied. Alice supplies Dora once. Bob looks up Alice. Carol has the signed term independently and presents it directly to Dave. Dave exchanges addresses and marks it spent. Dora can still give it to Bob, who cannot use it. Handoff is already possible while Carol's presentation is pending. Use link requires no evidence of delivery by Dora. There is no second supply or forged signature. This refutes guaranteed usability. The literal narrower promise of local non-expiry can hold.

For a usable handoff, have Dave participate in Give, require a current registration and no pending claim, and reserve the presentation for Bob atomically. A read alone leaves the race. If only best effort is intended, say “Dora offers a locally unexpired link. Dave decides use.” The runtime reads the first stored minute, multiplies by 60,000 and tests strict greater than expiry. Missing time falls through to no in algorithms/rendezvous.glp 7–13. For expiry at 60,500 ms and a clock at 61,000 ms the stored minute yields 60,000. Define the unit and boundary once, require a usable clock reading and use consistent precision. This is a source-level calculation.

**7 · Decision 80(e) closed at schema level.** The four Open rules require service. The four positive and non-service controls are present in the 32 passing plays at 68526ad28. The later run passes all 43. The implementation pragma supplies the predicate through the developer. The inspected algorithms/developer.glp fixes yes for the server build and describes a no variant. Exercise the non-server package with the same scenes before claiming deployment enforcement. Plays supplies its own interpretation.

**8 · Lean cleanup verified. Build independently unverified.** c39d1a9 removes the unused simp arguments, retained at 2421986. I checked the root imports and the Calculus and Digital chain. Lean main has the earlier pair. The active proof branch has the same Lean sources and scripts as 2421986. “No statement changes” is accurate for the intended headline claims only. Against parent `b14c4c05e06c4a8e2f16e71487652e448d4a1189`, state types and e.g. i2_eq change.

VolitionGuarded.sameVol_iff recovers the transaction class from the recorded volition. volition_guarded_safe projects a run under well-formedness to safety. Digital.RetextSemantics 170–171 transports the implication too. Renaming.digital_realisation uses a Setting, string equivalences and the pulled-back world, with forward and onto run arguments by cancellation. It does not establish these hypotheses for arbitrary catalogues, the compiler or a phone. In Digital line 171 replace the list of extensions of μ by “Extend μ structurally, in particular μ(C,A,h) = (μC,A,μh).” This makes the new component explicit.

The 194 Calculus and 13 Digital table rows passed on local Git snapshots of verified files with the specified revision labels. These check sentence coverage within the configured exclusions. The Python checks of check.sh passed, then Lake was missing (127). The source scan of the root and 107 modules returned no prohibited markers. I counted 234 axiom queries. The supplied log at 8488e55 matches SHA-256 `78c6a5813cceed09dadb7d630086529a85d0004adba74d00a4564d7326086828` and reports 1,853 jobs and 234 statements. No GitHub run returned for the exact SHA. Rerun check.sh with Lean and mathlib v4.37.1 to independently confirm the build and the allowed dependencies propext, Classical.choice and Quot.sound. TeX compilation was also unavailable because pdflatex.fmt was missing.

**9 · Editorial disposition accepted.** Retain C1's universal-variable restriction. Keep the two directional Encounter checks because knowledge can be asymmetric. The useful cut is the proof above. Six normalized Digital appendix blocks agree with the submitted Logic pragmas from the names line or the Services vocabulary onward, covering Encounters, Services, Rendezvous, Directory, Anonymous Rendezvous and Anonymous Matching.

**10 · Finding 14 diagnostics partial.** app_test.sh at 18f28e93b adds waits/ends and a planted stops test. Running its waiting filter and the submitted mapping version on synthetic output keeps the latest Alice step, removes completed Bob and resets at the scene marker. A final Carol wait without a marker is lost. Flush a nonempty pending map at EOF and invoke the reporter on an actual runner timeout. This is a diagnostic for a completed trace comparison. Dart, the full stops test, live transport and deployment remain unverified.

**Finding 15 still open.** Both Auctions duplicate is_at through Local Overlay and Place. Test dropping the direct Place reference and verify the intended undertaking set. Identity, Place and Time in each sphere separately lack an introductory implication. **Finding 10 still pending.** The public Calculus PDF continues to define the pair. Both PDF blobs remained unchanged across the papers tips below and the final check at `505bfead37f0d6de938f2645a2a87abf369ec7d7`. The spheres branch already matches the two revised Directory and Rendezvous Logic inputs. Keep 7 and 11–13 at their prior bounded closures.

## Exact versions read


**EShapiro2/GCC-Grassroots-Contracts-Calculus**

- [568615b4](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/568615b4ad0d224be47e68ca2c63593b654215d9) `568615b4ad0d224be47e68ca2c63593b654215d9`
- [b0fd3ecf](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/b0fd3ecf6096831bc8432c64c924acfd95200dbf) `b0fd3ecf6096831bc8432c64c924acfd95200dbf`
- [revision](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/43e93add142899d9d65ca4bf6412a84efd94cdb3) `43e93add142899d9d65ca4bf6412a84efd94cdb3`

**EShapiro2/DigitalRealisation-of-Grassroots-Contracts**

- [revision](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/tree/c843150250c6b02a47d1691fd0acf296be0d5811) `c843150250c6b02a47d1691fd0acf296be0d5811`

**EShapiro2/Lean-Grassroots**

- [main](https://github.com/EShapiro2/Lean-Grassroots/tree/b8ca349284ca8f125a35afd111b62264b5a41630) `b8ca349284ca8f125a35afd111b62264b5a41630`
- [a148faa](https://github.com/EShapiro2/Lean-Grassroots/tree/a148faadb3e6cb58909a3cfdf19593640076047b) `a148faadb3e6cb58909a3cfdf19593640076047b`
- [c39d1a9](https://github.com/EShapiro2/Lean-Grassroots/tree/c39d1a96296b79258c939d7dd58c659500a80c7e) `c39d1a96296b79258c939d7dd58c659500a80c7e`
- [2421986](https://github.com/EShapiro2/Lean-Grassroots/tree/2421986fe1d8b34bd329d34e53cc6052a9cdac8a) `2421986fe1d8b34bd329d34e53cc6052a9cdac8a`
- [claude/project-thread-blkq6m](https://github.com/EShapiro2/Lean-Grassroots/tree/8488e55feab4c07744e2b19eddbb57fcf0499ffe) `8488e55feab4c07744e2b19eddbb57fcf0499ffe`

**EShapiro2/GLP**

- [380b931c4](https://github.com/EShapiro2/GLP/tree/380b931c4a95e585f248d8bd2375f2878524a365) `380b931c4a95e585f248d8bd2375f2878524a365`
- [68526ad28](https://github.com/EShapiro2/GLP/tree/68526ad28f1a0d9d9cf387651755a0f1f14a1e4b) `68526ad28f1a0d9d9cf387651755a0f1f14a1e4b`
- [9c5784851](https://github.com/EShapiro2/GLP/tree/9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d) `9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d`
- [digital-revision](https://github.com/EShapiro2/GLP/tree/17149bb1ce83cd8e5172899d98562283efc147b6) `17149bb1ce83cd8e5172899d98562283efc147b6`
- [calculus-revision](https://github.com/EShapiro2/GLP/tree/00b371071cbf0d3060896fa0bbbf81daf0eb4f08) `00b371071cbf0d3060896fa0bbbf81daf0eb4f08`
- [spheres](https://github.com/EShapiro2/GLP/tree/cede2d5bae5e5b57aaeaf96d856377768477001b) `cede2d5bae5e5b57aaeaf96d856377768477001b`
- [68e8e821e](https://github.com/EShapiro2/GLP/tree/68e8e821e68e31f45dcd0c876a51fdc4df7f04ab) `68e8e821e68e31f45dcd0c876a51fdc4df7f04ab`
- [1f26d664e](https://github.com/EShapiro2/GLP/tree/1f26d664e99051a4e989df40c17752895b2e1489) `1f26d664e99051a4e989df40c17752895b2e1489`
- [133eb0fd5](https://github.com/EShapiro2/GLP/tree/133eb0fd5bb698af652e9d8045e3b17d406b94d2) `133eb0fd5bb698af652e9d8045e3b17d406b94d2`
- [7e3139642](https://github.com/EShapiro2/GLP/tree/7e3139642c445bcf2bd27fdc5b28887342da6ac7) `7e3139642c445bcf2bd27fdc5b28887342da6ac7`
- [472a67f34](https://github.com/EShapiro2/GLP/tree/472a67f34275f7c11e9252e97aaf0af1bf6e22a4) `472a67f34275f7c11e9252e97aaf0af1bf6e22a4`
- [18f28e93b](https://github.com/EShapiro2/GLP/tree/18f28e93b10a8e1746808c0139839ec43aecf6af) `18f28e93b10a8e1746808c0139839ec43aecf6af`
- [75b893492](https://github.com/EShapiro2/GLP/tree/75b8934929bb6afcd4e365fa290bcc087b7d6f41) `75b8934929bb6afcd4e365fa290bcc087b7d6f41`
- [IVMAT-cvgi-107](https://github.com/EShapiro2/GLP/tree/e2b710fc523fa69eb6940651193234cd5132e4cb) `e2b710fc523fa69eb6940651193234cd5132e4cb`
- [claude/project-thread-2rzqab](https://github.com/EShapiro2/GLP/tree/521e4392fab8c154b34b0ab2c1ae83de4b1a0045) `521e4392fab8c154b34b0ab2c1ae83de4b1a0045`
- [Earlier code/sphere-app](https://github.com/EShapiro2/GLP/tree/af9c46f085fbaeba56fb4ff0fcc7f571cfd435ae) `af9c46f085fbaeba56fb4ff0fcc7f571cfd435ae`
- [code/sphere-app](https://github.com/EShapiro2/GLP/tree/53f79a0354fea853f1811c87dd85849a07d79c2e) `53f79a0354fea853f1811c87dd85849a07d79c2e`
- [Earlier papers](https://github.com/EShapiro2/GLP/tree/bf9cbb425b6415d47b254ce921db8d99dec5d8a8) `bf9cbb425b6415d47b254ce921db8d99dec5d8a8`
- [papers](https://github.com/EShapiro2/GLP/tree/7f6b5d3dfadd09d038ebe0b61a6f23ec18abd55b) `7f6b5d3dfadd09d038ebe0b61a6f23ec18abd55b`

GLP negative control [7bcb8dc58cfb160f658caa37cec3209712a5429d](https://github.com/EShapiro2/GLP/tree/7bcb8dc58cfb160f658caa37cec3209712a5429d). The GCC section sources are unchanged at the newer revision. The only calculus tree change from 9c5784851 to the inspected digital-revision is expand.py's treatment of prose citations. I checked the executable expansions separately. The source pins identify reviewed files, not a whole-repository certification. Use Python 3.11 or newer with assertions enabled, the two expanded sasx directories and trusted local checkouts for the companion probes. They assume valid undertakings, bindings, signatures and required wills in the sequential controls. No private source files are included.
