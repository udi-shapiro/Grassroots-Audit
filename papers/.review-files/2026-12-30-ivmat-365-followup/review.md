# IVMAT PR365 follow-up

Date: 2026-12-30
Source discussion: https://github.com/udi-shapiro/Grassroots-Audit/pull/365#issuecomment-8230155689
PR head: `9a82f9abd2f9303cdc9ad618f73c81cae1d0891c`

## Source pins

- IVMAT manuscript `96d8479866e382fea4cf69fafed0fec904566ec7` is an attributed private-project pin.
- Calculus `568615b4ad0d224be47e68ca2c63593b654215d9` is an attributed project pin.
- Lean `a148faadb3e6cb58909a3cfdf19593640076047b` is an attributed project pin.
- Public GLP contracts `380b931c4a95e585f248d8bd2375f2878524a365`.
- Public GLP vGLP code `7e3139642c445bcf2bd27fdc5b28887342da6ac7`.

## Independent public inspection

At the public GLP code pin, I inspected `platform/steps.sh`, `compiler/cvgi_steps.py`, `platform/test.sh`, `platform/app_test.sh` and `platform/pragmas_test.sh`. The scripts implement the submitted step, planted-fault, platform, scene and pragma checks. Their blob SHAs are recorded in the stage evidence.

No Dart, GLP, step-checker, full-suite, contract-sweep or Lean command ran in this run. The reported counts and zero-fault result remain project evidence.

## Disposition

- Paper at `96d8479`: open, project evidence only. The exact IVMAT manuscript and formal correspondence are outside the public GLP papers branch used for this audit.
- Code and runs at `7e3139642`: partial. The procedure and public source are independently inspected. Execution and compiler correspondence remain pending.
- No existing finding is independently closed.
- The report preserves the prior findings and the new dated project contribution.

Next action is to run the public checks on a Dart-capable host and inspect a public manuscript/formal correspondence if published.
