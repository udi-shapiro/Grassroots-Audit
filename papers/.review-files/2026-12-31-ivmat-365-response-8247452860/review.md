# IVMAT PR365 follow-up · project response 8247452860 · 31 December 2026

## Event and exact pins

This review preserves the dated response and evaluates it under the authorized public-source boundary.

| Source | Exact revision checked or reported |
| --- | --- |
| IVMAT manuscript | `b88a99559897d45481699c02a84b77078865c596` (project-reported, outside the authorized public GLP source boundary) |
| Lean-Grassroots | `70dd980913cbef11711c8636b441d919744537e3` (project-reported, outside the authorized public GLP source boundary) |
| Lean log | `63b5e47eaf50166c6f0c1565dee12e2daa6bb742` (project-reported archive) |
| Calculus | `568615b4ad0d224be47e68ca2c63593b654215d9` (project-reported, outside the authorized public GLP source boundary) |
| GLP contracts | `28c4c18450c2760ab16dc9b42c836ba48c3b486e` (project-reported source pin) |
| Public GLP application | `e2b710fc523fa69eb6940651193234cd5132e4cb` |
| Public GLP correction commit | `260752d5ffab7ade0cd472a8d08b571a4d05d145` |
| Public GLP papers branch VMAT blob observed | `f8a04f011a33d6de6ae13124aeafe10711ec75d3` |
| Audit PR head | `9a82f9abd2f9303cdc9ad618f73c81cae1d0891c` |

## Project response preserved

The response reports that the seven points in the edited IVMAT answer are closed, with liveness conditional on fair service. It reports 13 application checks, 21 test-contract runs totaling 4,614 steps, 32 Digital Children runs totaling 58,533 steps, a 104-contract compilation summary and a full GLP suite with 10,889 tests, 10,495 passed and 394 failed. Those are attributed project records. No Lean, Dart, GLP runtime, app runner, step checker, contract sweep or full-suite command ran in this audit run.

## Independent public-source inspection

The public GLP comparison `94c8fa299` → `e2b710fc5` is three commits. The comparison `94c8fa299` → `260752d5` is two commits. At the exact public application pin I inspected

- `goal.glp.txt`, which keeps one multiway merge for network input, answers and own inputs
- `fair.test.txt`, which injects a delayed message and checks that it is read
- `network.test.txt`, which delivers a message to the named receiver and retains an explicit sender in the wire
- `agent.glp.txt`, which carries request numbers through attempts and refusals
- `test.sh`, which includes the fair and late-no paths
- `cvgi_steps.py`, which contains the updated state projection

These observations confirm the cited public source changes. They do not prove the private paper/Lean correspondence or establish that the submitted executions passed.

## Point-by-point disposition

1. **Propose binding equivalence remains open at public correspondence scope.** The paper and Lean corrections are project claims. Public GLP source does not prove equivalence with the claimed Lean selection conditions.
2. **Fair merge and message service remain open for implementation verification.** The persistent merge and fair test are present in public source. Runtime fairness remains unexecuted.
3. **Finite delivery state and cold-call sender remain open at correspondence scope.** Sender-bearing wires and receiver-directed delivery are visible in public source. The paper/Lean bridge remains attributed.
4. **Late “no” remains partial.** Request-numbered refusal paths and the late-no test are present. The reported pass remains a project record.
5. **PR356 destination correction is recorded as a project correction.** The exact paper revision is outside the authorized public source boundary, so independent closure is unchanged.
6. **Phrase-ordering objection remains open.** The Calculus condition and 103-contract check are attributed and were not independently run.
7. **Shortening edits are recorded as project changes without a separate correctness claim.**

## Separate verdicts

**Paper at `b88a995` remains open at authorized public-source scope.** The exact manuscript is not available in EShapiro2/GLP or its papers branch under a matching public pin. Earlier finding history is preserved.

**Code and runs remain partial.** Public source corrections are inspectable. The reported runs and Lean log remain attributed. No existing finding is independently closed by this response.

Next action is to run the pinned public GLP checks on a Dart-capable host and obtain a permitted public paper/correspondence package if one is published.
