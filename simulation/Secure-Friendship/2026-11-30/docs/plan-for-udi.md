# Plan: bringing the simulated SGSG into GLP (for Udi's approval)

**Status.** Nothing is committed. The simulation runs on a local worktree of GLP at 86307870 (PR 144 contract, PR 145 platform), with local changes. It has six scenarios and 38 unit tests. I ask your yes on each part before any PR.

## 1. The papers first

- Findings F1–F4 (`findings-for-audit.md`) go to Audit. The corrections to GSG and SPM are made before the code.
- SPM's Implementation Notes record each implementation decision below.

## 2. The contract: SGSG (owner SPM), through the Calculus

**The box.** Adopt SPM Appendix A's text (F4).

**The Logic pragmas, as simulated:**

- notes kept by the opener of an update: "x has notified z of y", "x has sent y the identity custodian z", "x has sent y the threshold n";
- Tell requires the note absent; Tell end requires it and erases it;
- Send record and Send threshold removed: the identity record goes in the befriending;
- Restore friend and Restore replaced friend removed: GSG heals only through checkpoints;
- Restore requires a state loss of the recipient;
- Checkpoint requires only that the sender counts the recipient a friend, and can be sent again and again;
- Accept also requires that Alicia has a fixed identity record (SPM SGSG:6).

**Questions.**

1. Where SPM's box makes Replace an act of Alicia, should Accept stay Bob's act? It is now an unwilled act opened by Bob.
2. Befriend only once both have sealed (SPM SGSG:1) is a condition on GSG's Befriend. Is it written in SGSG as an amendment of Befriend?

## 3. The platform: proposals to the vGLP compiler (owner vGLP paper)

What the simulation added by rewriting the printed platform, which must instead come from the compiler:

1. **Lists in an act.** The Calculus has no list place and no "for each" effect, so the simulation carries each list in the platform:
   - the opener's list in the commit binding;
   - the other party's list in its vote yes;
   - used for the checkpoint, the befriending (both identity records), the vouch (Alice's friends), and the rebind on Accept (Bob's list).
   
   The choice is between a language extension (a list place, or an effect quantified over the taker's states) and the platform carrying lists as it does now. **Question 3: which?**
2. **Epochs** per friendship and per friend-of-friend:
   - befriend raises the epoch to the next odd number above both sides', unfriend to the next even;
   - lists and updates carry epochs, and a receiver adopts only a newer one;
   - an accepted new identity keeps the epoch through the rename.
3. **The rename** at Accept: every record of Alice becomes Alice′, the epoch kept, the old identity record dropped. Observers rename on Tell change.
4. **Re-meeting after a restart.** A peer that meets again is answered. A lock held for an attempt of a restarted peer is released, since otherwise its voter waits forever.
5. **Ten optimizations** that keep every decision but stop recomputation, for runs 3–10 times faster.

**Known limit (question 4).** A joint act needs every party's vote. An act toward a lost identity therefore holds its opener until the platform gives up. In GSG the message is simply lost. Skipping such acts outright made the platform reopen them at once, a loop in which no time passes.

## 4. Process, once approved

- Contract artefacts printed by `calculus/tools` with a fresh verdict. The cascade is run with its plays; locally they were skipped, and the verdict stamp set aside.
- The commit gate: the green count, with the known red set unchanged.
- The six scenarios recorded under `simulation/Secure-Friendship/<date>/`.
- Pull requests to GLP:
  - (a) the contract, from SPM;
  - (b) the compiler changes, through the vGLP paper's owner.
