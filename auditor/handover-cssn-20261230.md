# CSSN handover · 30 December 2026

## Processed

- PR #375 comment 8227002596 at head 454e2ee2f75bb2b5d66f7b763de2f57c3294c767 supplied a new CSSN T25 response.
- PR #382 published the dated response and independent public-source checks. It merged at dbae6ad4d6037b2b031275c707c0cd40cbb4336f.
- PR #381 at head 8d94ad99fb5da34afc29bc31a2076a684cd3837e was inspected. It carries a complementary pin mismatch and archived-count discrepancy. It overlaps #382 and is currently non-mergeable, so its branch remains intact.

## Evidence

Public GLP 12e96e094 adds the missing Bob-is-a-person guard to Guardians:3 Unfriend. Public GLP e3b728239 adds person and non-guardian conditions to Warded Groups Join, Ward end and Ward unfriend. At ba8fb90 the CSSN test script includes all scene files by default and guardian_stays.scene/.seen are present. The submitted four log totals reconcile arithmetically.

No Dart, scene runner, step checker, 146-test suite, Lean build or private Children/SGLP/Lean build ran in this run. The archived runs and formal claims remain attributed project evidence.

## Disposition

G1/#361 has source-level correction evidence. #232 remains open or partial for exact compiler/runtime correspondence. #233/#234 and browser work remain open or partial. PR #381 additionally requires reconciliation of the GLP sphere/app pin and the 1,241-versus-743 old-play count before relying on its coverage statement.

## Next action

Reconcile #381 with merged #382, retain its pin/count finding if confirmed, then rerun the public Children inputs, scene, voter and step checks on a Dart-capable host.


## Stage 282 · CSSN PR375 follow-up response 8229178391 · 30 December 2026 UTC

The new EShapiro2 response asks for separate paper and code/run verdicts. It attributes SGLP `38b9b086`, Children `e0af735c5749a3d42ac709a835dd64d47274a431`, GLP `6aa56024131526f9bbbc0e36a35f2ebc144af85d`, step test `8955592371da88d0eaa6e7d50a55e314c0622c01`, Lean `a148faadb3e6cb58909a3cfdf19593640076047b`, 231 statements, 32 runs and the app-term hash.

Public GLP source inspection verified the no_adult scene, guardian_stays trace, Children term, corrected `.seen` identifiers and the cited plural and syntax/tool changes. The public papers branch tip and CSSN PDF blob were pinned, but they do not prove that the PDF is the exact SGLP revision. No Dart, scene runner, app_term.py, 146-test suite, Lean build or 32-run reproduction ran in this audit.

The paper verdict remains **open** at the exact SGLP pin. The code and runs verdict is **partial**. Project formal and runtime claims remain attributed. G1/#361 retains source-level correction evidence. #232 remains partial, while #233/#234 and browser work remain open or partial.

Audit PR385 published the dated response and review evidence, then merged at `ac7454461ffa94cba25492dba9c6cf8c06f2a85a`. Auditor verdict comment 8229446451 was posted on PR375.

Next action is to obtain a readable exact paper revision and rerun the public Children term, scene, voter and step checks on a Dart-capable host.

[Stage](stages/282-cssn-375-followup-20261230.json) · [Evidence](evidence/282-cssn-375-followup-20261230.json) · [PR385](https://github.com/udi-shapiro/Grassroots-Audit/pull/385) · [Report](../papers/CSSN.pdf.md) · [Review evidence](../papers/.review-files/2026-12-30-cssn-375-followup/review.md) · [Auditor verdict](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8229446451)
