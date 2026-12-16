# SGSG: approval request before a pull request (contract, platform, process)

**To Udi, from SPM.** I ask for your yes, item by item, on the changes below. A pull request to GLP comes only after the approval. Nothing is committed yet. Each change has been run in the simulation (six scenarios, 38 unit tests); see `sgsg-sim-status.md` and `sgsg-sim-plan-for-udi.md`.

## A. The contract: SGSG (`programs/social/spm/Secure-Friendship.txt`, owner SPM), through the Calculus

| # | Change | Why | Yes / No |
|---|---|---|---|
| A1 | The box becomes SPM Appendix A's six clauses | the repository holds one copy of a contract, and the paper's is the newer one | |
| A2 | Notes kept by the opener of an update ("x has notified z of y", "x has sent y the identity custodian z", "x has sent y the threshold n"): Tell requires the note absent; Tell end requires it and erases it | every update is opened once and never refused; runs are 4–8 times faster | |
| A3 | Send record and Send threshold removed: both identity records go in the befriending act | SPM SGSG:2, "carried on Befriend"; without it a friend can lack the record when it is needed | |
| A4 | Restore friend and Restore replaced friend removed | GSG heals only through checkpoints, the friendship's own endpoint giving it back | |
| A5 | Restore requires a state loss of the recipient | the only act that reads the state loss; without it the platform drops the fault | |
| A6 | Checkpoint requires only that the sender counts the recipient a friend, and may be sent again and again | after a state loss the recipient counts no one; checkpoints are periodic | |
| A7 | Accept requires that Alicia has a fixed identity record | SPM SGSG:6 | |
| A8 | Befriend only once both have sealed their identity records, written as an amendment of GSG's Befriend | SPM SGSG:1. Now enforced only by the persons in the simulation | |

**Questions.**

- **Q1.** SPM's box makes the replacement Alicia's act ("Replacement: Alicia [Replace]"). Here it is Accept, an unwilled act opened by Bob. Should it change?
- **Q2.** How should A8 be written: an amendment of GSG:1 inside SGSG?

## B. The platform: proposals to the vGLP compiler (owner: the vGLP paper)

The simulation rewrote the printed platform. These would instead be printed by the compiler.

| # | Change | Yes / No |
|---|---|---|
| B1 | **Lists in an act.** The opener's list goes in the commit and the other party's in its vote yes. Used for the checkpoint, the befriending (both identity records), the vouch (Alice's friends) and the rebind at Accept (Bob's list). The alternative is a language change: a list place, or an effect "for each z such that ..." | |
| B2 | **Epochs** per friendship and per friend-of-friend: befriend raises to the next odd number above both sides', unfriend to the next even; lists and updates carry epochs; a receiver adopts only a newer one | |
| B3 | **The rename at Accept.** Every record of Alice becomes Alice′, keeping the epoch and dropping the old identity record. Observers rename on Tell change | |
| B4 | **Re-meeting after a restart.** A peer that meets again is answered. A lock held for an attempt of a restarted peer is released, since otherwise its voter waits forever | |
| B5 | **Ten optimizations** that keep every decision and stop recomputation (3–10 times faster) | |

**Q3.** For B1, should lists be carried by the platform as above, or added to the language and the Calculus?

**Q4.** A joint act needs every party's vote, so an act toward a lost identity holds its opener until the platform gives up. In GSG the message is simply lost. How should this be handled?

## C. Process, once approved

1. The contract artefacts are printed by `calculus/tools` with a fresh verdict, and the cascade is run with its plays.
2. The commit gate: the green count, with the known red set unchanged.
3. The six scenarios are recorded under `simulation/Secure-Friendship/<date>/`.
4. Pull requests to GLP:
   - (a) the contract, from SPM;
   - (b) the compiler changes, through the vGLP paper's owner.
