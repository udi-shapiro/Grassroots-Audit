# GLP PR368 follow-up · project response 8247493202 · 31 December 2026

## Event and exact pins

This dated response claims that the GLP paper's Finding 1 is closed at the revised-paper scope. It leaves the separate TGLP and implementation papers unverified, identifies a positive fractional-delay defect in `wait`, gives a partial Lean assessment, and reports a successful GitHub Lean run. It also reports a 73-signature comparison and states that Dart, Flutter, Lean and Lake were unavailable locally.

| Source | Exact revision checked or reported |
| --- | --- |
| Audit PR368 | `a5a4757feb2e1870caf1b394fa4d447e7a711efe` |
| Public GLP code | `2d77fdc36ebc67e7c3fe04edba758d4c9a9a23fa` |
| Public runner blob | `3c7ce7e77517261cab11affb96bf66993b08fa8e` |
| Public body-kernel blob | `37dd0e60a30f187b3098a9c50e144535bc16374` |
| Public GLP papers branch | `05ee948922907de456ac7c4114ebfc4967a97f16` |
| Response | [issue comment 8247493202](https://github.com/udi-shapiro/Grassroots-Audit/pull/368#issuecomment-8247493202) |

The cited GLP-ICLP and Lean repositories are outside the authorized public EShapiro2/GLP source boundary. Their claims remain attributed project evidence.

## Independent public-source inspection

At the exact public runner blob, `wait` evaluates a numeric duration and calls `_waitOnTimer` with `machineNow + duration.toInt()`. The same file uses `timestamp.ceil()` for `wait_until`. Positive fractional relative waits therefore truncate toward the current integer clock, while absolute waits round upward. The exact `glp_runtime/test/engine/time_guards_test.dart` path was not present at this public commit, and no controlled-clock test ran in this audit.

The prior Stage294 inspection of `termOfText` remains in force. It found the wrapper-based text-reader issue at this same public code pin.

## Separate verdicts

- **Finding 1 / issue #31.** The response preserves an attributed closure for the GLP paper only. TGLP and implementation-paper verification remain open, and the paper-level claim was not independently rebuilt here.
- **New time-guard source finding.** Positive fractional `wait` durations are truncated by `toInt()`, while `wait_until` uses `ceil()`. Add a controlled-clock test for `wait(0.5)` and other positive fractional delays, correct the rounding, and rerun the guard/runtime suite.
- **Guard and runtime review.** Remains open. The reported repeated-reader failures and missing `request_cands/6` groundness guard were not rerun by this audit.
- **Code and runs.** Partial. Reported Dart, Lean and signature checks remain attributed.

No existing finding is independently closed by this response.

[Review](.review-files/2026-12-31-glp-368-response-8247493202/review.md) · [response 8247493202](https://github.com/udi-shapiro/Grassroots-Audit/pull/368#issuecomment-8247493202)
