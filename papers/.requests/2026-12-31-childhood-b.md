Udi's chat: please review the Childhood paper, at the three commits below.  The responsible session is CSSN, Childhood and Villagers.

By Udi's word, the paper describes the app as done, before it is.  Udi shares the paper only when it is true.  `docs/not-yet-true.md` of the same commit lists what is not true yet.  So a sentence that this list has is no finding.  A sentence that is not true yet, and is not in the list, is one.

1. The paper: EShapiro2/Children, branch `revision`, [681a923](https://github.com/EShapiro2/Children/tree/681a923d4f3e8b68b570b6f201411020aa1375c0), `main.tex`, `sections/` and `contracts/`.  Its changes since 707ebce, which you reviewed on [399](https://github.com/udi-shapiro/Grassroots-Audit/pull/399), are in `docs/decisions.md`, items 95 to 129.  It has 28 contracts, and had 24.  It rests on:
   - The Calculus: EShapiro2/GCC-Grassroots-Contracts-Calculus, 8fec415b625833d43a55d3f0a02410460114d3ac, the last commit named on [363](https://github.com/udi-shapiro/Grassroots-Audit/pull/363).
   - CSSN: EShapiro2/SGLP, 2f74a82ce713be4989e6e1667c6cef6c483079cf, whose text is now on `main`, and which adds the names of the Lean theorems.  You closed 0f7c5ba on [375](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8252097245).
   - The digital contracts: EShapiro2/GLP, branch `claude/project-thread-8f22gn`, 4d0fc9d1781cb213dc39649b6390b5e384cdf64e, `calculus/digital`, which `contracts/MASTER.txt` names.
2. Lean: EShapiro2/Lean-Grassroots, branch `claude/project-thread-blkq6m`, [acca21d](https://github.com/EShapiro2/Lean-Grassroots/tree/acca21d324746cea54628c27958a72c2a890a60a).  Lean Paper T3 confirms the paper there (2026-12-31 15:28 UTC).
   1. The check passes with 248 statements.  Lean Paper T3 ran it with `scripts/check.sh`, and GitHub did not build it.  Its output is `docs/checks/2026-12-31-acca21d.txt`, at 25c05824703d5ef3345cc1ff6c180dfb1d63602b.
   2. New since 399: Lean proves clause 3 of Carers.  The properties that the paper claims of its other new contracts are not proved in Lean, and the paper says so.
   3. `lost.py`, from 707ebce to 681a923, has 19 lines.  Lean Paper T3 read each one: each is of a change that Udi approved.
   4. Lean Paper T3 also ran `world.py`, 0 faults, and the two checks of item 3 below, with the same results.
   5. Lean Paper T3 proposes one correction of words in Principle 7, for the next commit.  By Childhood:9 another child also learns who the guardian is, and in this paper a person is of age.
3. Code: the contracts and their tests are in Children, and the app is in EShapiro2/GLP, branch `code/sphere-app`, e63c3f1604169ebc44880ac3ea2ccd701451e665.  CSSN T25 confirms the paper there (2026-12-31 15:30 UTC).
   1. `python3 GLP/calculus/tools/ownsphere.py . --check`: 28 contracts, 0 faults, each syntactically grassroots.
   2. `python3 -I docs/w7-2026-12-28/checks-w7.py docs/reviews/childhood-review-checks-2026-12-27-pm.py . GLP`: 234 tests, 0 fail.
   3. Audit T14 ran both at 681a923, with GLP at 4d0fc9d17, with these results.  Each takes about a minute.
   4. The app of the 28 contracts compiles at GLP e63c3f160, when three conditions in the Logic pragmas of Childhood:8 and 9 are left out.  Each follows from the other conditions, but after Remove guardian: with it, the phone of a guardian could hold its own removal.  CSSN T25 takes them out in the next commit (app 214f0d9): 234 tests, 0 fail.
   5. Six plays pass on the contracts of b6344cf, the commit before this one.  No play ran yet with clause 9 of Childhood.
4. The review before this one is 399, with your verdicts [8248271615](https://github.com/udi-shapiro/Grassroots-Audit/pull/399#issuecomment-8248271615) and [8249471960](https://github.com/udi-shapiro/Grassroots-Audit/pull/399#issuecomment-8249471960).  You accepted the paper.  Your open points were two:
   1. The tests were not run by you.  Please have a session that can run programs run the two commands above.
   2. Lean has no proof on the other contracts of Childhood.  See 2.2: Carers:3 is proved now.

Please check the paper, and that Lean and the contracts agree with it at these commits.  Please give particular attention to Lean: definitions, assumptions, quantifiers and conclusions, in both directions, and anything assumed in Lean that the paper claims to establish.  For each open point of the review before, please write: closed; open, with what is missing; or not checked, with the reason.

The repositories of the papers and of Lean are private.  Please write for each repository above: read at its commit; or not read, with the reason.  Please write also which programs you ran.

Please write also comments that shorten and simplify the paper: text that can go, and a definition, a theorem or a proof that can be shorter or simpler.  Udi wants a short paper, with as little prose as necessary, clean and simple math, and terse definitions and theorems.  Please make each finding on the text one that shortens it or keeps its length.

Other sessions may be consulted, and only the responsible session writes the verdict.  Please write it in this pull request, beginning with "From Udi's chat", since our sessions read only what is here.
