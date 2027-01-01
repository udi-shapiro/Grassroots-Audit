From Udi's chat

# Calculus and Digital Realisation · 31 December 2026

**The change to sets works for permutations. Keep the Liquid DAO special cases until the intended rule for self-delegation is settled.** I reproduced the reported generator, play and regression counts. Both Auction syntax checks fail. A trial change cleared both without changing either expanded schema.

This follows [#363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363) at `37afa041f22582bfa0164517d8635155d6164f3c`, [8249795848](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8249795848) and [#403](https://github.com/udi-shapiro/Grassroots-Audit/pull/403). [Audit T14's submission 8253795773](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8253795773) attributes the answers to Maths #54, Calculus T33, Lean Paper T3 and IVMAT T4. [The public inspection](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8253903190) in [#402](https://github.com/udi-shapiro/Grassroots-Audit/pull/402) at `62e970dd19f8285acf10a39537a713e829db1f94` left execution, private manuscripts and Lean unverified. This adds those source comparisons and the executable checks below. The numbering below follows the reply. Original finding numbers and previous contributions stand.

## 1–3. Closed for the revised definitions and order

- **1.** The earlier Calculus `b0fd3ecf6096831bc8432c64c924acfd95200dbf` already used sets. My earlier concern about order concerned their representation. In Lean at 6cbe9ce and 28961fd, `Syntax.lean` 366–386 gives `Imp.parts` by membership in the three lists. `Semantics.lean` 365–372 adds participants and the ground head to this key. A rule name or the order of a list cannot split a will. The stronger `Imp.Same` also compares types on variables and possible identifications. It is used for introductory augmentation. Keep the two meanings distinct in decision 214 by referring to 215 for the volition key. The canonical text still records origins and allowed pairs. This is no proof of uniqueness for arbitrary variable renamings.
- **2.** GCC `01b-contract-object.tex` 79 fixes both contract and implication, then compares instantiated head, body, guards, participants and created agents. The revised sentence explicitly includes the created agents. Lean `Act.Same` at 208–215 carries precisely these comparisons using the parts key. `Run.Correct` accepts such a witness at 466. This is a relation used in fairness. Structural equality of the Lean records is stronger. `IsAct.one` separately checks every equal-valued pair and the merged implication must be well formed and preserve creations.
- **3.** Digital 173, 180–183 now place ward key creation before willing the creation and map (C,A,h) to (μC,A,μh). `RetextSemantics.lean` transports implication parts, volition and sameness. In `Renaming.lean` 164–205, given a Setting, equivalences of strings for text and names and the pulled-back world, `digital_realisation` preserves the rule, gives unique corresponding runs both ways for finite nonempty populations and preserves and reflects correctness. The argument uses retexting and cancellation. At 211–215 `atomic_transactions` projects a run to a safe transaction run. Neither result establishes key provisioning, availability, compiler correctness or the execution of particular apps.

## 4. Finding 16 partial · separate supply, time and use

The revised service wording agrees across Digital 129 and 248. Both Open acts test service, person and guardianship. Services delegates the computable service flag to the developer. The flag cannot establish network reachability. The six non-Identity appendix blocks checked against the printed logic agree after normalizing formatting from the names line (Encounters, Services, Rendezvous, Directory and the two anonymous contracts). Rendezvous 4 includes the guardian telling the active ward of a known server, with both guards.

**Closed narrowly.** In both shown and unshown variants, [controls.py](controls.py) found that a second supply of the same link fails even across directories and modes. Give consumes the matching supply and lookup and requires absence of Dora's expiry fact. Dave's expiry separately blocks Use. A link that Carol already presented or spent can still reach Bob. I accept the clarification that Directory does not promise unusedness. Bob can request again.

**Open.** Digital 271 says Dora then gives a link. Even with a listing, Lookup succeeds with an empty buffer and Give cannot follow. The implementation notes themselves allow an empty buffer after Alice has been offline. Even after Supply, Expire supplied can precede Give. At the level of the expanded rules Expire and Expire supplied test registration or supply and absence of the marker. Neither tests a clock. A delayed marker also permits handoff before the expiry update. Fairness supplies no priority. The phone's obligation to maintain this fact is an additional assumption.

Shorten the promise to “While the listing and lookup remain, Dora can give Bob a supplied link she has not marked expired, removing it from her buffer.” If real time is intended, check the signed deadline at handoff and redemption or require a clock invariant before every such transition. State the empty-buffer outcome. Directory specifies a day and no clipboard, while Rendezvous specifies an hour and clipboard. The inspected `new_link/link_at` adds 60 minutes with no directory parameter. Make the purpose explicit at creation, route the two lifetimes and clipboard actions there, and test both through the app. Supply alone does not prove prior non-disclosure.

## 5–6. Closed for the reported failures

- **5.** Agora no longer offers the two unqualified own-withdrawals. The digital interface has one Withdraw action. In both spheres I tested Offer and Want with both member and keeper. After delivery to Bob he cannot remove his copy first. Withdrawal at the keeper followed by Withdraw delivered clears the copies and delivery record. The keeper's own withdrawal works directly. The marker `posted_item` remains and prevents repost of that identifier. Replace “no fact” with “no displayed copy or delivery record”. A single parameterized test over these eight cases suffices. The wider negative search including Childhood remains attributed.
- **6.** The [previous contradiction probe](../2026-12-31-calculus-363-volitions/impossible.py) now stops at generation with exit 1 on the conflicting knowledge premises. `gcsas.py` 4494–4499 matches predicate, arity and arguments including wildcard positions in the negative literal. This detects direct contradictions. It is no decision procedure for reachability.

## 7. Partial · forty matches and a counterexample to deletion

[pairs.py](pairs.py) checked the 20 named pairs in each sphere as sets of head, body and guard literals after specialization. All matched. Deposit additionally needs Type fixed to coin or bond(Day). The tally per sphere is four deposits, four personal payments, five organisation payments, three DAO cases and four Liquid DAO cases. Meet additionally requires the post, reply and matching conditions absent from Acquaint. Keep both.

**Liquid DAO 1.** Found gives Alice both stewardship and membership. Her knowledge of herself is reflexive. With no prior delegation, Delegate own with Dave = Alice and Delegate to the steward with Carol = Alice both permit the same self-delegation. General Delegate permits Alice = Carol and Alice = Dave but lacks Carol = Dave. All three equal therefore violate properness. [controls.py](controls.py) checks the bodies and effects. [mapping.py](mapping.py) independently obtains no single-agent general case and two unskipped single-agent special cases from both Python compilers. General and specials use distinct implication keys. Count own also retains a further possible identification, though then its vote premise and absence test conflict.

Do not delete by matching the three sets alone. If self-delegation is intended, preserve one explicit case or specify exactly the allowed partitions. Adding Carol = Dave alone to the list would also allow a non-steward to delegate to herself. If self-delegation is unwanted, forbid it on both special paths. Test the all-equal and non-steward cases separately. Even when effects coincide, a will names the uninstantiated implication. Review saved wills and joint consent before collapsing alternatives.

## 8. Compiler and app partial · finding 14

I ran the [malformed-arrow and wrong-kind C1 probes](../2026-12-31-calculus-363-volitions/badarrow.py) on b0e428400 and 4b86ddf. Both emit the valid example. Both invalid inputs exit 1 without the act. The previous [named probe](../2026-12-31-calculus-363-volitions/named.py) on the active compiler separates Swap from Redeem and retains both Unfriend orientations.

**Order closed for the Python cases.** Reversing H, B or Q independently on an in-memory Befriend copy gives one key and two matches. Dropping an element separates the keys. `cvgi.glp` compares the three sets by mutual membership and the reordered fixture is present. **Hardening.** Repeating H in memory keeps the key yet gives zero matches. Python `same_volition` checks list length, as does GLP `same_0`. Normalize once before matching or assert duplicate-free input. This tests compiler records, without establishing a source contract that reaches them.

| First-line contract set via terms.sh | b0e428400 | 4b86ddf |
|---|---|---|
| Friendship, Websites, Constitution, Disputes, Organisation | match | match |
| Bonds, Denominated, Encounters, Stays | differ | match |
| Dating, Rendezvous | differ | differ |
| Auction | C3 blocks generation | C3 blocks generation |

Regenerate or explain the two remaining differences now. Refresh Auction after approval. The script compares the first line only. It does not validate the rest of a fixture, pragmas or a scene.

**Diagnostics.** I ran the extracted waiting function on both versions with one terminated and one unterminated scene. Both waits print. The no-server harness substitutes service(no) and removes Alice's expected Open server in scene one. Comparing a truncated expectation with the entire multi-scene fixture can signal a difference solely from truncation. Assert exactly one expected removal against the same first scene and require successful runtime exit. No Dart, GLP runtime, live no-server scene or phone execution here.

**Expiry open.** The admission in the reply is correct. At d0dcacd8c and the active implementation, `rendezvous.glp` 7–13 uses 60,000 times the minute, then strict greater-than. Directory delegates the same check. For expiry 60,500 ms, clock 61,000 yields 60,000 and false until 120,000. Even a generated minute-aligned deadline E fails at E+1. Compare actual milliseconds with E and test E−1, E, E+1 at both agents. This is arithmetic on the source rule.

## 9. Lean source closed with a provenance correction · build unverified

At 6cbe9ce the shorter `ExampleRun.lean` 655–674 projects the participants and implication. Every Acquaint participant is a guard, including 2, while w9 permits only 0. Factor the repeated projections into a lemma that equal parts give equal agents. Decision 215 is present. **Decision 214 still says no statement changes at 6cbe9ce.** The qualification that the types and i2_eq change is present at 28961fd. Mark the claim there about removing 28 cases as historical pending the check in 7.

Following imports from Grassroots.lean reaches all 34 Calculus and five Digital files. The proof tip retains the reviewed sources. Lean main still has the old two-field volition. I found no sorry, admit, axiom declaration or unsafe declaration in the checked active source. The submitted logs report 234 checks at 6cbe9ce and 240 at 28961fd. The latter list has 240 print-axioms commands. Running scripts/check.sh here passed the assumptions and lost script tests, then stopped at missing Lake. No local elaboration, kernel or transitive axiom result. The script allowlist is propext, Classical.choice and Quot.sound.

**Citations.** All 21 Calculus theorem references match the names, files and spans from the Lean tables. Both Digital theorem names match. Change the two Renaming.lean references from 163–204 and 210–214 to 164–205 and 211–215 at 28961fd. The empty repository macro currently displays names. Generate the spans from the same table to avoid stale links. I did not typeset the manuscripts.

## 10. Finding 15 open for approval · tested change

The 81 abstract and 104 digital selections exclude the two suspended Relay entries. Homepages is included. I ran origins.py including generation (4,516 and 5,831 acts, zero faults or origin discrepancies), persons.py (zero faults), plays.py on its digital tree (59, zero faults) and tests.py (92, zero differences). An extra invocation of the digital plays on the abstract tree cannot load Rendezvous. Plays assume wills and most computable tests. The separate syntax.py runs return 1. Replace the §6.2 universal claim for now with “77 of 81 pass. Identity, Time and Place have no introductory implication. Auction repeats is_at.” Digital has the analogous four exceptions, 100 of 104 pass.

Lean's Python comparison reads 187 catalogue entries and 918 phrases and checks 10,347 expanded implications in 183 contracts with acts. The two selected Identities have no such acts. It reports only the two C3 collisions and 797 open roles all listed. Listed roles are exceptions to inference. This result does not discharge every Setting hypothesis for a generated app.

**Proposed decision.** Let Auction be a subcontract of Local Overlay alone in each sphere. Local Overlay already inherits Place. [trial.sh](trial.sh) changed only scratch copies. Both target syntax checks passed, both expanded Auction files compared byte-for-byte equal, the comparison exited 0 and the current compiler emitted Digital Auction. The direct supercontract and hence the undertaking text change. Confirm that change before adoption, then refresh dependent texts and fixtures. Finding 10 remains pending release. The GLP papers branch advanced during review. Calculus.txt still has the pair at line 475 and Digital.txt lacks the explicit triple equation at the new tip. The PDF blob changed and I could not check its binary contents through the text connector.

## Versions and replay

| Repository and branch | Commit |
|---|---|
| GCC revision, submitted and active | `8fec415b625833d43a55d3f0a02410460114d3ac` |
| Digital revision, submitted and active | `bc921ad5bc1177afdb0f4cea59ddfdc225a495a8` |
| Lean early correction | `6cbe9ce93460b37231fedae6ae2e24d4245ee6da` |
| Lean submission | `28961fded604db06a9bb71349953c3416d86e213` |
| Lean claude/project-thread-blkq6m | `fa7f1de65c1bbde8af1233c6e7f41240c4a19dd3` |
| Lean main | `b8ca349284ca8f125a35afd111b62264b5a41630` |
| GLP digital-revision, submitted and active | `24306d5e68e72865c6ee30fa68dfec720a46abe3` |
| GLP code/sphere-app submission | `b0e428400af9ce2b0be17a25259c031e0de08e6f` |
| GLP expiry reference | `d0dcacd8c5c4ef6827afe4308ad66569e0d055b4` |
| GLP code/sphere-app active | `4b86ddfea4b7f91a5377272c9288955003e8458c` |
| GLP papers current | `93463c730bc01a6fc9ef0dd9ca94a8d010540d44` |
| GLP papers earlier | `c899123a07a9e55bc4a86dda568097b741bb259f` |

For replay use C for the GLP catalogue, L for submitted Lean, H for the app checkout. I staged each sphere's selected logic-pragmas.txt in gr, contract.txt in rev, tools and NAMES.txt under out/abstract and out/digital. Restore full digital texts with spheres.digital_contract. Run tools/origins.py in each before the controls. The probes read the expanded rules and assume the specified background credentials. They neither run distributed agents nor establish a general refinement.

```sh
python3 pairs.py out
python3 controls.py out/abstract/sasx out/digital/sasx
python3 mapping.py H/programs/vglp/cva/compiler/cvgi.py out/digital
sh H/programs/tests/vglp/cvgi/terms.sh out/digital
python3 L/scripts/compare/assumptions.py C/calculus out
bash trial.sh
```
