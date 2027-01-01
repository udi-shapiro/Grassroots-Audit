# Childhood PR410 follow-up: Children 8cc0830

## Scope and revisions

This report independently reviews the substantive submission in [Audit PR #410 comment 8260776958](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8260776958), not the earlier public-only follow-up.

| source | exact revision reviewed |
|---|---|
| Audit PR head | [8f7df80d60f947e983a0cc9ddd4e5d5674be05f6](https://github.com/udi-shapiro/Grassroots-Audit/commit/8f7df80d60f947e983a0cc9ddd4e5d5674be05f6) |
| Children paper | [8cc083002484f63e4747838f654ed85108ab6472](https://github.com/EShapiro2/Children/commit/8cc083002484f63e4747838f654ed85108ab6472) |
| SGLP/CSSN related text | [78fc92ea579b849cd05efe9e262d00424a520928](https://github.com/EShapiro2/SGLP/commit/78fc92ea579b849cd05efe9e262d00424a520928) |
| Lean-Grassroots | [08e107c8f81cc9289b485af608938ad433ee9d87](https://github.com/EShapiro2/Lean-Grassroots/commit/08e107c8f81cc9289b485af608938ad433ee9d87) |
| GLP inherited digital tree | [4d0fc9d1781cb213dc39649b6390b5e384cdf64e](https://github.com/EShapiro2/GLP/commit/4d0fc9d1781cb213dc39649b6390b5e384cdf64e) |
| GLP generated assets inspected | [5c182138c7cc60198c61dc0a1dc8894430659559](https://github.com/EShapiro2/GLP/commit/5c182138c7cc60198c61dc0a1dc8894430659559) |
| GLP Childhood sphere term | [b23c0e2f2ae7e515ed206d4c01e44dfb973c750](https://github.com/EShapiro2/GLP/commit/b23c0e2f2ae7e515ed206d4c01e44dfb973c750) |

## Paper

The Children commit has exactly three changed files: the handover note, `sections/read.tex`, and `sections/text-children.tex). The two substantive edits are correctly characterized in the submission.

* Consent now states that when an act may be taken jointly, every joint actor consents. This is consistent with the contract language and with the existing logic-pragmas convention that all listed guards consent.
* The former combined group-entry prose is split into **Children join** and **Child add**. The first entry states the leader, friend, guardians and consent requirements plus the Alice–Will/Alice–Bob condition. The second states the alternative Alice–Will-friend condition while retaining the same consent participants. This is the plain-language counterpart of the distinct `Children join` and `Child add` entries in the current logic pragmas.

I compared the surrounding wording and the contract definitions. The split is materially clearer and does not add or remove a contract act. “With the same consents also if Alice and Will are friends” is concise and correct in context; for maximal accessibility it could say “with the same consents, and in addition Alice and Will are friends,” but this is an editorial suggestion, not a finding.

The current `docs/not-yet-true.md` explicitly records the remaining real-phone, browser, play and clause-9 work. Those disclosures are not findings under the standing routing rule.

## Lean-Grassroots

There is no paper-specific formalisation of this plain-text revision. Lean head `08e107c...` still documents the older CSSN/Children source and says that Lean does not check the plain-text boxes; its formal coverage is partial and does not establish the two edits. The head has no GitHub push workflow run available to this review. Therefore CH-410-L1/L2 remain open/not independently checked, exactly as in the prior verdict; this submission does not close them.

## GLP, contracts and generated program

The Children contract files are unchanged by the paper commit. At Children `8cc0830...`, `contracts/Children/full-contract.txt` has blob `0e2c90c24b5ddba8d8f3ac46b33fe6abb9dda11b`, identical to the file at `681a923...`; the current logic-pragmas file has blob `a2438c682298aeb962be51fbd8c45826698c6375`. Its separate `Children join` and `Child add` entries agree with the new prose distinction.

The GLP assets I could inspect do not carry the new paper revision:

* `programs/cssn/Children.txt` (blob `f9ae6bff07ec353c6116c247cd7bcbb2f7671bb7`) still names Children `681a923`.
* `programs/cssn/Children.term` (blob `205a5dbfaa76ed900284c1d066948b696835232d`) and `cascade/Children/full-schemas.txt` (blob `128994d8574b655cee820f329222566970acbd04`) are generated assets at the inspected GLP revision.
* The Childhood sphere term at `b23c0e2...` has no source mapping to Children `8cc0830...`; it is therefore not evidence that the new paper text was regenerated into the app.

Because the paper change is prose-only and the contract files did not change, this is not a newly introduced contract semantic discrepancy. It does mean that the prior provenance/generation findings remain open: CH-410-G1/G2 are not independently closed by this text revision.

## Tests and executions

I did not run the project’s `ownsphere.py`, W7 suite, Dart compiler/runtime, scene plays, emulator, or real-phone tests in this review. The reported counts and prior agent runs remain attributed evidence. `docs/not-yet-true.md` itself records missing clause-9 plays and real-device runs. CH-410-T1/T2 therefore remain open/attributed.

## Verdict

**Accept Children `8cc0830...` at paper level.** The two substantive plain-text edits are internally consistent, agree with the unchanged Children contract and logic pragmas, and improve the presentation without changing the mathematics. Preserve the earlier disposition and IDs:

* CH-410-P1 remains accepted at paper level.
* CH-410-L1/L2 remain open/not independently checked.
* CH-410-G1/G2 remain open for exact source provenance and regeneration.
* CH-410-T1/T2 remain attributed/open for independent execution and clause-9/phone coverage.

No new finding is raised by this submission.
