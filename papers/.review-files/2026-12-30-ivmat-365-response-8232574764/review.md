# IVMAT PR365 follow-up · project response 8232574764 · 30 December 2026

## Scope and pins

This review processes the new IVMAT response and keeps paper, formal, source and run evidence separate.

- IVMAT paper claim: `b88a99559897d45481699c02a84b77078865c596` on EShapiro2/IVMAT `revision`.
- Calculus claim: `568615b4ad0d224be47e68ca2c63593b654215d9`.
- GLP contracts: `28c4c18450c2760ab16dc9b42c836ba48c3b486e`.
- Lean claim: `70dd980913cbef11711c8636b441d919744537e3`, with output `63b5e47eaf50166c6f0c1565dee12e2daa6bb742`.
- Public GLP implementation: `e2b710fc523fa69eb6940651193234cd5132e4cb`.
- Archived audit outputs: `d930ad52c32bc2029ef3f67f354510632eb6c9da`, under `papers/.requests/2026-12-30-IVMAT-runs/at-e2b710fc5`.

The IVMAT, Calculus and Lean repositories are outside the authorized public GLP source boundary for this run. Their claimed paper and Lean results remain attributed.

## Independent public-source inspection

The public GLP comparison from `94c8fa299` to `e2b710fc5` is three commits. The new source includes the fair-merge test and multiway-merge agent goal, request-numbered late-no/late-yes cases, destination-aware network delivery, sender-bearing `hello` and `started` wires, and the updated CVGI step checker. The public source also contains the cited `friendship`, `fair`, `test_late_no` and related test paths. These are source-inspection results. No Dart, GLP, app, step, random, contract or Lean command ran in this audit run.

The audit archive is readable at the pinned commit. `app.txt` records 13 scene checks and the named waiting-step check. `test.txt` records the 13 application goals. `steps.txt` records zero faults for the eleven test-contract runs totaling 4,614 steps and the Digital Children script totaling 2,175 steps, together with planted-fault detections. These are project-produced records, not independent executions.

## Point-by-point disposition

1. **Propose binding equivalence: open.** The response attributes a corrected Lean `condInit` proof and a paper explanation. The public compiler source does not establish equivalence with Lean's stronger local-atom condition.
2. **Fair merge and message service: open.** The public agent goal and `fair.test.txt` now encode the reported scenario, but source inspection does not prove the global fair-service assumption or show an auditor run.
3. **Finite delivery state and cold-call sender: open at correspondence scope.** The public source carries sender-bearing wires and receiver-directed delivery. The finite-state and paper/Lean correspondence claims remain attributed.
4. **Late “no” retention: partial.** The public `test_late_no` case and request-numbered messages are present. The archived pass remains a project record.
5. **PR356 destination correction: source-level evidence present, independent closure unchanged.** The response names the corrected paper locations, but the paper revision is not readable under the authorized source boundary.
6. **Fewest-place phrase ordering: open.** The response attributes a Calculus condition and a 103-contract check. Neither the private Calculus revision nor that check was independently run here.
7. **Shortening edits: recorded as project changes.** No separate correctness claim is made.

### Separate verdicts

**Paper at `b88a995`: open at public-source audit scope.** The project attributes the revised definitions and corrections, but the exact IVMAT paper is not available in the authorized public GLP source boundary. Earlier verified paper findings remain in the report history.

**Code and runs: partial.** The public GLP source corrections and the submitted output headers are inspectable. The 13 application checks, 21 test-contract runs, 4,614 steps, Digital Children 2,175 steps and zero reported faults remain attributed project evidence. The full GLP suite, all digital-contract compilation, random runs and independent Lean build remain pending.

No existing finding is independently closed by this response. The next action is to obtain a permitted reproducible paper/Lean correspondence package and run the pinned public GLP checks on a Dart-capable host.
