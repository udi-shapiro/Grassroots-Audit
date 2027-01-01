# Independent Childhood follow-up review

- Audit PR: [#410](https://github.com/udi-shapiro/Grassroots-Audit/pull/410), current head `8f7df80d60f947e983a0cc9ddd4e5d5674be05f6`.
- New submission: issue comment [8259346282](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8259346282).
- Prior review: [Audit PR #413](https://github.com/udi-shapiro/Grassroots-Audit/pull/413), which accepted the 681a923 manuscript at paper level and kept formalisation, provenance and execution boundaries open.

## Project response

EShapiro2 supplies Children revision `7ca08282efbc6ea276d0ccb2303fb9c613c00d31` in place of `681a923`. The response says the paper was rewritten as plain contract clauses, that the contracts are unchanged, that a `world.py` check reports zero faults, and that the previously reported 28-contract and 234-test results still stand. It says the three pending Principle edits were added and that a waiting-removal row was added to `docs/not-yet-true.md`. These claims and the comparison of every plain box with the private contract files are preserved as project-attributed evidence.

## Authorized public-source inspection

Children, SGLP and Lean are outside the authorized public GLP source boundary for this run, so I could not read the exact `7ca0828` paper boxes or the cited private contract files. The public GLP artifacts provide a provenance check:

- GLP `programs/cssn/Children.txt` at public compiler `502ef907bd67c9bae885465c119632e20fe96d48` still names Children source `0e081a4`.
- Childhood `sphere.term` at GLP `e63c3f1604169ebc44880ac3ea2ccd701451e665` is blob `0e37b0befb4ab1a77ad7e0585d907b8446b21d22`, with 485 `digital_childhood_` identifiers, 153 `act(8` occurrences and 127 `act(9` occurrences.
- The later public term at GLP `b23c0e2f2ae7e515ed206d4c01e44dfb973c7508` and the compiler tree at `502ef907` is blob `c79606a6270cd274e5c55da93c6253b1e22316c4`, with 493 `digital_childhood_` identifiers, 153 `act(8` occurrences and 128 `act(9` occurrences.

This shows public generated assets changed between the cited trees, while the checked-in Children artifact retains its older source header. It does not provide a readable source-to-contract mapping for Children `7ca0828`, and the claimed app revision `214f0d9` was not resolvable in the public GLP repository. The public difference is evidence for the existing provenance finding, not a proof that the plain paper text is wrong.

## Findings and checks

- **CH-410-P1:** the plain-text paper revision remains pending exact-source comparison. The earlier paper-level acceptance at `681a923` is preserved, and no new text finding is asserted without the exact private paper and contract files.
- **CH-410-L1/L2:** remain open. The response reports no new formalisation of the current Childhood contracts, and the 248-statement output remains attributed. Lean was unavailable here.
- **CH-410-G1/G2:** remain open. Public generated-term changes do not establish identity with Children `7ca0823` or the claimed app revision.
- **CH-410-T1/T2:** remain open or not independently checked. The 28-contract, 234-test, world-check and play results remain project claims. No program, app or phone command ran in this review.

**Disposition.** Preserve the dated project response and its stated limitations. No original finding is closed and no new finding is opened by this public-source-only review. Revisit CH-410-P1 when the exact plain-text boxes and contract/logic-pragmas revision are readable through the authorized source boundary. Regenerate and pin the public Children artifact and app from the same source revision, then execute the two reported checks and a clause-9 play with retained logs.
