# SGSG simulation: status (end of November 2026)

**Where.** The outputs folder `SF-recovery-sim/`:

- `sim/`: `sim.sh`, `genN.sh`, `opt/` with `ship.glp` (lists, epochs, rename, rebind), `rehello.sh` and the optimizations, `contract/` (the variant and its diffs), `test/ship.sh` (38 cases, all pass), and `README.md` (full record);
- `runs/`: the six logs;
- `sf-recovery.html`: the replay page, published as an artifact;
- `docs/`: these notes.

None of it is committed to GLP.

**Done.**

- notes contract;
- optimized platform;
- stage A (state recovery by checkpoints);
- lists for the checkpoint, the befriending, the vouch and the rebind;
- epochs, with friendships ending and beginning again;
- the rename to Alice′, at friends and observers;
- the lock released when a restarted peer re-meets;
- SPM SGSG:6 (Alicia sealed), in Accept;
- SGSG:1 (befriend once sealed), enforced by the persons.

**Scenarios, all as expected:**

1. state loss with epochs;
2. two state losses, a stranded friendship;
3. identity loss with everyone moving to Alice′;
4. a custodian losing her key;
5. identity loss plus a custodian's state loss;
6. twelve persons with all faults.

**Open.**

- Findings F1–F4 to Audit.
- The plan awaiting Udi's approval.
- new_identity as one message with all vouches (accepted as it is for now).
- Acts toward a lost identity still wait until the platform gives up.
