# Findings from the Secure Friendship simulation (for Audit)

**From:** the SPM project, from the simulation of SGSG on PR 144 (contract) and PR 145 (platform).

Each finding has the paper's words, the gap, the smallest failing case, and a proposed correction. The papers are GSG (Section 3, Algorithms 1–8) and SPM (Section 6, Appendix A).

## F1. A friend's identity record is never written for an ordinary friend (GSG, Algorithm 4, lines 9–10)

**Paper.** GSG 3.3: "A friend records them [ICList, σ] when the friendship is first established."

**Gap.**

- `upon accept` and `upon user_accepts` set `FMap[from] ← {from, epoch}`, with no identity record.
- `upon checkpoint` writes `IR.ICList`, `IR.σ` only when `FMap[from]` does not exist (the skeleton install).
- So for a friend made by offer and accept, `FMap[from].ICList` stays unset. `valid()` then has no custodian list to check a replacement against.

**Smallest case.** Alice and Bob befriend. Alice loses her key. Alice′ sends `new_identity` to Bob. Bob's `valid(Alice, Alice′, V)` reads an empty `FMap[Alice].ICList`.

**Correction.** Store the identity record from every checkpoint, or at least whenever it is missing. F2 also closes the gap at the source.

## F2. Befriend carries no identity record (GSG, Algorithm 2)

**Paper.**

- GSG 3.3: "every friendship, including the first, is established with knowledge of these values".
- SPM Section 6: the identity record "is carried on Befriend and stored by each friend alongside the friendship".
- SPM SGSG:2: "Bob, a friend of Alice, records the identity record of Alice".

**Gap.** `friend_request(from, epoch)` and `accept(from, epoch)` carry no identity record. A friend can learn it only from a later checkpoint, and F1 says even that is not written.

**Smallest case (seen in a run).** Frank befriends Grace at hour 2.1, and Grace loses her key at 2.4, before her first checkpoint reaches Frank. Frank holds no record of Grace's custodians and cannot verify Grace′.

**Correction.** Add `my_IR` to `friend_request` and to `accept`, and have their handlers store it in `FMap[from]`. In the simulation, both identity records now go in the befriending act. Since then no friend has lacked one.

## F3. A stranded friendship: Section 3.4 claims more than the algorithms do (GSG 3.4 vs Algorithms 4, 7)

**Paper.** GSG 3.4: "a friendship is recoverable exactly as long as some surviving agent still records it". Case 1: unrecoverable when "no uncrashed third agent records the edge".

**Gap.** In Algorithm 4 a friendship comes back only by the direct heal, that is, from the other endpoint's own checkpoint. A third party's FoFMap entry serves only the observer heal. So when both endpoints lose it, it is lost even though third parties record it.

**Smallest case (seen in a run, 6 persons).**

- Bob loses his state at hour 4.1, and Alice loses hers at 4.45, before either had the other's checkpoint.
- Each recovers every other friendship.
- Alice–Bob is never recovered, though Carol and Frank both record it, at epoch 3.

**Correction (for the authors to choose):**

- (a) restrict 3.4's statement to the endpoints; or
- (b) add a third-party heal. For example, a checkpoint also carries the sender's FoFMap entries naming the recipient, and the recipient installs a skeleton for the other endpoint from them. That would need the paper's consent rule: a checkpoint never establishes a friendship the recipient did not will.

## F4. Two texts of SGSG

**Gap.** GLP's `programs/social/spm/Secure-Friendship.txt` (the box) is PR 144's text. SPM's Appendix A prints a newer SGSG with six clauses. The two differ:

- befriend only once each has sealed an identity record;
- the vouch carries Alice's friends;
- the replacement requires Alicia to have sealed her own identity record;
- Replace is Alicia's act.

The repository holds a contract "in one copy", so the two must be made one.

**Correction.** Adopt SPM's Appendix A text through the Calculus, with Udi's approval (see the plan).
