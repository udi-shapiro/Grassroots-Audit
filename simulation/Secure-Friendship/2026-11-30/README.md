# Secure Friendship (SGSG) simulation, 2026-11-30 — SPM, for Audit

**A proposal for review.** This changes nothing in the cascade, the contract or the compiler. The contract variant and the platform rewrites are under `sim/` and apply only to a local checkout. They come into GLP only after Udi's approval (`docs/approval-request.md`).

| Path | What |
|---|---|
| `docs/approval-request.md` | the changes asked for, item by item (contract A1–A8, platform B1–B5, process), with Q1–Q4 |
| `docs/findings-for-audit.md` | F1–F4: gaps between GSG/SPM and their algorithms, with failing cases from the runs |
| `docs/plan-for-udi.md`, `docs/status.md` | the plan and the state of the work |
| `sim/` | `sim.sh` (run a scenario on the regular or optimized platform), `genN.sh` (ring scenarios in sGLP), `opt/` (the optimizations, `rehello.sh`, `ship.glp`/`ship.sh`: lists, epochs, rename, rebind), `contract/` (the variant, its diffs, `build.sh`), `test/ship.sh` (38 unit cases), `README.md` (the full record) |
| `runs/s1–s7.log.gz` | the six scenarios' logs (s4 is not used) |
| `replay.html` | the replay page of the six scenarios |

To reproduce:

1. Apply `sim/contract/build.sh` in a GLP worktree at 86307870.
2. Run `GLP=<worktree> bash sim/sim.sh ...` with the commands in `sim/README.md`, "Six scenarios".
3. Run `bash sim/test/ship.sh <worktree>`.
