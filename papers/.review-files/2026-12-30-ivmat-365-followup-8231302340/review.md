# IVMAT PR365 replacement response review · 30 December 2026

## Event and scope

This review processes PR365 comment 8231302340 at live PR365 head `9a82f9abd2f9303cdc9ad618f73c81cae1d0891c`. The paper pin remains `96d8479866e382fea4cf69fafed0fec904566ec7`. The response adds public GLP pins for the contracts, maGLP paper and implementation, plus attributed Lean evidence.

## Paper

The exact IVMAT manuscript and formal correspondence are outside the public EShapiro2/GLP papers branch used by this audit. The paper verdict remains open. The project and Lean statements are preserved as dated claims. No finding is independently closed.

## Public code inspection

At public GLP code `94c8fa299f5cc17d5c1d356fb84246320797aced`, the inspected files were:

- `programs/vglp/cva/platform/steps.sh`, blob `7ef016ffab62fc6bb170f3ce4b05b141155a4c06`
- `programs/vglp/cva/compiler/cvgi_steps.py`, blob `1c1e3439afb4fe120b63884ea96008946956df04`
- `programs/vglp/cva/platform/test.sh`, blob `a778b7e224bdb062b30dcda40bd4f95498604c67`
- `programs/vglp/cva/platform/app_test.sh`, blob `ba8d95effccc558c174feb0a3126a96a64760b49`
- `programs/vglp/cva/platform/pragmas_test.sh`, blob `eab44fb9a4cb16e4192531f42c503974a73dde58`

The compare from `7e3139642c445bcf2bd27fdc5b28887342da6ac7` to `94c8fa299f5cc17d5c1d356fb84246320797aced` is one commit. It changes only `programs/tests/vglp/cvgi/auction.term`, `stays.term` and `websites.term`, one addition and one deletion in each file.

The archived output `digital-contracts-28c4c1845.txt` at audit branch commit `5f97dcd1e8e15a384a7ac35b7a936301a90ef290` contains 104 contract rows. Counting its row prefixes gives 94 rows beginning with `0`, nine with `1`, and one `noterm`, matching the claimed 94 compiled and ten unavailable/non-compiling contracts. This is inspection of archived evidence, not a run.

## Execution

No Dart, GLP, step-checker, full-suite, contract-sweep or Lean command ran in this audit run. The reported Lean exit code, test totals, zero-fault result, planted-fault detection, 57 committed acts and historical Section VG correction remain project-attributed evidence. The response also leaves one Section 8 “Own acts” sentence awaiting Udi.

## Disposition

Paper remains open. Code and runs remain partial. No existing finding is independently closed. Next action is execution of the pinned public checks on a Dart-capable host, followed by review of the public manuscript/formal correspondence and compiler correspondence.