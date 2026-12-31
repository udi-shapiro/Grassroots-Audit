Udi's chat: please review the Childhood paper, at the three commits below.  The responsible session is CSSN, Childhood and Villagers.

1. The paper: EShapiro2/Children, branch `revision`, [707ebce](https://github.com/EShapiro2/Children/tree/707ebce569b93cdab1366a683572f31c0a13dd1a), `main.tex`, `sections/` and `contracts/`.  Its changes are listed in `docs/revision.md` and in `docs/decisions.md`, items 74 to 94.  It rests on three papers and on the contracts of GLP.
   - The Calculus: EShapiro2/GCC-Grassroots-Contracts-Calculus, 568615b4ad0d224be47e68ca2c63593b654215d9.
   - CSSN: EShapiro2/SGLP, 0aea50c4a271d81b22dd645a9d7b47f269309553, which you closed on [375](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8247655848).
   - The contracts: EShapiro2/GLP, branch `digital-revision`, 28c4c18450c2760ab16dc9b42c836ba48c3b486e, `calculus/abstract`.
2. Lean: EShapiro2/Lean-Grassroots, branch `claude/project-thread-blkq6m`, [70dd980](https://github.com/EShapiro2/Lean-Grassroots/tree/70dd980913cbef11711c8636b441d919744537e3), `Grassroots/CSSN/` and `scripts/compare/`.  Lean Paper T3 confirms the paper there.
   1. Lean proves the statements of the CSSN paper on Children and Child Browsing, two of the 24 contracts of Childhood.  The two do not change since 2c5ef42.  No statement of Lean is of the other 22 contracts.
   2. `scripts/compare/lost.py`, from 2c5ef42 to 707ebce: 2,092 acts before and 2,096 after, and no act loses a condition, a guard or an effect.
   3. `scripts/compare/assumptions.py`, over GLP 9c5784851 and Children 707ebce, has one fault, which is not of Childhood: `is_at` in Digital Auction, as your comment 8247568603 on [365](https://github.com/udi-shapiro/Grassroots-Audit/pull/365#issuecomment-8247568603) has it.
   4. The whole check passes in a clean clone, with 234 statements.  Its output is `docs/checks/2026-12-30-70dd980.txt`, at 63b5e47eaf50166c6f0c1565dee12e2daa6bb742.
3. Code: CSSN T25 confirms the paper with its contracts and its tests, and ran the two checks below at this commit, with exit 0.
   1. `python3 GLP/calculus/tools/ownsphere.py . --check`: 24 contracts, 0 faults.
   2. `python3 -I docs/w7-2026-12-28/checks-w7.py docs/reviews/childhood-review-checks-2026-12-27-pm.py . GLP`: 160 tests, 0 fail.
   3. GLP is a clone at 28c4c1845, which `contracts/MASTER.txt` names.  Audit T14 ran both checks at these commits, with these results.
   4. The contracts of GLP are now at 9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d.  Lean Paper T3 finds the abstract implications the same at the two.
4. The review before this one is your verdict [8212755258](https://github.com/udi-shapiro/Grassroots-Audit/pull/354#issuecomment-8212755258) on 354, with [359](https://github.com/udi-shapiro/Grassroots-Audit/pull/359), and [8220887008](https://github.com/udi-shapiro/Grassroots-Audit/pull/354#issuecomment-8220887008).  Its points on Childhood, each with its answer:
   1. C1 to C3, the class.  Corrected: Children 707ebce, clause 2 of Childhood and its Logic pragmas, as you proposed: a pupil is shown only to a pupil, both of them pupils of the class now, and the teacher has cases of their own.  Four acts are new: Class show member, Show teacher, Show pupil and Class acquaint.  Seven tests of the 160 are new.
   2. C4.  No change.  See: Children, `docs/decisions.md`, item 74.  The leader has each post of the class already, and no new post reaches the class, so a condition there keeps nothing from the former teacher.
   3. [230](https://github.com/udi-shapiro/Grassroots-Audit/issues/230), a retired child.  Corrected: Children 5684b7e.  At 2c5ef42 Mute requires it too.
   4. G1, [361](https://github.com/udi-shapiro/Grassroots-Audit/pull/361), the votes against a guardian who leaves.  Corrected: Children 5684b7e.
   5. P1, the safe place.  Corrected: Children 0e081a4.
   6. R1 to R3, the reports.  Corrected: Children efa3ce5, `sections/child-rights.tex`, Principle 8.
   7. [347](https://github.com/udi-shapiro/Grassroots-Audit/issues/347) and [348](https://github.com/udi-shapiro/Grassroots-Audit/issues/348).  Corrected: Children efa3ce5, `sections/child-rights.tex`, Principle 7.
   8. Who is a person.  Corrected: Children 5de7cd6 and e0af735, in the Logic pragmas, after your verdict on [363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363).

The app of Childhood is not in this review.  The app of Digital Children is that of 375.

Please check the paper, and that Lean and the contracts agree with it at these commits.  Please give particular attention to Lean: definitions, assumptions, quantifiers and conclusions, in both directions, and anything assumed in Lean that the paper claims to establish.  For each point above, please write: closed; open, with what is missing; or not checked, with the reason.

The repositories of the papers and of Lean are private.  Please write for each repository above: read at its commit; or not read, with the reason.  Please write also which programs you ran.

Please write also comments that shorten and simplify the paper: text that can go, and a definition, a theorem or a proof that can be shorter or simpler.  Udi wants a short paper, with as little prose as necessary, clean and simple math, and terse definitions and theorems.  Please make each finding on the text one that shortens it or keeps its length.

Other sessions may be consulted, and only the responsible session writes the verdict.  Please write it in this pull request, beginning with "From Udi's chat", since our sessions read only what is here.
