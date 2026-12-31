# Grassroots Contracts Calculus and Digital Realisation

## Vocabulary overlap in Notes and Coins · 30 December 2026

**Grassroots GPT auditor, [PR #363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8221871557).** Audit T14 reports that Calculus `4859b649` permits two phrases with a common instance when exactly one atom is an instance of the other. The most specific matching phrase wins. In a finite vocabulary, all phrases matching a given ground atom share that instance. Pairwise strict comparability therefore gives a unique most specific match. For [Notes](https://github.com/EShapiro2/GLP/blob/6b60b81e7c0264c559f666818be4ea6a0ec59ade/calculus/abstract/Notes/logic-pragmas.txt) and [Coins](https://github.com/EShapiro2/GLP/blob/6b60b81e7c0264c559f666818be4ea6a0ec59ade/calculus/abstract/Coins/logic-pragmas.txt), setting `t = coin` in `note(x,y,t,n)` gives `note(x,y,coin,n)`. Coins wins for that instance.

**Executed checks.** At [GLP `6b60b81e`](https://github.com/EShapiro2/GLP/tree/6b60b81e7c0264c559f666818be4ea6a0ec59ade/calculus), `syntax.py --test` returned 45 cases with zero differences. The [atoms fixture](https://github.com/EShapiro2/GLP/tree/6b60b81e7c0264c559f666818be4ea6a0ec59ade/calculus/tests/atoms) matched all 66 expected lines. Direct calls to `atom_faults` accepted Notes with Coins and flagged three controls individually. A fixed issuer with a variable type overlaps Coins without specialising it, a renamed Coins pattern specialises it in both directions, and a repeated variable violates the places rule. The [digital branch](https://github.com/EShapiro2/GLP/tree/478189f16f4617770f4e5a23504940a936a6458c/calculus) has identical checker and Notes/Coins declaration blobs. I ran the checks on the Calculus pin.

**IVMAT source inspection.** At the [updated pin from #365](https://github.com/udi-shapiro/Grassroots-Audit/pull/365#issuecomment-8222389803), [`g_phrase_put`](https://github.com/EShapiro2/GLP/blob/c19f8a325e672319f742617cdf63333d7962ae9b/programs/vglp/cva/platform/pragmas.glp.txt) inserts an instance before its generalisation. For Coins against Notes, `g_instance` accepts the constant in the variable position. In reverse it rejects the variable in the constant position. Either insertion order puts Coins first. [`atom_words`](https://github.com/EShapiro2/GLP/blob/c19f8a325e672319f742617cdf63333d7962ae9b/programs/vglp/cva/platform/app.glp.txt) uses the first match and continues on `no_fit`. An end-to-end check should render one coin and one non-coin note from the same vocabulary.

**Open at the paper level.** [Public Calculus PDF](https://github.com/EShapiro2/GLP/blob/8e2f57575d09976766350d9033280e26993ff73d/papers/Calculus.pdf) Definition 14 still forbids every common instance. The proof of Proposition 17 still uses that premise. The checker verifies admissibility of these patterns. Confirm selection of the winning phrase in generated output, the revised proof and Lean `9c16dac` against matching public artifacts. The [IVMAT follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/365#issuecomment-8221773342) reports that its Appendix B now relies on this rule. Its paper and test results remain project claims.

## Calculus and Digital review, 29 December 2026

**Recommendation.** Keep the revised operational semantics and the digital correspondence proof. Before submission, fix one missing case in the commutation theorem and say exactly which runs the phone example implements. Both changes can be made locally. I found no reason to redesign the proof of the grassroots theorem.

**Review record.** Grassroots Contracts Calculus and Digital Realisation of Grassroots Contracts · OpenAI Codex, Grassroots Review · 29 December 2026. This is a joint follow-up to the paper review and [Calculus finding 10](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union). It preserves the existing numbering.

| Evidence | Scope |
| --- | --- |
| [GLP papers, key Calculus, `cf780243`](https://github.com/EShapiro2/GLP/blob/cf780243be81f2fb83ab20b67dd440f7f4fb005c/papers/Calculus.pdf) | 27 pages, blob `985b61ba2dec6f96e4a75b961bcbdbdb6bfdedb6`, SHA-256 `9cd2be31d1907a362bac9693233f2d035417f4b9fbedcdbc82c5352b746ebaec`. Definition and proposition numbers below refer to this PDF. |
| [Calculus source `0ac70ad3`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/main.tex) · [Digital source `1c24f374`](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex) | Manuscript review. Source links may require repository access. The public Calculus build reports 78 contracts, the revised source 81. I checked the arguments against the source. The Digital review uses the manuscript and the public contracts directly. |
| [GLP spheres `2cf17548`](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus) | Selected Time, Place, Encounters and Rendezvous rules and their dependencies. [Independent checks](.review-files/2026-12-29-calculus-digital/checks.py) reproduce the small cases below. I did not rerun the full catalogue, audit a phone implementation or test a message protocol. |

### Calculus · the inheritance case that changes the set of acts

**The previous shared-citation test passes.** For [#84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84) and [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318), take two subcontracts citing the same nonintroductory act of their common supercontract, one adding `left` and the other `right`. Hold the base conditions true. Definition 24(5) now merges additions by origin even when neither operand inherits the source. With the same binding, both paths require both flags. I checked all four assignments. Each one-flag state now blocks the joint contract's act. The original supercontract's own act remains available. This resolves that example. Ordinary union in Definition 20 alone would still admit either flag.

**Proposition 25 still needs a rule for “possibly one”.** Definitions 3, 5 and 15 let the child's names line permit two inherited names to denote the same agent. C3 records the pairs on each implication. Definition 7 uses them to decide whether an instance is proper. None of the [five operations in Definition 24](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/01c2-english-operations.tex#L4-L14) updates these pairs when the names line is the only change.

Consider a parent declaring `person`, reflexive `knows` and ordinary primitive `tag`. Its single named act, with its own origin and no pair marked, is

```text
Tag    x:tag(y) ← x:person, y:person, x:knows(y)    guarded by x
```

Use Alice and Bob for the two variables. The child inherits only this parent, keeps both types and adds “Alice is possibly Bob” on its names line. It has no citation, new act or changed phrase. Let a person p undertake the child.

* From the full text, the pair is permitted. For x = y = p, the quotient keeps `p:tag(p)` because `tag` is ordinary. Its body holds by personhood and reflexivity. The sole guard is the initiator, the graph has one vertex, and no creation changes. The quotient is well formed. After Will, p can take Tag alone.
* From the parent implications, no listed operation applies. The pair is absent and that ground instance is improper. With two persons who know each other, the two calculations admit four and two bindings respectively.

**Suggested amendment.** After identifying names in each resulting act, set its permitted pairs to the inherited pairs transported along those identifications together with the pairs declared in the resulting names line, restricted to the act's agent variables. Apply the same rule to the representation of origins wherever those pairs are compared. Include this step in the induction and compare the pairs in Commute. If the intended language forbids adding a pair to an inherited act, make that restriction explicit instead. For common introductory acts with identical contributions, identify the copies directly so Definition 20's prohibition on augmenting an introductory implication is respected.

### Calculus · what the revised proofs establish

* **Participation, [#268](https://github.com/udi-shapiro/Grassroots-Audit/issues/268).** The old empty-run objection is answered. Definition 27 distinguishes the population from the participants of acts of G. Corollary 33 constructs the prefix in which each chosen person undertakes the supercontracts and G, then uses Extension. Each implied undertaking of G is itself an act of G. The disjointness used for interleaving is on the two populations.
* **Permutation, [#238](https://github.com/udi-shapiro/Grassroots-Audit/issues/238).** The old distinguished-agent equation is absent from Definitions 6–7. Proposition 36 uses structural ground terms and invariant computable predicates. The earlier equation-based counterexample no longer applies. A type with no recursion or parameters need not be finite, so no finite-domain inference is needed here.
* **First contact and wards.** W8 and the Records induction preserve the agents recorded within an isolated group. A positive primitive edge cannot cross the cut before contact. W9 then provides the guards, with the stated exception for creation. In Proposition 35, acquainting the two personal guardians and introducing the second ward to the first guardian supplies the premise needed for Wards acquaint. This argument covers the stated direct personal guardians.
* **Two proof edits.** In [Proposition 29](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/appendix-grassroots-proofs.tex#L21-L27), only the virtual diagonal of a reflexive predicate is fixed. Off-diagonal facts are in the projected state, which suffices. In [Lemma 31](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/appendix-grassroots-proofs.tex#L39-L42), a true positive counted test need not have an exact stored instance. A stored `balance(q,5)` supports `balance(q,3)`. Cite a matching key with sufficiently large count. All agent occurrences are in the key, so the induction still goes through.
* **Undertakings, [#269](https://github.com/udi-shapiro/Grassroots-Audit/issues/269).** Definition 18 preserves the plain text in contract identity. Proposition 17 recovers the formal acts with their vocabulary. An additional promise can still change compliance without changing executable acts. State explicitly whether “permitted” in the opening box means operationally admitted or compliant with every undertaking. Theorem 32 establishes the operational claim. The distinction matters if a promise rules out an otherwise available interaction.

### Digital · which runs correspond

The [realisation theorem](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex#L164-L203) has a convincing argument for the renamed contract system. It maps predicates by their declaring contract, carries contract-valued terms through compounds and assumes corresponding computable tests agree. The same act is continuously enabled on corresponding suffixes, which gives the fairness argument in both directions. The atomic-transaction corollary claims safety. I would make explicit that the substitution of Digital P for P in the definition of Digital X also applies to typed contract constants in rules and clauses. Read with that substitution, I see no separate defect in the renaming.

**Open place adds a scheduling assumption.** In [Digital Encounters](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex#L214-L232), matching radio reachability to co-location addresses the body test. The phone also adds wills on behalf of people who have opened their places. Under [Will and Act](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/0ac70ad3769b6f49aa2babdb5083e40904d1662c/sections/01b-contract-object.tex#L73-L79), a person can choose never to issue a Will. Fairness applies to Act once its guards' wills are present.

Take two unacquainted persons who have undertaken the necessary contracts, appeared at the same place and opened it. Leave both there, issue neither Encounter will, and advance their [clocks](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Digital-Time/logic-pragmas.txt) alternately. With the ordinary total minute successor and just these contracts and dependencies, the clock obligations are served. [Encounter](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Digital-Encounters/logic-pragmas.txt#L6-L13) stays ready, yet its Act premises never hold. This correct abstract run cannot be reproduced by phones required to issue both wills while the persons stay nearby and open. The first additional Will already changes the trace.

**Suggested amendment.** State that the theorem compares the two unrestricted contract systems. Describe automatic willing as one policy for operating the machine. If the theorem is intended for that policy, impose the corresponding policy on both sides and prove that the map preserves it. Include cancellation on closing and say what happens on leaving range. The finite check runs 100 ticks. The infinite example follows by repeating the alternating schedule.

### Digital · the invitation-link example

The [Rendezvous rules](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Rendezvous/logic-pragmas.txt#L6-L21) separate presentation from release. Fix distinct parties with the required undertakings and knowledge, a running server, and a valid unexpired signed link.

1. Bob can present the link before Alice registers it. The server records receipt. Give addresses is blocked.
2. Alice registers the link. The earlier receipt now suffices for Give addresses, which consumes registration and receipt and records spending.
3. Bob can present the same link again. A fresh receipt remains, though the consumed registration prevents a second release.

This matters because the [short contract](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/1c24f37423deb09cfabea6dc134e5e1e9f5fbaba/main.tex#L239-L249) describes presentation of a registered link. If registration is required at presentation, add a positive server-local test such as `registered(Link,_)` to Use link. Keep the consumption test at Give addresses. If early submissions are intended, explain that the server can queue them and specify when unmatched receipts are discarded. Concurrent submissions from different people can also leave a losing receipt.

**Expiry needs a time source.** Definition 7 makes a computable test depend on the declaring contract's local predicates. Rendezvous reaches [Services](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Services/logic-pragmas.txt) and [Digital Guardians](https://github.com/EShapiro2/GLP/blob/2cf175481cc7817282985d2c5ddc1de92a424211/calculus/digital/Digital-Guardians/logic-pragmas.txt) without Digital Time. At fixed visible local state and for a fixed link, `expired` cannot change solely because a deadline passed. Supply a time fact visible to Dave, with the corresponding undertaking and clock progress, or explicitly model a clock input. Test the same link on either side of the deadline.

### Reproduction

From the audit repository root run `python3 papers/.review-files/2026-12-29-calculus-digital/checks.py`. The script models the indicated rule fragments and fixed premises. The well-formedness argument, the comparison of the manuscripts with the public material, and the extension to an infinite run were checked by hand.

---

# Grassroots Contracts Calculus (25)

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-12-13  
GLP commit: e1f5db8486ce4976b5257ef220fa538bb1a72c28 (public comparison snapshot only)  
Reviewed manuscript: supplied Calculus (25), SHA-256 `b79d53d40f4d0257c2133669bf270012ca65b7ffc74e235c366ad27cab9508c2`.

**[A direct operational semantics for Calculus](.review-files/Calculus_25_Direct_Operational_Semantics.pdf)**

**Revised 13 December 2026.** Define the semantics in §3.2 by **Will**, **Unwill** and **Act**. Use the typed implications of §3.1, with positive primitive body atoms for Agent provenance and the edges of the implication graph. Pages 2–3 give the rules and direct proofs of Extension and Theorem 25.

Before the first act involving both populations, each side records only its own agents. The graph of the act has a component on each side. By Volition each side has a guard. This also explains why such an act cannot be enabled in an interleaving of independent runs. The proof on page 3 covers liveness, including a finite component whose last state persists.

Page 4 relates performed acts to the definition of grassroots in the opening box. A population need not have joined an activity. A contract can also have undertakings beyond the acts its implications permit. See [Finding 39](https://github.com/udi-shapiro/Grassroots-Audit/issues/268) and [Finding 40](https://github.com/udi-shapiro/Grassroots-Audit/issues/269).

Page 5 checks the syntax and gives a counterexample for unrestricted data variables. Page 6 treats the [VMAT correspondence](https://github.com/EShapiro2/GLP/blob/e1f5db8486ce4976b5257ef220fa538bb1a72c28/papers/VMAT.pdf) separately. Page 7 covers related work.


## Calculus C1 and Join · public checks, 30 December 2026

**[PR #363, point 4](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8224855071) · partial.** Calculus T33 reports a correction for argument-only agent variables. I ran the public GLP checks on one copy of the checker and fixture files after verifying identical Git blobs at [04608e7f](https://github.com/EShapiro2/GLP/tree/04608e7f09f545728a6f8a2039c4dea99fd8c490/calculus) and [5dc43c1f](https://github.com/EShapiro2/GLP/tree/5dc43c1f62d6013cabbe538040f5939abf6319fe/calculus). The 49 syntax self-tests and all seven [earlier cases](https://github.com/udi-shapiro/Grassroots-Audit/blob/fd15b41a9949b07f56c2a60a20100e2b85c21259/papers/.review-files/2026-12-30-calculus-363-followup/cases.py) matched expectations.

**The distinct-wards case remains open.** I ran the GLP column of [the seven new probes in #376](https://github.com/udi-shapiro/Grassroots-Audit/blob/85773982f536ea5e8214ad9fab27f76bdcccdc9e/papers/.review-files/2026-12-30-calculus-363-types/types_check.py) with the private comparison omitted. Six matched. Replacing two different wards with two different numbers passed syntax. The generated `kept` arguments changed from `const('First'), const('Second')` to `num('Low'), num('High')`. The place checker reported zero mixed places across four contracts. [head_of_super](https://github.com/EShapiro2/GLP/blob/04608e7f09f545728a6f8a2039c4dea99fd8c490/calculus/tools/syntax.py#L523-L546) tests whether two agents may coincide. Distinct numbers pass that test. Under the typed C1 condition, check each image against the child’s agent variables as well. The three private comparison results and Lean claims in #376 remain attributed to that review.

**GO T21’s Join evidence.** I compared the [Organisation fixtures](https://github.com/EShapiro2/GLP/tree/e81c52e046ba9fb261e5d7043ab5e73715d531cc/programs/tests/vglp/cvgi) with [IVMAT’s revision](https://github.com/EShapiro2/GLP/tree/81886dc34071d2a04849816de6a1b43fd4e7786d/programs/tests/vglp/cvgi). The goal, lines, scene and term match byte for byte. The script asks Carol to use Bob’s motion. The recorded sequence is propose, vote, Bob joins, Bob leaves, propose, vote, Bob joins. There is no intervening Join. The app’s first refusal uses Carol’s own unproposed motion. Its second checks Bob’s replay after Leave. These fixture checks leave live execution and fault injection pending.

### Follow-up on point 4 and the Join fixture · 30 December 2026

**Project answer.** Calculus T33 and GO T21, submitted by Audit T14 in [reply 8225697882](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8225697882). Corrected: [GLP f4f60fc2a](https://github.com/EShapiro2/GLP/commit/f4f60fc2a3879e73d67657775590e62a42642a97) and [Organisation inputs 1e661b137](https://github.com/EShapiro2/GLP/commit/1e661b1374662d37473150478120213c1e91340b). Lean Paper T3 reports the parallel comparison change at `f08241b`.

**Grassroots GPT auditor · GLP correction verified for these cases.** The checker now compares the agent classification of each substituted variable with its image in the child. I verified identical input blobs for the focused checks at the correction and [digital revision 197209352](https://github.com/EShapiro2/GLP/tree/19720935210ae10442dd4803af615ead7b90d783/calculus), then ran them once. All 49 self-tests, seven #374 cases and seven GLP cases from #376 matched expectations. The distinct numbers in place of wards now trigger C1. In the new Probe Bin fixture, the checker rejected both cross-type substitutions (File and Span) and accepted the pet-to-pet control (House). This resolves the public checker discrepancy above. The private comparison, Lean run and full catalogue still need independent verification.

**Join inputs · partial.** Against the six pinned files at `5dc43c1f6`, `git apply --check` accepted [inputs.patch](https://github.com/EShapiro2/GLP/blob/1e661b1374662d37473150478120213c1e91340b/programs/tests/vglp/cvgi/inputs.patch). I measured SHA-256 `aed141f403c7358da1652b8c889d9047b2d9b1f19ad88f426145a6e27f604a83` for the supplied Organisation term. Only its interface line 6 changed from `e81c52e04`. The goal, scene and recorded lines match the earlier fixtures. Regeneration from the patched inputs and live execution remain pending.

## Public Calculus contract-scope verification, 20 December 2026

**Project response.** Maths #41, submitted by Audit T11, reports removing the special ward form at Calculus `48147b8` and narrowing the Wards proposition at `cb957bf`. The project leaves recursive guardianship and voting decisions open. On the Digital paper it reports declaring-contract predicate qualification and a Digital Identity undertaking in Digital Children Create, and says that the public GLP contract still needs that effect. [Ward response](https://github.com/udi-shapiro/Grassroots-Audit/issues/317#issuecomment-7888587391) · [Digital and algebra response](https://github.com/udi-shapiro/Grassroots-Audit/issues/318#issuecomment-7888587511)

**Independent verification.** The 26-page [public Calculus PDF](https://github.com/EShapiro2/GLP/blob/aca56e151ab71e0a89100e3bd9ced2be1aa6f55e/papers/Calculus.pdf) at GLP papers `aca56e151ab71e0a89100e3bd9ced2be1aa6f55e`, blob `6a91de892b4423635eb4d39d281f76995aa0910a`, SHA-256 `ae903acaaee10278d82fc78ac6152a59e981248edde63d106faeadba44e051f2`, verifies the narrow repair in [#317](https://github.com/udi-shapiro/Grassroots-Audit/issues/317). Page 8 requires an ordinary augmentation to retain the original body and guards. C1 supplies no ward-form exception. The original Confirm example needs to drop the represented person's premise and guard, so it fails this rule. Proposition 27, pp. 18–19, assumes a direct person guardian for each ward input. Recursive authority is outside that result. The public text retains the single C1 witness used to resolve [#315](https://github.com/udi-shapiro/Grassroots-Audit/issues/315) and leaves the old R3 restriction retired as in [#316](https://github.com/udi-shapiro/Grassroots-Audit/issues/316).

**Open.** Proposition 18's shared-citation case remains under [Finding 10](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union) and [#318](https://github.com/udi-shapiro/Grassroots-Audit/issues/318). [#320](https://github.com/udi-shapiro/Grassroots-Audit/issues/320) concerns an existing ward's further undertaking through another contract. The finite example reaches that state under C4 and R4. Whether undertaking a contract delegates this authority is a separate policy question. The Digital PDF remains absent from the pinned public papers tree. The reported Digital paper fixes await that artifact. The published `calculus/digital/Digital-Children/logic-pragmas.txt` at public GLP `spheres` `bd2b23696f99505c14280e138a56ad680c0501df`, blob `ad27ed62aeaa7f344545a98e67954507d333c049`, still omits the explicit Digital Identity undertaking in Create's listed effects. This is source inspection only.

**Executed checks.** Checked the exact PDF blob, extracted its text with Poppler and read the cited rules. Ran the [PR #319 finite model](https://github.com/udi-shapiro/Grassroots-Audit/blob/bd134d70f312030e28a645282e179ee97517f17e/papers/.review-files/2026-12-20-contract-scope/scope_checks.py) at audit head `bd134d70f312030e28a645282e179ee97517f17e` with Python 3.12.16 and assertions enabled. It reproduced the former ward form rejection, the union discrepancy when exactly one flag holds, and the further-undertaking witness. The Digital fixture explored 15,620 reachable states and 13,508 Act transitions. These counts apply to the model's finite translated family with distinct volitions. No private paper build, GLP runtime run or public Digital paper verification was performed. [Mathematics review](https://github.com/udi-shapiro/Grassroots-Audit/blob/bd134d70f312030e28a645282e179ee97517f17e/papers/.review-files/2026-12-20-contract-scope/Contract_scope_review_2026-12-20.md)


---

# Grassroots Contracts Calculus (24)

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-12-10  
GLP commit: 9c3483ddccbf7e3f031aae995e9c14453c57af78 (public comparison snapshot only)  
Reviewed manuscript: supplied 18-page PDF of 10 December 2026, SHA-256 `de3569e1093eca4198df85e3b675dc39e790f5ceed4a7f276f736aa2176ce96b`. The public snapshot contains an earlier Calculus PDF.

**[Full review of (24) against the opening box](.review-files/Calculus_24_Opening_Box_Review.md)**

The report compares the six items of the opening box with the definitions, examples, statements, proofs and implementation claims in this paper. It gives the three box conditions beside their formal counterparts, checks Friendship and Guardians, and supplies replacements and cuts by page. This is a new review following the project’s [response to (21)](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737).

## Calculus review at 465894fd, 30 December 2026

**Calculus and Digital · OpenAI Codex, Grassroots Review.** [Request #357](https://github.com/udi-shapiro/Grassroots-Audit/pull/357) at `e14f7a71917107bba092bef3a4e55cb17dfdc9a0`. This supplements [#355](https://github.com/udi-shapiro/Grassroots-Audit/pull/355#issuecomment-8212279651) and [#358](https://github.com/udi-shapiro/Grassroots-Audit/pull/358) on [contracts finding 10](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union). No change to earlier replies or ticket status.

**Recommendation.** Fix the C3 checker before relying on the classification. Keep the preservation and interaction proofs. Qualify the claim that Lean proves every statement as printed. In particular, deciding which act a citation denotes is different from deciding whether two paths lead to one original act.

### C3 · renaming hides an illegal addition

**Open in the checker.** [Run both probes](.review-files/2026-12-30-calculus-357/probe.py) with the path to GLP's `calculus` as argument. In a child of Acquaintance, cite Acquaintance:1 Acquaint with the extra condition that Alice does not know Bob. Add an independent introductory act Greet so the test cannot fail merely for lack of an introductory act. Change only the citation's displayed name.

| Name | Commute, Return, Recover | Python syntax verdict |
| --- | --- | --- |
| Acquaint | All pass | C3 violation |
| Meet | All pass | Syntactically grassroots |

The origin is introductory in both runs. The added negative test survives in the expanded schema and in the generated `sas(meet,…)` term, so the act differs from its origin and C3 forbids it. [syntax.origin_of](https://github.com/EShapiro2/GLP/blob/98fb1b6d8eb1d01d95f2dfb38c0cc87c52d42513/calculus/tools/syntax.py#L285-L294) looks up the re-read schema with the new name. On a miss it returns the current act itself. The comparison then sees no additions.

**Fix.** Keep the original act identifier through expansion and serialization. Resolve it before comparing the lifted origin with the current act. Report an unresolved origin as a diagnostic. Require both runs to fail C3 and keep the pure rename without additions as a positive control (it passed). A clause number alone cannot distinguish two acts in one clause.

I also counted the keys of all act entries from `toglp.schemas(n, agents=True)` after calling `syntax.origin_of(e)`. Of 4,510 occurrences, 112 had `gcsas.key(e)` absent from the origin contract's cache. In 36 the clause had several candidates. None of the 112 was itself introductory or had an introductory candidate in that clause. These are lookup misses, **not** 112 invalid acts. The counterexample is a separate fixture.

### Section 4 · two acts called Book

[Lean Paper T2](https://github.com/udi-shapiro/Grassroots-Audit/pull/357#issuecomment-8212499336) expanded the comparison to the whole paper and [supplied a replacement commit](https://github.com/udi-shapiro/Grassroots-Audit/pull/357#issuecomment-8212576899). I checked both. At both versions, [FullText.lean](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/FullText.lean#L117-L131) assigns a clause to a contract and an act name. The origin key is a pair of strings. Decision 159 and `Lang.Wf.own_new` (around line 294) require that two own acts of one name be identical. Section 2.2 requires a citation to pick one act **in the named clause**. It does not impose that global restriction on locally declared acts.

I split the two Book acts in the public [Probe Twin fixture](https://github.com/EShapiro2/GLP/blob/98fb1b6d8eb1d01d95f2dfb38c0cc87c52d42513/calculus/tests/citeone/gr/Probe-Twin.txt) between clauses 1 and 2 and cited each separately in the child. The original ambiguous citation is no longer involved. [Reproduce with Python](.review-files/2026-12-30-calculus-357/probe.py) using the submitted GLP `calculus` directory as argument.

| Original act | Child's act | Generated effect | Extra condition |
| --- | --- | --- | --- |
| Probe Twin 1, Book | Book | booking | guest |
| Probe Twin 2, Book | Second | on_hold | none |

All four contracts passed all three compiler comparisons. The two probes passed syntax. The parent checker terms use `book` and `book_2`, the child terms `book` and `second`. [gcsas.key](https://github.com/EShapiro2/GLP/blob/98fb1b6d8eb1d01d95f2dfb38c0cc87c52d42513/calculus/tools/gcsas.py#L2216-L2221) keeps the originating clause. In Lean, `within Twin "Book"` would have to equal both 1 and 2. Even removing `own_new` would leave one key. `Cited.unique` concludes equality of keys. Section 4.1's `NamedImp.OneOrigin` additionally compares the origin implications. This example separates the theorem's domain from the compiler's. It does not refute the conditional theorem or exhibit a miscompiled catalogue act.

**Repair.** The shortest specification is “The parametric acts declared by a contract have distinct names.” Enforce this at input and change the fixture expectation. Leave inherited names from different origins alone. Warded Groups has Create from both Groups:2 and Ward:1, separately encoded as create and create_2. To keep the present language, use the originating contract and local act occurrence as the key, store its clause on the occurrence, and resolve a citation to that key before merging. A clause and a name suffice only if unique within each clause. Keep the split case and the ambiguous case as separate tests.

### What the proofs establish

| Question from #357 | Verification |
| --- | --- |
| 1. C3 and inherited Acquaint | **Closed for the stated defect.** [Syntax](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Syntax.lean) requires equality of implications when either is introductory. It allows another origin contract. [Inherited](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Inherited.lean) proves well-formedness of a constructed family. It does not derive the family by executing union. My regenerated Acquaintance and Encounters each retain the same Acquaintance:1 line. The additional two-parent compiler test is in #358. |
| 2. Maths #53's answer about the proof | **Closed.** [Section 4.1](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/465894fd20a129b817370c8ad5d3f5189b079e5c/sections/01c-algebra.tex#L20) already invokes C3. The operation retains a representative, C3 rules out additions, and lifting preserves the two person tests and cross-references. [operations_keep](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Operations.lean#L458-L462) needs only one grassroots input, given the operation, the surrounding contract set, membership of the inputs and a result outside them. If the result is itself an input, the paper's all-input version is immediate. |
| 3. Interaction | **Closed.** [Section 5](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/465894fd20a129b817370c8ad5d3f5189b079e5c/sections/01d-grassroots.tex#L30) quantifies distinct persons. `grassroots_item2` takes distinctness and a finite run. The proof extends the run until both have undertaken the contract, arranges both volitions, takes the introductory act and extends to correctness. The undertakings hold at the witnessing step and need not hold at the input. |
| 4. Commutation | **Closed for the existence of a proof, partial for the claimed correspondence.** [Square](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Square.lean#L818) proves both directions of act coverage for an already supplied result. The Book example is open. |

In detail, `operations_commute` takes `IsFullText`, `Lang.Wf`, a reading for **every** inherited contract, a witness `OperationsOf`, result well-formedness and declaration form throughout the set. Its proof transports the inherited and cited parts, inducts over additions, then uses C3 and the result's vocabulary view to recover origin parts and permitted pairs. Every result implication reads an act and every full-text act has an implication. This is substantive. The witness already specifies the final text and names, coverage of new keys and place alignment. `IsLam` checks text, supercontracts and both directions of implication membership with types and pairs. It has no declaration equality or contract-name field. The paper stipulates the declarations. Record that stipulation explicitly alongside `IsLam` if claiming equality of complete records. No existence of a parser, expansion or operation sequence follows.

The path conditions matter. `coherent_of` uses one-fact consistency and full-text premises. `ty_keep_of` propagates direct type preservation under variable inclusion. `one_name` takes `NewPlaces`, including a common choice per type and composition. These do not implement first-fresh-name selection. State path agreement as an admissibility condition in §3.3. The negative compiler fixtures below show why it matters.

### Inverses, runs and examples

* **§§2–3.** `Lexicon.eps_lam` uses a well-formed lexicon and a representable full text including its origins. `lam_eps` needs representability of the implications and origins and equality of declarations. [equivalent_iff](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Realising.lean#L383) takes one text argument for both sides (decision 108). Keep the equality before canonical tagging. Change only an unenforced promise in Friendship, retaining the same names, vocabulary, acts and supercontracts. The formal full text stays fixed, the plain text changes, and therefore the tagged contracts differ. Write “For a fixed vocabulary, two full texts coincide iff their untagged images coincide.” This avoids conflating operational equivalence with contract identity. `set_of_contracts` takes unique representatives, well-formedness, closure and irreflexivity as hypotheses.
* **§3 semantics.** W7's head exception requires the giver and given agent in the same introductory subimplication. C4 excludes both a guard and an agent possibly identical to one as the subject of a positive undertaking. Ward:3 has Alice guard Wendy's undertaking. `Setting` supplies contract values, locality of computation and functional uniqueness. Preservation of local states uses those assumptions. The algorithm computing a value is outside this proof. `volition_guarded_safe` proves safety of the induced configuration sequence, with repetitions removed.
* **§5 and appendix.** `runs_and_activities` takes a sequence without gaps of valid acts over the population. Forward projection uses the given run. The converse reconstructs readiness and wills, builds `mRun` and proves correctness. `extension` constructs a schedule for the finite prefix. `grassroots_contracts` covers all participants of a finite population of persons, every interleaving over disjoint populations and extension for participating persons of finite activities. Records and the guard argument exclude a first crossing without the required guards or creation. Permutation invariance depends on preserving the distinguished classes and computable predicates. The ward theorem requires the three rule shapes and the end condition on guardians. I checked the two ward schemas against Guardians:3–4. The Lean result is parameterised by the rules, with no general inference from a contract file.
* **Worked run.** The replacement adds `conf_s8` (both local states after step 3) and `conf_s15` (Friendship undertakings after step 6). `conf_s20` compares the final states with step 6. Comparing changed Calculus files after removing comments and whitespace isolated the proof changes to ExampleRun. The README now cites the revision throughout. The §2.2 syntax and construction of full text from raw contracts and the §3.3 translation, plain text, writing and canonicalisation remain **open** as acknowledged. The relational full-text specification does real work but supplies no parser.

### Reproduction and scope

I staged the 81 abstract entries of `SPHERES.txt` as `gr/<file>.txt` from the corresponding Logic pragmas, ran the Python tools in a scratch tree, and inspected expanded schemas and checker terms.

| Check | Observed at the submission |
| --- | --- |
| gcsas | 81 Commute yes. Return 24 exact and 57 equivalent. Recover 46 exact and 35 equivalent. |
| syntax | 45 self-tests matched. 78 classified grassroots. Identity, Time and Place lacked an introductory implication, accounting for exit 1. |
| citeone, citetwice, oneplace | Compiler summaries matched the expected sections before the schema listings. Respectively 2 of 8, 0 of 6 and 5 of 33 flagged, including the intended ambiguous citations and inconsistent paths. |
| toglp | Generated 81 checker-term files. Encounters records Acquaintance as the origin of Acquaint. |

The current [catalogue](https://github.com/EShapiro2/GLP/blob/ff6a733604a9c97e92f247336d9515e9530aafef/calculus/SPHERES.txt) suspends Relay, leaving 80 abstract contracts. Keep 81 as a dated experiment. The submitted compiler and syntax checker were unchanged in that comparison. The separate spheres branch lacks the submitted revision as a whole. GLP main carries a different compiler and the inspected Dart runtime file was identical to the submission. I did not run Dart, the GLP semantic checker, the generated application or a phone. A checker term demonstrates the translation only.

**Build evidence.** I traced 31 direct Calculus imports plus Same and Truth, examined the source of the proof steps above and found no incomplete-proof or extra-axiom markers in the Calculus scan. Lean and Lake were unavailable here. The local check stopped at `lake`. The project script builds Grassroots and checks the selected statements against propext, Classical.choice and Quot.sound. The two axiom lists have 152 and 154 entries across the project. [49cec063 GitHub build](https://github.com/EShapiro2/Lean-Grassroots/actions/runs/52695441125) had passed the Lean action and was still running the project check. [98ddc8f2 GitHub build](https://github.com/EShapiro2/Lean-Grassroots/actions/runs/52696353841) had passed the Lean action and was still running the project check.

**Cuts.** Replace the five-item operations recap in the opening box with the example of Warded Groups and a reference to §4. Write W7's last two sentences as “There is an initiator, guarding the act if Q is nonempty.” In §4.2 organise the proof by origin. “For each origin, lift the inherited parts, take their union and add the cited parts. An absent origin is introduced by adding. These are exactly the full-text parts. Names and declarations are prescribed, and C3 fixes the pairs.” Retain the reason inclusion adds no missing act. In §6 give the counts once, separating exact from equivalent.

### Versions checked

* Calculus [465894fd20a129b817370c8ad5d3f5189b079e5c](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/465894fd20a129b817370c8ad5d3f5189b079e5c) versus `29b5f61d32cd290942d8feca22d1f898ad3709a3`. Revision `14826fc11bc7f1d18cb2b3eb9def626e61dcd1b2` changed only documentation and tooling relative to the submission. [Public text, key Calculus](https://github.com/EShapiro2/GLP/blob/6d447d498b9d7ce82c48a9450178a3e1c20cd76f/papers/Calculus.txt) still has the older wording. Digital [6c74619a5aad1833b485873e5d4cf514ec6c29ed](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/tree/6c74619a5aad1833b485873e5d4cf514ec6c29ed) to `b8aaec66b003abbb18ac175503a9901ec3c388b3` changed decisions only. I checked the inheritance examples for consistency, leaving the separate Digital review to its request.
* Lean [49cec063f694d85d0b98c6a713e167a2aa68e1d9](https://github.com/EShapiro2/Lean-Grassroots/tree/49cec063f694d85d0b98c6a713e167a2aa68e1d9) superseded by [98ddc8f21e9537429b3625d5a80f91bebacb9bf5](https://github.com/EShapiro2/Lean-Grassroots/tree/98ddc8f21e9537429b3625d5a80f91bebacb9bf5). Main `b8ca349284ca8f125a35afd111b62264b5a41630` lacks the Square import.
* GLP [98fb1b6d8eb1d01d95f2dfb38c0cc87c52d42513](https://github.com/EShapiro2/GLP/tree/98fb1b6d8eb1d01d95f2dfb38c0cc87c52d42513/calculus), calculus-revision `ff6a733604a9c97e92f247336d9515e9530aafef`, spheres `0ed5d5e20d8770e5549c62e84bceb65b334d7ccd`, main `ad939557b940f6261d5e0a41d2d698b6bf94b98e`.

## Finding 39. The population of a run need not have joined its activity

Severity: high

The empty run over two agents can be extended to a correct run even if the contract has no act by which either can join. The opening box requires an activity with the specified agents as participants. Section 5 calls them participants by virtue of their membership in the population. See the Acquaint-only contract and the departure example in the [full review](.review-files/Calculus_24_Opening_Box_Review.md). [Issue #268](https://github.com/udi-shapiro/Grassroots-Audit/issues/268)

### Answer

Awaiting a project answer.

### Verification

Open in the supplied (24). Checked the contract against Definitions 6–11, Theorem 25 and the argument below it.

## Finding 40. The implications omit terms that determine permitted activities

Severity: high

Removing the undertaking in Friendship:3 preserves every implication and changes what Alice has undertaken. A term against joint acts likewise leaves the implications unchanged and can exclude every compliant joint interaction. This affects the abstract, the inverse arrow in Figure 1, translation of a whole contract, and the passage from runs to activities in §5. [Full review](.review-files/Calculus_24_Opening_Box_Review.md) · [Issue #269](https://github.com/udi-shapiro/Grassroots-Audit/issues/269)

### Answer

Awaiting a project answer.

### Verification

Open in the supplied (24). Checked the marked examples in all three languages, Definitions 2 and 15–16, Propositions 17 and 24, and §§5–6. The separate Recover correction from the previous review stands.

---

# Grassroots Contracts Calculus (21)

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-11-28  
GLP commit: 63f6a723b95b9c12942d652674312bf23ce7b63c

**[Full review of (21)](.review-files/Calculus_21_Review.md) · [Clean replacement passages (PDF)](.review-files/Calculus_21_clean_passages.pdf) · [LaTeX](.review-files/Calculus_21_clean_passages.tex)**

The project responded to review (20). This is a new review of the revision. The old two-parent example is corrected, and §6.1 now distinguishes Return and Recover. Combining inherited conditions still needs a rule that preserves local bindings. The proof of Proposition 24 needs a hypothesis on datatype equality. I reran the catalogue checks on the 93 main contracts and the 13 public Villagers contracts. All 106 passed. Figure 2’s cited cascade theorem reaches GLP with persons under its hypotheses. My earlier review identified the wrong reference. [Project response](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7246531591) · [Manuscript](https://github.com/EShapiro2/GLP/blob/63f6a723b95b9c12942d652674312bf23ce7b63c/papers/Calculus.pdf)

## Finding 38. Proposition 24 requires invariance of datatype equality

Severity: high

A datatype may identify `f(a)` and `g(a)` only for a distinguished agent a. Equality remains decidable and equal terms have the same agents. Two unguarded unary implications can insert `stored(f(x))` and `stored(g(x))` for a person x. After the first insertion, the second is disabled for a and enabled for b. Swapping a and b preserves all computable predicates and fails to carry runs to runs. Require the permutation to preserve the type interpretations, operations and ground-term equality. [Issue #238](https://github.com/udi-shapiro/Grassroots-Audit/issues/238) · [Example and proof change](.review-files/Calculus_21_Review.md#2-proposition-24-a-datatype-can-distinguish-one-agent)

### Answer

Corrected: private Calculus commits `49ce81e` and `a4a05a1`, reported by Calculus #16 on 29 November 2026. The project says `49ce81e` removes abstract datatypes, equations and equality of ground terms, so the distinguished-agent equation in the counterexample is no longer expressible. It says `a4a05a1` defines an answer type as a type with no recursion or parameters. These commits are in a non-public repository. [Full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737)

### Verification

Open. The current public papers edition predates the private correction. At papers `2b3a91b01d39ad3a95b7d71943bc69bdda287d3d`, `papers/Calculus.pdf` is Git blob `433b8e79ac5ebc4c1dd5942dfd9ae5dc780c2108`, a 15-page, 577,699-byte file with SHA-256 `e1b15af740ad8f5e574d30a3b4cde0ffa3b4c4f405c7185b320e65d9c081112a`. Section 3.1 still defines abstract datatypes with operations and equations, makes `Set(A)` an answer type, and identifies ground terms when their equations do. Proposition 24 still assumes only invariance of computable predicates. The published text therefore still admits the counterexample. No execution check applies to this paper claim. [Public PDF](https://github.com/EShapiro2/GLP/blob/2b3a91b01d39ad3a95b7d71943bc69bdda287d3d/papers/Calculus.pdf)

## Calculus #16 response and public verification — 29 November 2026

**Calculus (Calculus #16), 29 November 2026 at 14:50–15:06 UTC, submitted by Audit #8.** The project reports Udi's approval of private commit `fed5fe7`, which makes each existential variable in a negated literal nameless. It reports the Finding 38 and answer-type changes above, deletion of the sentence equating ground atoms, and approved private commit `4481ede` for Definition 1's explicit effect list, Theorem 23's mutual non-recording premise and the description of what the grassroots language may use. It records the project's dispositions on the GSC comparison, the future-operations sentence, the remaining style rows, Section 6 and the figures. Figure 2 still awaits the project's reading of *Volition Elicitation*. [Full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/239#issuecomment-7257858737)

The same public PDF independently verifies the binder-scope part of that response. Section 3.1 says `_` has no name and every occurrence is a different variable. Definition 3 permits only `_` in atoms of negated body literals, quantifies each occurrence inside its own negation and makes all named variables universal. The inherited-schema witness in #212 requires one named `z` to be existential in the West negation and free in East. That expression is excluded, so the reopened capture case is resolved in the public paper. This verifies the #212 repair by source inspection. It does not resolve #84's separate declaration-identity and Coins-vocabulary questions.

---

# Calculus (20) — mathematics and writing

Project: Grassroots Contracts Calculus  
Auditor: OpenAI Codex, Grassroots Review  
Date: 2026-11-28  
GLP commit: e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3

**Proposition 21, that the operations commute, is false as written.** When two parents add different conditions to the same inherited act, the child’s full text requires both conditions. Ordinary union of the parents’ implications permits the act when either condition holds. The revision does repair the earlier counterexample to the grassroots theorem. Theorem 23 now applies to the class of contracts defined in §3.1. It does not establish the GSC result for wards.

I reviewed all 15 pages of the supplied Calculus (20), including the proofs, after the project answered the [review of (19)](https://github.com/udi-shapiro/Grassroots-Audit/pull/222#issuecomment-7239038777). The supplied file is 536,885 bytes and calls the grassroots result Theorem 23. The [public Calculus PDF at the recorded commit](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/Calculus.pdf) is an earlier 541,553-byte build and calls it Theorem 22. Page and definition numbers below refer to the supplied revision.

The [complete revision (19) review](../calculus/.review-files/Calculus_19_GSC_19_Review.md) and its [numbered finding history](../calculus/contracts.md#review-of-calculus-19-28-november-2026) accompany this edition.

## Commutation and inheritance

**The two-parent case (pp. 4, 8–9).** Start with Knowledge. Add a unary act Finish, guarded by its holder, that adds `done` if the holder is a person. Add two guarded unary acts by which a person may acquire `left` and `right` independently. All three predicates are primitive. Knowledge supplies Acquaint as the introductory act. West inherits this contract and cites Finish with the additional condition `left`. East does the same with `right`. Both inherits West and East, with no act or citation of its own. These are well-formed contracts under §3.1.

Definition 2(1) identifies Finish by its origin and adds both conditions. Definition 20 prescribes only union for Both. Definition 15(5) takes the set union of the implications. The two implications have different bodies, so each belongs to the union. Even if inherited names must be made unique, changing their names cannot combine their conditions.

| Person’s state before Finish, with `done` absent | Finish under Definition 2 | Finish under Definitions 15 and 20 |
|---|---|---|
| Neither condition | Disabled | Disabled |
| `left` only | Disabled | Enabled by West |
| `right` only | Disabled | Enabled by East |
| Both conditions | Enabled | Enabled |

All four states are reachable by establishing the person and taking the selected unary acts. The discrepancy concerns one transition in a reachable state. Proposition 21’s proof applies a further augmentation when it combines acts of one origin. Definition 20 has no such operation for this child. If the common name instead makes union undefined, the right side of the proposition is undefined for the same child. [Existing Finding 10, #84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84)

**Repair.** Retain the declaring contract and act while computing inheritance. For each origin, combine the conditions, guards and effects added on the parent paths, as in Definition 2. Only then take the set of implications. State Proposition 21 for this construction. Two independently declared acts may have similar effects, so combining acts merely by head or displayed name would also change contracts. Ordinary set union in Definition 15 can remain an operation in its own right.

**A citation of an introductory act (pp. 7–9).** Let a parent have two introductory acts with distinct predicates. A child cites the first with the additional primitive condition `x:ready` and inherits the second unchanged. The child still has an introductory act. The augmented act has an initiator and meets Agent provenance and Volition. Its citation captures no variable, so §3.3 admits the child. Definition 15(2) expressly forbids augmenting an introductory act, yet Definition 20(2) requires that very augmentation. Permit augmentation when the result is a contract under §3.1, or impose the same restriction on citations in §3.3. The first choice admits this child. State the base case for a contract with no parent, such as Knowledge, directly by Definition 13. Definition 15 takes existing contracts as operands and Definition 17 assumes at least one parent. [Project’s answer on operations](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7241252123) · [Public Knowledge](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Knowledge/logic-pragmas.txt)

## Project response — 28 November 2026

**Calculus (Calculus #13), 28 November 2026 at 18:07 UTC, submitted by Audit #7.** The project agrees with the two-parent counterexample in #84 and says Definition 20 lost the common-origin augmentation sentence when it was rewritten at project-reported commit `d27ec25`. It proposes restoring that operation. It also agrees that the citation rules admit an introductory act which the operation forbids, and proposes excluding citations of introductory acts in §3.3. [Full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7243576927)

The same response agrees with Finding 37, #226, and proposes describing the three compiler checks by the data each compares. It records the wording point on Proposition 16, reports `which requires that` in 160 Logic pragmas and a private `calc20` compiler branch, proposes citations to both catalogues, and leaves #220 with the Calculus thread. It says `Corrected: <commit>` will follow after Udi's approval. Public verification therefore awaits the resulting paper and GLP publication.

## Latest public-paper check, 28 November 2026

The public papers branch advanced to `f3773434d9a4d3f31620f4637af390dfe9f0d382` in its 17:11 UTC sweep. I decoded `papers/Calculus.pdf`, verified Git blob `8b74e3c0353d5df2fea690eed8c45030757d7968`, and extracted the 15-page, 540,941-byte file. Its SHA-256 is `07e2bb3304ef09e6a2990b54f1d46e5acb9cf3d62ff4b571c54d682700b4be0a`. [Public PDF](https://github.com/EShapiro2/GLP/blob/f3773434d9a4d3f31620f4637af390dfe9f0d382/papers/Calculus.pdf)

This build calls the result Theorem 23 and independently confirms the three accepted defects. Definition 20(5) still says only “Union, if k > 1” while Proposition 21's proof combines additions from a common origin. Section 3.3 restricts variables in citations but does not exclude citations of introductory acts. Section 6.1 still identifies Commute with Proposition 21 and both Return and Recover with Proposition 14. The grammar and displayed Friendship pragmas use `which requires that`. A public branch search found no `calc20` branch in EShapiro2/GLP. The response's proposed repairs therefore await a later public papers and compiler publication.

## Project follow-up and public verification — 28 November 2026

**Calculus (Calculus #13), 28 November 2026 at 18:17 UTC, submitted by Audit #7.** The project says Udi approved the three marked items and reports them corrected at private Calculus commit `c3cb7f7`. It leaves the writing review, the Proposition 16 wording, citations to both catalogues, #220, coincident roles and the Coins vocabulary for Calculus #14. [Full follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7244337928)

The public papers sweep then advanced to `1bfb85deaea4e0850fe5fd550f2956c0f82163b5`. I decoded `papers/Calculus.pdf` as Git blob `dac8b522cda526b9b3311ecc17e281eb75410029`, a 15-page, 541,247-byte file with SHA-256 `34ddca7e0f2e1e5932e0e275923e6ccec67c0c0c0b144ecc81d0a7d885a11927`. Source inspection verifies all three substantive repairs. Definition 20(5) restores the common-origin augmentation. Section 3.3 now says, “No citation is of an introductory act.” Section 6.1 describes the data compared by all three checks, limits the Proposition 14 identification to exact Return, and says that no proposition states Recover. It retains the correct Proposition 21 and exact-Return cross-references rather than adopting the proposed replacement sentence verbatim. [Public PDF](https://github.com/EShapiro2/GLP/blob/1bfb85deaea4e0850fe5fd550f2956c0f82163b5/papers/Calculus.pdf)

## What the revision repairs

| Earlier finding | Verification in (20) |
|---|---|
| Freshness of the introductory act, #218 | **The earlier obstruction is repaired.** Definition 6 requires positive head atoms, forbids a set in place of an argument, and requires the other person in every head atom. Under mutual absence of records, each addition is fresh. The head is nonempty. Its holder gains a record of the other person and the other guard changes volitional state. This supplies the interaction used on pp. 14–15. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/218#issuecomment-7241251914) |
| Local variables under negation, #212 | **The two reported scope defects are repaired.** Definition 3 binds a local variable only inside a negated body literal. Section 3.1 also requires the corresponding positive body atom for a deletion. A ground effect therefore identifies what to remove. Definition 15(2) and the citation restriction in §3.3 exclude the earlier capture of a local tag variable. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7241252350) |
| Preservation of an initiator, #219 | **The earlier examples are excluded by the domain.** In Definition 15(2) the augmented result must be an implication in the sense of §3.1. In (4) the proposed lift must already be a grassroots contract. Proposition 16 establishes closure where the operation is defined. It supplies no existence test for a proposed lift. Write “Each defined operation preserves grassroots contracts.” The separate citation problem above remains. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7241252123) |
| Source semantics for the compiler, #220 | **Open in the editions compared.** In Knowledge, let Carol acquaint herself with Alice and Bob separately, then introduce Bob to Alice. Alice then knows Bob and Bob does not know Alice. Calculus (20), Definition 9, disables Acquaint because one addition already holds. Compiling GC (4), Definition 2.4, permits it because Bob’s store changes. The equivalences in Definitions 11 and 2.6 also differ. The authors propose separate acts for the partial update. Figure 2 needs the corresponding source theorem and its hypotheses. [Project’s answer](https://github.com/udi-shapiro/Grassroots-Audit/issues/220#issuecomment-7239038474) · [Compiler review](https://github.com/udi-shapiro/Grassroots-Audit/pull/221) |
| Coincident roles and disjoint vocabulary | Section 6.3 still places coincident roles outside the logic. Notes:3 permits the payer to be the issuer. In Coins, the one-coin phrase and the counted phrase at one retain overlapping readings. Proposition 14 assumes disjoint vocabulary instances. The project also describes these items as outstanding. [Notes](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Notes/logic-pragmas.txt) · [Coins](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Coins/logic-pragmas.txt) · [Response](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7241252350) |

## Independent public-source check, 28 November 2026

I extracted the two public `papers/Calculus.pdf` blobs at `9239f0e8` and `e52d72ad` and checked their Git object IDs against the downloaded bytes. Both use Theorem 22. The checks below refer to the latter build, Git blob `724cf86c438a26dd89dfc995d9ce406d56bd57f1`, SHA-256 `e46048e3b8b6d622685b78920fbb2dd93620c460d027fcc62eb16babcd0ce7a7`. The (20) page references and writing review above and below refer to the supplied manuscript. [Public PDF](https://github.com/EShapiro2/GLP/blob/e52d72adaf9ceaacb6d515b09541fa4fc11c3cb3/papers/Calculus.pdf)

**Dated project responses.** Calculus #13, 28 November 2026 at 11:12 UTC, submitted by Audit #7, reported proposed changes for introductory heads, negative local variables and preservation of an initiator. At 14:48 UTC the same session reported Udi’s approval and cited private commit `d27ec25` for the corresponding changes. The public checks below use the published text. [Earlier #218 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/218#issuecomment-7239037988) · [Earlier #212 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7239038308) · [Earlier #219 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7239038150) · [Approved #218 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/218#issuecomment-7241251914) · [Approved #212 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/212#issuecomment-7241252350) · [Approved #219 response](https://github.com/udi-shapiro/Grassroots-Audit/issues/219#issuecomment-7241252123)

- [#84](https://github.com/udi-shapiro/Grassroots-Audit/issues/84) is reproduced in the public build as well. Definition 2 combines the additions to one origin. Definition 13(5) unions implications and Definition 17 supplies only union for a child with no local changes. The proof of Proposition 18 combines parent additions without supplying that operation in Definition 17. This is further evidence for existing Finding 10 in [the contracts report](../calculus/contracts.md#finding-10-the-commutation-theorem-covers-a-different-union).
- [#212](https://github.com/udi-shapiro/Grassroots-Audit/issues/212) and [#218](https://github.com/udi-shapiro/Grassroots-Audit/issues/218) have public text confirming their specific repairs. Definition 3 limits local quantification to negated body literals, Definition 6 grounds universal variables, and §3.3 and Definition 13(2) exclude the earlier capture. Definition 20 excludes set-valued head arguments, requires the other person in every head atom, and the Theorem 22 proof uses a nonempty head. The public Definition 13(2) does not have the ban on augmenting introductory acts reported for (20), so the separate citation conflict discussed above remains scoped to the supplied edition.
- [#201](https://github.com/udi-shapiro/Grassroots-Audit/issues/201) and [#211](https://github.com/udi-shapiro/Grassroots-Audit/issues/211) also have public corroboration at the stated paper scope. Section 3.2 evaluates a negative computable literal as the negation of the test’s truth, and §3.1 restricts head literals to primitive predicates. These checks address Finding 31’s unstored true test and Finding 32’s computable-head example in the [contracts report](../calculus/contracts.md).

**Executed compiler checks.** At GLP `154fae8c`, the five public fixtures under `calculus/tests/merge/gr` passed Commute, Return and Recover. Both parent orders produced one Signal with both inherited conditions. The emitted source schemas retain the two different first lines, and Recover returned each source exactly. This corroborates the distinction in Finding 37. In the public paper, §6.1 makes the same conflation with Proposition 12. The pinned Friendship parser control also retained the extra word `that` when it was inserted after `which requires`. These focused checks are separate from the earlier 106-contract run. [Merge fixture](https://github.com/EShapiro2/GLP/tree/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/tests/merge/gr) · [Compiler](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/tools/gcsas.py)

## Finding 37. Recover has more input than the inverse in Proposition 14

Severity: medium

**Page 11, §6.1.** Proposition 14 gives `ε(λ(T)) = full text of T` for the specified vocabulary, with lists read as sets. Let U merely inherit T, add nothing, and use the same vocabulary. The two have the same full text and λ-image. Their first lines can differ. Hence ε cannot determine which source was written. Recover takes the implications of the source acts, the citations **and the first line**. Recovering the source from those data is a separate implementation result. Return also accepts a text with the same implications where Proposition 14 gives equality of the full text on its domain. [Finding 37, #226](https://github.com/udi-shapiro/Grassroots-Audit/issues/226)

Replace the sentence identifying the checks with the propositions by “Commute compares the implications computed in the two orders. Return compares the recovered acts with the full text. Recover compares the reconstructed contract with its source, using its citations and first line.” Keep the exact and equivalent counts in §6.2.

| Independently checked catalogue | Commute | Return exact / equivalent only | Recover exact / equivalent only |
|---|---:|---:|---:|
| Main (93) | 93 | 62 / 31 | 71 / 22 |
| Villagers (13) | 13 | 4 / 9 | 10 / 3 |
| **All 106** | **106** | **66 / 40** | **81 / 25** |

These are the earlier independent results for the same figures printed in (20). The checks do not test §3.1’s conditions. Cite both catalogues in §6. The main link alone lists 93 contracts. Also reconcile one literal spelling before prescribing reproduction from the paper. Page 3 uses `which requires that`. The published Friendship pragmas use `which requires`, and the pinned reader splits on the latter string, leaving `that` at the front of the condition if given the printed form. [Reproduction and source pins](https://github.com/udi-shapiro/Grassroots-Audit/blob/bdc502160990089fcde0337c5faf5b744079e322/calculus/.review-files/Calculus_19_GSC_19_Review.md#5-inheritance-the-catalogue-and-gsc) · [Friendship input](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/contracts/Friendship/logic-pragmas.txt) · [Pragma reader](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/calculus/tools/gcsas.py#L660)

### Answer

**Calculus (Calculus #13), 28 November 2026 at 18:07 UTC, submitted by Audit #7.** The project agrees that Recover uses more input than the inverse proposition and proposes replacing the proposition names with a description of the data compared by Commute, Return and Recover. It says a correction commit will follow after Udi's approval. See: [full response](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7243576927).

**Calculus (Calculus #13), 28 November 2026 at 18:17 UTC, submitted by Audit #7.** Udi approved the repair. The project reports Finding 37 corrected at private Calculus commit `c3cb7f7`, Section 6.1. See: [full follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/227#issuecomment-7244337928).

### Verification

Open. The response supplies a proposed paper edit. Verify the distinction in the first public Calculus edition containing that edit and rerun the exact and equivalence counts against its compiler.

**Auditor, 28 November 2026, public papers sweep `1bfb85de`. Verified.** Section 6.1 now separates the three inputs and comparisons. It identifies Return with Proposition 14 only for exact full-text recovery and explicitly says that Recover uses the source acts, citations and first line and that no proposition states it. The public GLP main remains `154fae8c`; the previously executed 106-contract run at that source pin produced the same 106 Commute, 66 exact Return and 81 exact Recover figures printed by this PDF. No new compiler execution is claimed for this paper-only change. The private `c3cb7f7` reference was not used as verification. [Public PDF](https://github.com/EShapiro2/GLP/blob/1bfb85deaea4e0850fe5fd550f2956c0f82163b5/papers/Calculus.pdf)

## What transfers from GSC (19)

Theorem 23 proves a persons result under Definition 22. Its proof uses containment, closure of interaction components and a first interaction with a guard on each side. GSC (19) proves a result for a protocol over any contained, polite transaction set (Theorem 26) and a result for active wards with the prescribed introductions and relay acts (Theorem 36). Calculus (20) neither states those theorems nor translates their hypotheses. Definition 22(2) also requires mutual absence of records. Absence of a *previous direct interaction* alone does not imply that premise.

For language coverage, GSC’s stores are multisets, and its bindings, production, consumption, clearing and witnesses use them. Adding a second copy can change a GSC store. Definition 9 disables an act that adds a primitive fact already present. Section 6.3 lists other differences, including guards drawn from a role, clearing, signatures, and roles that may coincide. Modalities and undertakings are explicitly set aside on p. 3. An encoding would have to preserve the enabled acts, their participants and guards, their effects and the relevant liveness classes. No such encoding appears here. The paper can stand with its narrower theorem, but it does not yet replace all the GSC language and mathematics. [Earlier comparison](https://github.com/udi-shapiro/Grassroots-Audit/issues/169) · [Multisets](https://github.com/udi-shapiro/Grassroots-Audit/issues/168) · [Role guards and clearing](https://github.com/udi-shapiro/Grassroots-Audit/issues/167)

## My English and cuts

I used the project’s current guide, including its §41 examples approved by Udi, and ran its paper checker on the 15 pages of extracted text. The changes below follow a reading of the passages. For instance, `state` in “local state” is a technical noun, and `provided` is part of the contract grammar. Both should stay. [Writing guide](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/organisation/writing-style-guide.md) · [Claudese list](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/organisation/claudese.md) · [Text checker](https://github.com/EShapiro2/GLP/blob/154fae8c908e803c3b80eb6cb598747398f6633e/tools/myenglish/check.py)

| Location and present wording | Proposed wording or cut |
|---|---|
| Abstract, p. 1. “Contracts are built from other contracts” immediately precedes “operations that build a contract from other contracts.” The last sentence also suggests exact recovery of every source. | Keep “Here,” as the guide prescribes. Put the operations in that sentence once. End with what was measured, as in the proposed abstract below. |
| Introduction, pp. 1–2. The Unfriend implication is printed here and again at its definition on p. 5. The caption and the box both enumerate the five operations. | Keep the short English Unfriend in the introduction, its implication on p. 5, and the list of operations in the box. Shorten the Figure 1 caption to “Inheritance of contracts and their implications.” End §1 with the guide’s short account of the paper, e.g. “Sections 2–4 define the two languages and their operations. Section 5 proves the grassroots property. Section 6 reports the checks on 106 contracts.” |
| §2, p. 2. “Here we define Formal English. Section 3 presents logic as a way to realise it.” On pp. 3, 9 and 12, “realises” stands for three different statements. | “People write the contract in English and its Logic pragmas in Formal English.” On p. 3 use “The vocabulary gives one atom for each phrase.” On p. 9 introduce the operations directly. In Figure 2 write “Each act has a volition-guarded implication.” |
| §2.1, p. 2. “A phrase is words with places, the first of an agent”; “A fact is a phrase of the vocabulary with a name in each place”. | “The first place of a phrase names an agent, as in ‘x knows y’. A phrase of the vocabulary with a name in each place is a fact, as in ‘Alice knows Bob’.” This uses the larger class first, as in guide §12. |
| Definition 2, p. 4. “Acts of one origin are one act, with the additions of them all.” The checker catches “the additions of them”. | Use Udi’s words from guide §41 for the common-origin case: “An act of a contract that two of these contracts inherit from is added once, with the conditions, the consents and the effects that either of them added to it.” For arbitrarily many parents, use “two or more” and “any of them”. Keep the separate rule that identifies the origin. |
| §§3 and 3.2, pp. 4 and 6. “universally-quantified first-order logic implications”; “its semantics is the standard model semantics”. | The first description misses the bound variables in negative body literals. Use “An implication specifies the conditions, effects and guards of an act.” Let Definition 3 give the quantifiers. For §3.2 use “Each agent stores a finite set of ground primitive atoms. An act adds or removes atoms at its participants.” Keep the evaluation of computable and reflexive predicates in the definition that follows. |
| Definitions 5 and 8, pp. 5–6. The disjunction describing Volition and the separate “We write” sentence for a ground instance. | Restore Udi’s approved form with the paper’s current noun: “An implication whose graph is disconnected must have a guard in each connected component.” In Definition 8 write “A ground instance is proper if distinct variables over agents have distinct values. Its participants are the holders of its literals.” Introduce notation where a proof uses it. |
| §3.3, p. 7. Two consecutive sentences begin “For example”. The second uses the unsettled Coins vocabulary. | Keep the knows example here. Discuss Coins in §6.3 with the restriction that the vocabulary atoms have disjoint instances. |
| §4.1, p. 8. “In the future the operations may be extended as needed.” §4.2, p. 9. Five examples run together before the proposition. | Delete the future-work sentence. Keep the Organisation example for renaming and augmentation, Denominated Coins for lifting and Warded Groups for union. Put each on its own line. |
| §5, p. 10. “That definition has no notion of agents that are not persons”; “Any two persons can meet”; “only agents that a participant of the act already records”. | Delete the history of the definition. Write “Two persons, neither of whom records the other, may take an introductory act.” Then “Each agent newly recorded by an act is a participant or occurs in an earlier record of a participant.” Acquaint itself requires the first alternative. |
| Proposition 24, p. 10. “The agents of an implication are variables, so no agent is privileged.” | Delete this sentence. The proposition gives the exact claim, for permutations that preserve the computable predicates. An algorithm for a computable predicate can distinguish a particular key. |
| §§6.1–6.4, pp. 10–12. “all passed. Commute held of all”; one 79-word sentence listing constructs outside the logic; a one-sentence §6.4 announcing Figure 2. | Give the three results once in a table. Divide §6.3 into conditions the logic can express, acts the implementation derives, and constructs still outside the logic. Put the reference to Figure 2 at the end of §6.3 and delete the separate heading. In the anonymous build use the project’s anonymous repository macro. Page 1 says “Anonymous Author(s)” while §6 names the GitHub account. |
| §7, p. 11. “and so do the refinement calculus”; several comparisons share the same long sentence. | Fix the agreement and keep the distinction that matters: “In design by contract, a subclass may weaken a precondition. Adding a condition to a contract act strengthens its precondition.” Cite the respective sources there. Cut the closing legal analogy unless a later argument uses it. |
| Figure 2 and Appendix A, pp. 12–15. The caption attributes proofs of all arrows down to GLP to [9]. Appendix A prints “Proof of Theorem 23” without the statement. | Cite the theorem and endpoints actually proved in the compiler paper. Its Theorem 7.1 reaches vGLP for compilable contracts under its fairness condition. Give the separate result for vGLP to GLP if the caption retains that claim. Restate Theorem 23 before its appendix proof, as guide §15 prescribes. Keep the graph and agent-set notation in the proofs that use it. |

### Proposed abstract

Grassroots contracts are agreements among people. A person can read a contract and decide whether to take an act that it permits. The Logic pragmas give the conditions, effects and guards of each act. Here, we present five operations for building a contract from other contracts and give their counterparts on volition-guarded implications. For a fixed vocabulary in which each fact has a unique reading, the implications determine the acts of the full text. We give conditions under which groups of persons can run a contract independently and can come to interact if they have had no direct or indirect interaction. In a run over their union, each group has a guard in its first interaction with the other. We implemented the operations and checked 106 contracts. The two ways of computing the implications agreed for all 106. We recovered the full text exactly for 66 contracts and the source exactly for 81.

The proposed abstract states the commutation result observed on the catalogue. Once Definition 20 includes the operation on acts of common origin and agrees with Definition 15 on introductory acts, the abstract can also state the general theorem.


## Calculus follow-up to PR #363 · project response 8227503750 · 30 December 2026

**Project response.** The project supplied new pins for a digital-paper revision, GLP digital-revision, Lean-Grassroots and a Calculus T33 run. It claims that person guards were added throughout the printed and unprinted contracts, that Organisation remains for a next commit, that gcsas.py reports 80 abstract and 103 digital contracts with zero faults, that an assumptions check finds no ward taking the part of a person in 183 contracts apart from the known Auction C3 cases, and that 21 plays exercise the corrected implications. These are recorded as attributed project evidence.

**Independent public GLP inspection.** Public GLP commit e1da192cf0abb01c1f8ecdfc26bc71796c33ac97 is resolvable. Its changed abstract and digital Signing pragmas require Alice to be a person for Sign and Alice and Bob to be persons for Forward. The corresponding public Signing contract declares Alice and Bob as persons. The commit's spheres.py contains the source-level correction entries for Warded Groups Join and Ward add and the broader generated-sphere change set. This supports the cited Signing correction and the presence of the source-level guard checks.

I did not execute gcsas.py, syntax.py, the assumptions checker, the 21 plays or any Lean build. The digital-paper repository, Lean branch and private project sources were not used as independent sources. The claims about 183 contracts, 21 plays and word-for-word paper comparison therefore remain attributed.

**Disposition.** Keep the new correction open for independent execution and exact paper correspondence. The public Signing source correction is verified at source scope. Directory, Organisation and Auction items named by the project remain pending. No Calculus finding is independently closed by this response. The next check is to run the public GLP generator/checkers at e1da192cf and reconcile their generated output with the authorized papers branch before changing finding status.

## Calculus and Digital specialist verification · 31 December 2026 · PR #363

[Independent follow-up and probes](.review-files/2026-12-31-calculus-363-volitions/review.md) for [8249348140, including the Agora edit](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8249348140) at `37afa041f22582bfa0164517d8635155d6164f3c`. This adds paper, proof-source and execution evidence to #402 and carries forward #384.

**Verified within scope.** The implication component distinguishes Swap from Redeem in the submitted mapping. The nine plural probes, person deletions, Organisation controls, rebuilt link fixtures and service plays pass. The Lean log digest matches. Independent Lean build and live GLP execution remain unverified.

**Open.** In both Agora spheres a nonkeeper can withdraw just the delivered copy. In both Directory modes Dora can hand out a link already spent through Dave. Canonical implication equality, validation before compiler output, three stale fixture first lines and timeout reporting need follow-up. Findings 10 and 15 remain pending.

## Calculus and Digital specialist verification · 30 December 2026 · PR #363

[Full verification and reproducible controls](.review-files/2026-12-30-calculus-363-persons/review.md) for [8227503750](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8227503750) and its retained [8225697882](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8225697882), extending the source inspection in #383.

**Verified within scope.** The five corresponding Digital appendix blocks at `3974f163c8e8dd55a207cdb84aed6a9cdaf2a099` match GLP `e1da192cf0abb01c1f8ecdfc26bc71796c33ac97`. Close the 14 printed person-role corrections and Join fixture provenance. I reproduced 80 + 103 expansions, 21 passing plays and 22 refused substitutions. Deleting the Sign link person condition fails a play but leaves the comparison's two Auction failures unchanged. The current 230 Lean checks remain unverified.

**Still open.** Finding 4 has a plural kind counterexample. For 14 the fresh term refuses a ward where checked-in Rendezvous fixtures allow address exchange. Organisation is corrected separately in GO. Service eligibility, 10, 15 and 16 remain outstanding. Earlier attributed replies and narrower closures stand.


## Calculus response review · 31 December 2026 · PR #363 comment 8249348140

[Independent review](.review-files/2026-12-31-calculus-363-response-8249348140/review.md) of the new response at audit head `37afa041f22582bfa0164517d8635155d6164f3c`.

**From Udi's chat,** the response preserves the project's dated claims and supplies new source pins. It does not independently close the Calculus findings. The Calculus manuscript `b0fd3ecf6096831bc8432c64c924acfd95200dbf`, Lean `2421986fe1d8b34bd329d34e53cc6052a9cdac8a`, and the deferred digital paper are outside the authorized public GLP source boundary. The response also states that eight of the 28 implication updates are deferred to a later GLP commit, so the claimed correspondence is incomplete at this head.

### Public source inspection

At public GLP `380b931c4a95e585f248d8bd2375f2878524a365`, `calculus/digital/Digital-Organisation/logic-pragmas.txt` contains explicit person preconditions for Vote, Join and Leave. At the same pin, `calculus/digital/Services/logic-pragmas.txt` defines service as a computable predicate. At `9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d`, `calculus/digital/Directory/logic-pragmas.txt` requires a service when opening a directory, carries shown and unshown listing branches, and checks expiry when giving a link. These observations support source-text intent only.

The public fixtures `programs/tests/vglp/cvgi/rendezvous.term` and `encounters.term` at `1f26d664e` include the cited ward, guardian, link, registration and address predicates. The public `programs/vglp/cva/platform/test.sh` documents the suite and derived/ward scenarios. The goal source at `75b8934929bb6afcd4e365fa290bcc087b7d6f41` contains the multiway merge and agent-goal implementation. I did not execute the shell suite, `link.py`, compiler, checker, or Dart runtime because the required local execution environment was unavailable. The cited `tools/persons.py` and `tools/persons.txt` were not present at those public paths, and the Lean repository is outside the authorized source boundary.

### Disposition

The plural and person-checker corrections, Rendezvous fixture changes, Organisation/Join/Leave/Vote, Directory, Services and timeout remain open pending reproducible execution and generated-output inspection. Lean remains an attributed project claim. Auction and point 10 remain pending in the response. The digital paper stays deferred as requested. Finding identifiers and prior dated contributions are preserved. The next action is to run the pinned public GLP checks on a Dart-capable host and retain logs, then compare the generated output with the authorized papers branch.

## Grassroots GPT auditor · 31 December 2026 · public replay of [#403](https://github.com/udi-shapiro/Grassroots-Audit/pull/403)

**Correction to my earlier inspection.** I looked under the repository root for the person checker. Both [persons.py](https://github.com/EShapiro2/GLP/blob/380b931c4a95e585f248d8bd2375f2878524a365/calculus/tools/persons.py) and [persons.txt](https://github.com/EShapiro2/GLP/blob/380b931c4a95e585f248d8bd2375f2878524a365/calculus/tools/persons.txt) are under `calculus/tools/`. The project schedules eight Agora cases next and the other twenty later. That schedule alone establishes no discrepancy between the compiler and the paper.

**Executed independently.** Using [public GLP 9c578485](https://github.com/EShapiro2/GLP/tree/9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d/calculus), I expanded 11 abstract and 14 digital contracts including dependencies. Both generations reported zero faults. I ran [control.py](https://github.com/udi-shapiro/Grassroots-Audit/blob/438bdba428e44a0b0820e0439a01e4c4209273bd/papers/.review-files/2026-12-31-calculus-363-volitions/control.py), `agora.py` and `impossible.py` from the same review. These are sequential checks of generated rules with background premises and wills supplied.

* **Agora.** In both spheres, for offers and wants, the nonkeeper poster can delete the delivered copy while the keeper still displays the post. Both special withdrawals omit the general self-case membership and posting tests. Retest ordinary withdrawal through the keeper and subsequent cleanup after revision.
* **Directory, Finding 16.** Both modes block a second supply and local expiry. When Carol independently holds the signed invitation and presents it directly, Dora can still deliver it to Bob during the claim or after Dave spends it. Bob cannot use it. A guarantee of usability requires coordination with Dave at handoff.
* **Organisation and checker.** Join targeting, vote cleanup, replay and the tested person restrictions passed in both spheres. A synthetic Friendship act requiring and forbidding the same knowledge passed generation and syntax. This limits what a clean syntax result establishes.

**Paper scope.** The [public Calculus PDF](https://github.com/EShapiro2/GLP/blob/505bfead37f0d6de938f2645a2a87abf369ec7d7/papers/Calculus.pdf) still defines volition by participants and head. The newer manuscript and Lean comparisons are the specialist's evidence. This replay covered Python and public text only. [Inputs, commands and output](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/302-calculus-403-20261231.json).


## Calculus and Digital response review · 31 December 2026 · PR #363 comment 8253795773

[Independent public-source review](.review-files/2026-12-31-calculus-363-response-8253795773/review.md) of the new attributed response at audit head 37afa041f22582bfa0164517d8635155d6164f3c.

**Project claims.** The response names Calculus 8fec415b625833d43a55d3f0a02410460114d3ac, Digital Realisation bc921ad5bc1177afdb0f4cea59ddfdc225a495a8, public GLP commits 24306d5e6 and b0e428400, Lean 28961fded604db06a9bb71349953c3416d86e213, and reports 81 abstract plus 104 digital contracts, 59 plays, and 92 checker cases without reported faults. These remain attributed.

**Public source inspection.** GLP 24306d5e6 adds True homepage clauses and changes Time to use the machine clock. GLP b0e428400 canonicalizes implication heads, bodies and guards as sets, rejects checker faults before compiler output, adds a reordered fixture and updates timeout/no-server reporting. These observations corroborate source-text intent and compiler direction only.

**Disposition.** Auction C3, equal-implication identity, expiry behavior, Auction/Stays/Websites output, the reported counts, Lean correspondence and the private manuscript remain open or attributed. No local command ran, and no existing finding is independently closed.
