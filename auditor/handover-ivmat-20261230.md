# IVMAT handover · 30 December 2026

Stage 284 processed PR365 comment 8230155689 at head `9a82f9abd2f9303cdc9ad618f73c81cae1d0891c`.

The response supersedes earlier IVMAT pins. The paper pin `96d8479`, Calculus `568615b4`, Lean `a148faa`, contracts `380b931c` and public GLP code `7e3139642` are recorded. The public GLP step, platform, scene and pragma scripts were inspected at their exact blob SHAs. No Dart, GLP, step checker, full-suite, contract-sweep or Lean command ran because the required execution environment was unavailable.

Paper disposition remains open because the exact IVMAT manuscript and formal correspondence are outside the public GLP papers branch used for this audit. Code and runs remain partial. No finding was independently closed. Audit PR387 publishes the report update and is open pending review.

Next action is to run the public checks on a Dart-capable host and inspect a public manuscript/formal correspondence if published.


## Stage 286 · 30 December 2026

PR365 comment 8231302340 replaces the earlier IVMAT response. The paper remains open at public-source audit scope because the exact IVMAT manuscript and formal correspondence are outside the public GLP papers branch. Public GLP source at `94c8fa299` was inspected, including the step checker, platform tests and pragma test. The compare from `7e3139642` changes only Auction, Stays and Websites terms. Archived contract output at audit commit `5f97dcd1` has 104 rows, with 94 prefix-0 rows and 10 unavailable/non-compiling classifications. No command ran in this audit run. Code and runs remain partial, with project-reported Lean and test totals retained as attributed evidence. No finding was independently closed.

Publication branch audit/ivmat-365-followup-8231302340-20261230 carries the report and evidence for PR390. [Evidence](evidence/286-ivmat-365-followup-20261230.json) · [Review](../papers/.review-files/2026-12-30-ivmat-365-followup-8231302340/review.md)

Next action is execution on a Dart-capable host and review of public manuscript/formal correspondence and compiler correspondence.
