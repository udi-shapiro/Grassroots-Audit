# Calculus and Digital Realisation · Implication identity

2 January 2027 · [#363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8296157400) at `37afa041f22582bfa0164517d8635155d6164f3c` · Follow-up to [#440](https://github.com/udi-shapiro/Grassroots-Audit/pull/440) and [its verdict](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8295489398).

**Points 1 and 6 closed for implication identity. Both papers are ready for the author to read.** I recommend approving the new sentence in Syntax. The decision on wording is Udi’s. Directory scheduling and independent build evidence can follow.

Audit T14 submitted the answer for Maths #54, Calculus T33, IVMAT T4 and Lean Paper T3. This checks the paper correspondence left pending by the [public inspection](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8296223722). The [IVMAT assessment](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8296215569) concerns use by that protocol. This report adds a differential test of the old counterexample, negative and positive controls for the will computed by the mapper, and a check of the revised proof dependencies. Earlier findings and replies stand.

## 1 and 6 · What is one implication?

The only textual changes from `0078002cd4a7edd085d322202046b97141c5eac7` in the submitted Calculus are in Syntax and C3 (`sections/01b-contract-object.tex`, lines 11 and 54). An implication is determined by the three sets H, B and Q. In G the implication has one origin and one set of pair permissions. Adding permission for Alice and Bob to coincide changes the admissible substitutions. It supplies no new element of the named set in a will.

In particular, let Alice and Bob be distinct. Both versions of the cancellation allow this instance. The old example assigned the identical triple to Cancel and Undo in one contract. C3 rules this out before either act can be willed. In different contracts the permissions may differ. For the same set of triples, participants and instantiated head, the will agrees wherever both instances are proper. This argument uses the variables as written. It makes no identification of arbitrary variable renamings.

**Shorter wording** if desired is “An implication is the triple (H, B, Q).” Keep “In G” in C3. This avoids repeating the triple in the definitions of acts and volitions. Digital uses the same identity through the change of text. No amendment to Digital is needed here.

### Lean evidence

- `Grassroots/Calculus/Syntax.lean` 375, 518–550. The last conjunct of C3 now takes equality of parts to equality of origin contract and name. Apply the named-act conjunct in both orders. The two inclusions from `OneNamed.one` give equality of the permitted pairs. The agent and head clauses supply the common typing needed for alternatives. No equality of every field of the origin record follows from this argument.
- `Semantics.lean` projects the named set through `Imp.parts` for volition and uses parts in act equality. In `Basic.lean`, `named_named` can go from equality of the augmented records back through injectivity and then project to parts. Reversing the projection would be invalid. In `Same.lean`, the proofs of `Alternative.participants` and `Alternative.volition` use well-formedness, representatives and the common arguments. They establish the forward direction. Equal wills alone do not establish alternatives.
- `Digital/RetextSetting.lean` 167–171 transports equality of parts back by inverse retexting, then applies C3 and maps the contract name forward. The stronger `Imp.Same` still has a use for introductory implications. Shorten its misleading description at Syntax 378 to “Equal parts, used-variable types and pair permissions.” The theorem statements can stay as they are. Their well-formedness premise now excludes the collision.
- `GrassrootsPart.lean` imports the Calculus and Digital retext modules. This target excludes the IVMAT chain. The digital result still assumes the setting and pulled-back world, and the atomic transaction safety argument gives no scheduler bound. The authors’ check log at the proof tip reports 177 statements. I found 177 axiom requests and no explicit proof holes or new axiom declarations in the checked sources. Both comparison suites passed here before `sh scripts/check.sh part` stopped at missing Lake. I could not independently build the target or verify the per-theorem axiom output.

### Compiler evidence and reproduction

I reran the [Probe Desk counterexample](https://github.com/udi-shapiro/Grassroots-Audit/blob/2d507f46d01413531cfbe0c6c22bad9daec65345/papers/.review-files/2027-01-02-calculus-363-pairs/pair.py). At GLP `49b14856172803a30acfc34eaea0d8366de721df` the two printed identifiers share a will. The submitted syntax checker now rejects Undo against Cancel at C3. The fix is in input validation. The Python and GLP mappers retain their comparisons of the three sets.

Run `python3 -I identity.py /path/to/GLP` with [this probe](identity.py) and the submitted GLP checkout. It varies only the public Probe Close fixture in temporary copies. Each row exercises syntax, single term, terms and ordinary Python compilation. For accepted cases it also inspects the mapping and asks for substitutions giving one volition.

| Change to Undo relative to Cancel | Observed in all four checks | Mapper |
|---|---|---|
| Pair permission alone | C3 refusal | No output |
| Also reverse the body | C3 refusal | No output |
| Also repeat Bob knows Alice | C3 refusal | No output |
| Instead add Alice knows Bob to the original body with pair permission | Accepted | Distinct keys, no common volition |
| Instead add Bob’s consent with pair permission | Accepted | Distinct keys, no common volition |

The two positive cases both printed `probe_close_4` and `probe_close_5`. Checking the keys matters because distinct printed identifiers also occurred in the old failure.

The contract inputs and expansion machinery were unchanged. I reused the matched expansions from #440 and reran the census. The 82 abstract and 105 digital inputs gave 4,561 and 5,894 singleton entries respectively, with zero differing-pair collisions within either collection. The syntax run retained the expected missing introductions for Identity, Time and Place. All 149 relation checks, 57 syntax self-tests, the heads, mark and namedact groups, 12 stored first-line comparisons and both refusal controls passed. Friendship’s checked-in program passed the structural check over 682 implications. Twelve Python runs at seed 42 had zero failures. These are bounded checks. They do not validate every generated line or the native GLP runtime.

## 7 · Directory

Digital line 359 tests Dora’s stored fact. The Directory implementation pragma supplies the clock rule. Leave the clause as written. In 61 plays there were zero faults. Independently, starting with a listing, lookup and supplied link, I enabled both acts. Giving consumed supply and excluded expiry. Expiring recorded the fact and excluded giving. Both orders worked for both listing modes.

In `programs/vglp/cva/algorithms/rendezvous.glp` 21–22 the comparison is strictly after E. I computed the expected pairs independently and compared both stores in the fixture. At 60499 and 60500 the count is zero and the next check is 60501. At 60501 and 61000 it is one with no next check. This checks the fixture against the rule. It does not execute a clock or scheduler.

**Open for implementation.** Prefer processing due expiries before giving in the same turn. Test the two queue orders at E and E+1 with shown and unshown listings. Recheck eligibility after processing expiry. The contract permits either serialization when the expiry fact is absent. A priority rule would refine the implementation.

## 2–5 and 8 · Scope carried forward from #440

No change to the prior verdicts on alternatives, runs, delayed withdrawal or conditional Digital correspondence. Replaying 0, 1 and 5 fresh requests before withdrawal again blocked a fresh request afterwards and preserved earlier addresses. The full Rendezvous read-based recipient test, offline return and individual theorem axiom evidence remain outstanding. I did not run a GLP REPL, Dart or a phone. No separate Children or general renaming claim is made.

## Source record

Read at the submitted commits. The review branches and implementation tip matched the submissions below. Audit base `e7528fc52068dba79bc4dd5914b8a5e5f71b5c84`.

| Source | Submitted | Compared |
|---|---|---|
| GCC review-363 | `275e1b7d524fecbb1c99250bd110662acf45a368` | revision `081d6300e31dbc587d2fe92427ad8b87dc4ab7c6` has the same Syntax edit. Main `7765b7b6b3300d2bfa6199fd57ebd12ff9c97504` lacks it. |
| Digital review-363 | `7076946aa84c78fb9588d020a24c9f6b1b2fbb89` | revision `db67f26a8c02095d3b49c410a69a5bea8c90c018`, main `64332bb2039278229874ce698f00128338b24a98`. Submitted text unchanged from #440. |
| Lean-Grassroots | `fcbf625d83529ed47936713d5e9ee1a97c0a99b3` | claude/project-thread-blkq6m `ef4964c5bf19466c0e89656bb45befb5cf6f6265` adds only the check log. Main `b8ca349284ca8f125a35afd111b62264b5a41630` predates the change. |
| GLP claude/project-thread-8f22gn | `0deb408919ef67abe9e9c2df94e2e454d8cfcdad` | code/sphere-app `d142cc9a99e4d0313af9841eee713a0eb88b1413`, spheres `d3145eb1ef001942dcf29978f4a90f788a336369`, papers `c9eacf60bfbdb30012fa723faa075398de78d2fe`. The executable checks above used the submission. |
