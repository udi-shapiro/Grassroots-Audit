# Simulating Secure Friendship, on either platform

This is a new directory, apart from the GLP repository, for running simulations of Secure Friendship. The contract is GLP PR 144's and the platform PR 145's. You choose the platform for each run:

- **regular** is the platform GLP prints, `cascade/Secure-Friendship/platform.glp`.
- **optimized** is the same platform with the rewrites of `opt/` applied.

The two decide every act the same; the optimized one only stops recomputing what has not changed. Nothing in the GLP checkout is changed. Everything the scripts make goes into `build/` here: the optimized platform and the printed scenarios.

## Running

    GLP=<your GLP checkout> bash sim.sh --platform optimized \
        --faults "p01:state:18000" --ring 6 '1' '' 4 2 run.log

    GLP=<your GLP checkout> bash sim.sh --platform regular \
        --printed <dir printed by transform.sh> census "2 hour" 1 run.log

- `--ring N '<state losses>' '<identity losses>' <hours> <seed> <log>` prints a ring scenario with `genN.sh` (persons p01 to pN, each befriending its neighbours, three custodians, threshold 2) and runs it.
- `--printed <dir> <agents|census> "<count> <unit>" <seed> <log>` runs a scenario already printed by `programs/sglp/transform.sh`.
- `--faults` takes the faults `tap.sh` injects, separated by spaces: `key:state:mean` for a state loss, `key:identity:mean[:newkey]` for an identity loss, the mean in seconds. The default is none.
- `--platform` takes `regular`, the default, or `optimized`. The optimized platform is made the first time it is asked for, and made again whenever the GLP platform or a script in `opt/` is newer.
- `SF_UNFRIEND=0` in the environment: the persons never end a friendship (by default one step in forty does).

The checkout needs `glp_runtime/bin/glpc` built and `cascade/Secure-Friendship/` printed (`bash cascade.sh secure_friendship`).

## Files

| File | What it does |
|---|---|
| `sim.sh` | runs one simulation on the platform chosen |
| `genN.sh` | prints a ring scenario's sGLP source; persons act on what their own view shows |
| `tap.sh`, `fault2.glp.in` | log every message delivered and inject the faults, through `run.sh`'s `NET_TAP` hook |
| `opt/optimize.sh` and the ten scripts beside it | make the optimized platform from the regular one |
| `contract/` | the contract variant: whoever starts an update notes it (`notes.diff`), and stage A (`stageA.diff`); `build.sh` prints its platform in a GLP checkout |

## What the optimized platform changes

Ten rewrites, applied in order by `opt/optimize.sh`. Each keeps what an agent decides and stops it recomputing what it already knows:

| Script | Change |
|---|---|
| `memo.sh` | a class's info is looked up by the class itself before the linear cache search |
| `memo2.sh` | the list of openable acts is kept while the agent's atoms are unchanged |
| `unready.sh` | the classes the records keep unready are listed once per step, not once per part; `may_propose` once per act |
| `lazy.sh` | a part's domain is tested only where the act may be proposed, its readiness only where the domain holds; the atoms' hat is made once |
| `ready.sh` | the same for `ready_cands`: one hat, the class looked up only where the domain holds |
| `pdom.sh` | each part's domain is kept with the act list, for the atoms it was tested over |
| `fast.sh` | unready classes kept with their names; `ready_cands`' domains kept per atoms |
| `gate.sh` | "unlocked" and "no prior start" tested once per step; when either fails no act is examined |
| `spart.sh` | `same_part`'s binding, marked people and spec made once per class and once per part |
| `rix.sh` | `ready_cands` reads answered, readied and commit counts from lists made once; duplicates dropped as found |

**How sameness was checked.** On the same scenario and seed, the two platforms give the same log line for line in runs up to 1.5 hours, faults included. In longer runs, messages sent at one instant can arrive in a different order. That is because how fast an agent computes decides which message the network merges first. The end state of every agent is still identical.

| Run | Regular | Optimized |
|---|---|---|
| 4 persons, 1 hour | 31 s | 12 s |
| 4 persons, 2 hours | did not finish in 10 min | 59 s |
| 6 persons, 2 hours | 60 s | 18 s |
| 6 persons, 3 hours | stalled at hour 2.7 | 86 s |
| 8 persons, 2 hours | 1834 s | 192 s |
| 10 persons, 2 hours | not run | 251 s |

The lasting place for these rewrites is the compiler's text, `programs/vglp/cva/compiler/text.glp`, which prints the platform. That is Udi's code, so they are proposed to him, not made.

## The contract variant: whoever starts an update notes it

`contract/` holds a variant of PR 144's contract, `contract/notes.diff` shows its changes, and `contract/build.sh <GLP checkout>` prints its platform there. Use a worktree of its own, since none of it is to be committed; then run `GLP=<that worktree> bash sim.sh ...` as usual. The contract's text, the box, is unchanged; only its Logic pragmas change: the vocabulary, clause 2's sentence and the definitions of six acts.

**The problem it fixes.** Each friendship update is an act nobody decides, and the platform has one role open it whenever that role's own conditions hold. The condition "has this already been done" lived at the receiver: "Carol does not record the friendship of Alice and Bob", "Bob does not record Carol as an identity custodian of Alice". The opener cannot see it, so:

- after every committed Tell, Send record and Send threshold, the opener tried the same act again, and the receiver refused it;
- each refusal left a record ("unable, wait for ready") that every later step of the agent rescans;
- Tell end was opened by Carol right after every Tell, and refused, because only Alice knows whether the friendship ended.

In an 8-person run, every one of the 181 committed updates had a refused twin.

**The change.** The opener keeps a note of what it has done, in its own state:

- Tell and Checkpoint tell leave "Alice has notified Carol of Bob" (`told`). Tell requires that it is not there, and Tell end requires it and erases it.
- Send record and Checkpoint record leave "Alice has sent Bob the identity custodian Carol" (`sent_custodian`). Send record requires that it is not there.
- Send threshold and Checkpoint threshold leave "Alice has sent Bob the threshold Share" (`sent_threshold`). Send threshold requires that it is not there.

Every condition the opener needs is then in its own state. An update is opened once and commits, and Tell end is opened by Alice, only when the friendship has ended. The epoch, which is implementation outside the contract, keeps the notes right across a friendship that ends and begins again: a note belongs to the epoch of the friendship of Alice and Carol, so after a new beginning every older note is stale and Alice tells Carol everything again. The platform printed from PR 144 has no epochs, so the simulation does not show this; its runs never befriend again after an end.

**Checked.**

- With an unfriend scripted (3 persons, 8 hours), Alice and Bob each tell Carol of the end, each Tell end commits, and Carol's record is right at the end.
- On the same scenarios as PR 144, the variant makes the same friendships, Tells, records and thresholds, with no update refused:

| 8 persons, 3 hours | PR 144 | Variant |
|---|---|---|
| Tell, Send record, Send threshold committed | 84, 67, 30 | 84, 67, 30 |
| the same refused after committing | 84, 67, 30 | 0, 0, 0 |
| Tell end refused | 84 | 0 |
| attempts in all | 922 | 415 |
| messages delivered | 3840 | 1645 |

**Times**, all on the optimized platform:

| Run | PR 144 | Variant | Faster |
|---|---|---|---|
| 6 persons, 4 hours | 910 s | 110 s | 8x |
| 8 persons, 3 hours | 872 s | 115 s | 7.6x |
| 10 persons, 4 hours | not run | 172 s | |
| 16 persons, 3 hours | not run | 258 s | |

With the regular platform and PR 144, 6 persons stalled at hour 2.7 and 8 persons took 1834 s for 2 hours.

## Two behaviour fixes, on both platforms

These change what agents do, unlike the ten rewrites above, so `sim.sh` applies them to the regular platform as well (`build/platform-regular.glp` is the GLP platform plus these).

- **`opt/rehello.sh`, re-meeting after a state loss.** Alice restarts empty and says hello to Bob again. Bob already knows her, so he ignored it, and Alice never got "knows Bob" back. Every offer to or from her was then refused for want of it: Erin offered Alice 15 times in one run. Now Bob answers a hello from someone he knows with a hello of his own. Alice re-meets her contacts in minutes and Erin's offer is accepted once.
- **`genN.sh`, the persons' choices.** Alice′ presents her vouches only once she holds two (the threshold), not after the first. A person does not offer to or present to a friend whose identity is lost. Steady state is split 6 : 8 : 6 among checkpoint, restore and befriend, so restores happen more often.

## Stage A: state recovery as GSG's pseudocode has it

The first step towards the paper's pseudocode (Algorithm 4), on the PR 144 base. `contract/stageA.diff` shows the change to the notes variant; `contract/build.sh` prints it.

- **Restore friend and Restore replaced friend are gone.** A third person no longer gives Alice back her friendship with Frank. In the pseudocode only Frank's own checkpoint heals that friendship (direct heal); Carol's checkpoint only fills Alice's records of Carol's friends (observer heal).
- **Restore is the direct heal.** It now also requires that Alice has suffered a state loss. Without that condition no clause read the state loss, the compiler dropped it from the platform, and the fault could not be injected.
- **The checkpoint covers the whole list.** The language has no lists, so a checkpoint is one act per item: Restore (the entry for the receiver itself), a Checkpoint tell per friend, a Checkpoint record per custodian, and Checkpoint threshold. The app (`genN.sh`) sends these at random times, as the Implementation pragma says. Seven in ten of a person's steps (six an hour on average) send a checkpoint item to a random friend, and half of those items are Restore, since every checkpoint in the pseudocode carries it. When there is no one left to befriend, the befriending steps send checkpoint items too.
- **A bug in `genN.sh` is fixed.** The friend and the item were drawn from one seed, so the friend decided the item. For example, Frank sent Alice everything but Restore, which is why he never restored her. They now come from separate seeds.

Items the receiver already holds are refused; that is the pseudocode's "adopt what is newer or missing". It costs time: the state-loss run takes 7 minutes instead of 3.

## Lists: a checkpoint that carries the whole list

**Where a list is needed.** The pseudocode passes six lists: the checkpoint (identity record and friends with epochs), the record sent on a new friendship, the vouch (the custodian's view of Alice's friends), new_identity (all vouches and Alice′'s new identity record), the rebind (Bob's friends and his view of Alice's friends), and the rename (every record of Alice). The checkpoint goes first. It is sent all the time, it was the source of almost every refusal in stage A, and it is what state recovery needs.

**Where the code goes.** The Calculus cannot say "for each friend z, Bob records z", so nothing in the contract can carry a list. The platform, though, interprets the schemas, and an act's commit already travels from the opener to every party as a binding. `opt/ship.sh` and `opt/ship.glp` add the list there (applied to both platforms, after `rehello.sh`):

- **The opener ships her list (`ship_out`).** When Alice commits `checkpoint(Bob, Alice)`, she adds her friends, custodians and threshold to the commit binding as `b(val(ship_friend), p(X))`, `b(val(ship_custodian), p(C))` and `b(val(ship_threshold), n(N))`. These are kinds of value the binding already has, so no platform type changes. (Adding a new kind broke the platform's coverage checks.)
- **The receiver adopts what is missing (`ship_split`, `ship_in`).** Bob takes those entries out before the act's own effect is applied. He then adds `records_friend(Alice, X)` for each friend X (the observer heal), and `records_custodian(Alice, C)` and `records_threshold(Alice, N)` (her identity record), each only if missing.
- **Direct heal.** Where X is Bob himself and Bob has suffered a state loss, Bob adds `friend(Alice)`, plus `recovered(Alice)` if the friendship was missing.
- **The marker.** The `checkpoint(Alice)` marker is kept once.

**The contract change** (`contract/lists.diff`, against stage A): Checkpoint requires only that Alice counts Bob as a friend, because after his state loss Bob counts no one. It no longer requires that Bob keeps no checkpoint of Alice, so it can be sent again and again. The app sends the whole checkpoint, one act, to a random friend. Checkpoint tell, record and threshold and Restore stay in the contract but are not used. Restore must stay: it is the only act that reads the state loss, and without it the compiler drops the state loss and the fault cannot be injected.

**Unit test.** `test/ship.sh <GLP checkout>` loads `ship.glp` with the types and helpers the platform gives it (`test/ship_types.glp`) into the GLP REPL and checks nine cases:

- only the sender ships, and only its friends, custodians and threshold;
- another act ships nothing;
- the receiver splits the list from the binding;
- without a state loss: records and identity record adopted, no heal, the marker kept once;
- after a state loss: the direct heal;
- what is held already is not added again, and there is no `recovered` where the friendship was held;
- only the receiver adopts;
- a round trip.

All nine pass.

**Simulation, against stage A** (same scenarios and seeds, optimized platform):

| Run | Refusals | Time |
|---|---|---|
| State loss, 6 persons, 12 h | 430 → 66 | 459 → 306 s |
| Identity loss, 6 persons, 14 h | 290 → 92 | 410 → 365 s |
| Both, 10 persons, 12 h | 481 → 136 | 684 → 431 s |

No checkpoint is refused any more. The refusals left are setup and identity acts.

In the state-loss run, Alice's four friends gave her back their friendships by checkpoint. She also got back her records of each friend's friends and identity record, which in stage A arrived item by item. Message counts are about the same: a checkpoint is now one act, but it always commits, and it is sent as often as the items were.

### The second list: the record a new friend gets

PR 144 sent a new friend the identity record as one Send record per custodian plus a Send threshold, all at the moment of befriending. That was the burst that limited run size. Now the record is a list:

- **In the befriending itself.** When `befriend(A, B)` commits, its opener ships her friends, custodians and threshold to the other party (`ship_to`, `ship_pair`), and the other adopts them as from a checkpoint. A new friend has the record in the same act that makes the friendship.
- **The other direction.** Only the opener sends the commit, so the other party's list cannot go back in it. It goes in the first checkpoint that party's app sends: `genN.sh` sends a checkpoint first to any friend it has not sent one to yet (no `sent_threshold` note for that friend).
- **Notes at the sender (`ship_notes`).** The sender of a list notes what it gave, as Tell, Send record and Send threshold would have: `told(Bob, X)` for each friend X but Bob, `sent_custodian(Bob, C)` and `sent_threshold(Bob, N)`. Tells to Bob of friends already in the list then never open, since Tell requires the note absent.
- **Contract (`contract/lists2.diff`):** Send record and Send threshold are removed.

**Unit test:** 17 cases now; the new ones cover the notes and the befriending (either party opening). All 17 pass.

**Simulation** (same scenarios and seeds, optimized platform):

| Run | Stage A | Checkpoint list | + befriending list |
|---|---|---|---|
| State loss, 6 persons | 459 s | 306 s | 198 s |
| Identity loss, 6 persons | 410 s | 365 s | 182 s |
| Both, 10 persons | 684 s | 431 s | 242 s |
| Messages, 10 persons | 4525 | 4091 | 2918 |

**The gap, and its fix: both lists at once.** At first only the opener's list went in the befriending, and the other party's waited for its app's first checkpoint. In one 10-person run Grace lost her key 20 minutes after Frank befriended her, before her checkpoint went. Frank then held no record of her custodians and refused Grace′'s vouches.

The paper's pseudocode has the same gap on both sides: `friend_request` and `accept` carry no identity record, and a friend's custodian list arrives only with a periodic checkpoint. Algorithm 4 also writes the identity record only on a skeleton install, so for a normal friend it is never written.

The fix sends both lists in the act:

- **The other party's list goes in its vote yes (`ship_vote`).** It is added as atoms `ship_friend(X)`, `ship_custodian(C)` and `ship_threshold(N)` to the atoms a vote yes already carries (`yes(Bindings, GAtoms)`). No condition names those predicates, so the vote decides nothing differently.
- **The opener adopts it at the commit (`ship_back`, reading the vote from its records).**
- **The other party notes what its vote gave (`ship_notes` at the outcome).** Neither side then sends Tells about friends already in the lists.

For the paper, the counterpart is `my_IR` in `friend_request` and `accept`, plus storing the identity record on every checkpoint.

**Unit test:** 22 cases; the new ones cover the vote, the commit, a vote with no list, and a round trip both ways. All 22 pass.

**Simulation** (same scenarios and seeds): every new friend now holds the other's identity record from the moment of befriending.

- **10 persons:** Frank opened the befriending with Grace at 2.1 and held her record at once. After her key loss at 3.3, Heidi accepted Grace′ at 9.5.
- **6-person identity run:** Bob, Carol and Dave all accepted Alice′.
- **Present refusals:** none for a missing custodian record among Grace's friends. The refusals left are duplicate statements, and presents to non-friends.

Times are 178 s, 268 s and 354 s. The identity runs take longer than the run before because more happens in them (vouches, accepts and their updates); the state-loss run is faster.

**Not done yet:** the other lists (vouch, new_identity, rebind). Epochs and the rename are in the next section.

## Epochs, and the rename Alice → Alice′

Both are implementation in the platform (`opt/ship.glp`), outside the contract, which has neither.

**Epochs (GSG, Algorithms 1–4).**

- **The atoms.** `epoch(X, E)` is an agent's epoch with X (FMap[X].epoch), odd while the friendship is active and kept after it ends. `rec_epoch(Y, X, E)` is the epoch of Y's friendship with X that it records (FoFMap[Y][X]). Both are atoms of the views, so the replay page shows them.
- **Befriending** raises the epoch to the next odd number above both sides'. The other side's epoch comes in its vote. **An end of friendship** raises it to the next even number. The opener ships the new epoch in the commit and both sides set it.
- **A list carries every epoch the sender has**, ended friendships included, as pairs. The receiver adopts a pair only where it is newer (`should_update`):
  - about the receiver itself (the direct heal): odd makes them friends again, even ends the friendship;
  - about another person (the observer heal): odd adds the record of the friendship, even drops it.
- **The direct heal now goes by epoch**, not by the state loss.
- **The simulation ends friendships.** `genN.sh`: one step in forty ends a friendship with a random friend. The person befriends again later, as planned, so epochs climb. In the state-loss run, Bob and Frank went through epochs 1, 2, 3, 4 and 5, and Alice and Carol reached 3. After her state loss Alice took back epoch 3 with Carol from Carol's checkpoint.

**The rename (GSG Algorithm 7).**

- **When Bob accepts Alice′ in Alice's place,** he renames Alice to Alice′ in all his records, keeping the epoch:
  - his own friendship (`epoch`);
  - the records of Alice's friends (`records_friend(Alice, X)` and `rec_epoch`);
  - Alice as someone else's friend or custodian;
  - his notes.
- **Alice′ takes Bob's epoch** for her friendship with him.
- **When Bob tells a friend of his, Carol, of the change (Tell change),** Carol renames Alice to Alice′ only where Alice appears as someone else's friend or custodian. Where Carol herself is Alice's friend, her own friendship waits for her own acceptance.

**Unit test:** 30 cases at this step (38 now, see the next section). The new ones cover:

- the befriending and end-of-friendship epochs;
- the direct and the observer heal by epoch (newer odd, newer even, older);
- the full and the observed rename;
- Alice′ taking the epoch;
- the order at the receiver: the epoch first, so a stale pair about itself is ignored.

## Checked against the paper (GSG, Section 3 and Algorithms 1–8)

How each statement of the paper is carried out here (the PR 144 contract with the changes above, the platform with `opt/ship.glp`, the persons of `genN.sh`). "As stated" means the run does what the paper says.

| Paper | Here | |
|---|---|---|
| Friend records hold name, epoch, identity record; odd epoch = active (3.1) | `epoch(X, E)`; `records_custodian`, `records_threshold` | as stated |
| Each volitional act advances the pair to the next epoch (3.1) | befriend: next odd above both sides'; unfriend: next even | as stated |
| Endpoints report changes to their other friends; recipients keep the highest epoch (3.1) | Tell and Tell end carry the epoch; `rec_epoch` kept where newer, mirrored for one's own friends (`update_fofmap`) | as stated |
| ICList and σ fixed before any friendship (3.3) | persons fix their identity record before befriending | as stated for the opener. The other side may befriend before fixing its own; its record then comes with its first checkpoint |
| A friend records them when the friendship is first established (3.3) | both identity records go in the befriending act (commit and vote) | as stated |
| Records persist through ended friendships (3.3) | unfriend removes only `friend` | as stated |
| Periodic checkpoint carrying the identity record and all (friend, epoch) pairs, ended ones included (3.2, Alg. 4) | one Checkpoint act carrying the list | as stated. It goes to one random friend at a time, at random times, not to all friends at once |
| Absorption is monotonic: direct heal and observer heal by epoch (Alg. 4) | `ship_fold` | as stated. The paper's handler writes the identity record only for a new entry (Alg. 4, l. 9–10); here it is written whenever missing (see the note in the pseudocode answer) |
| A checkpoint never establishes a friendship the recipient did not will (3.2) | the direct heal adopts only an epoch newer than the recipient's | as stated |
| Restart discards local state (3.2) | the fault injects an empty restart | as stated |
| Vouch carries the custodian's view Lc of p's friends (3.3, Alg. 6) | the Vouch act carries it; Alice′ learns of them (`learned_friend`) and meets them | as stated, without epochs |
| p′ announces at \|V\| ≥ ⌈σ·\|ICList\|⌉, to every friend of p it has learned of (3.3) | Alice′ presents once she holds the threshold of vouches, to friends she knows | partly: one Present per vouch per friend, not one new_identity with all vouches and her new identity record |
| The recipient verifies V against the identity record it stored on befriend (3.3) | Accept counts the statements of custodians it recorded | as stated |
| Rename p → p′ everywhere, epoch kept, identity record overwritten with the new one (3.3, Alg. 7) | `ship_rename` full at Accept: `epoch`, records, notes renamed; the old identity record dropped | as stated. The new record comes with Alice′'s checkpoints, not in new_identity |
| Observers rename FoFMap entries (3.3) | Tell change: Carol renames Alice where she is another's friend or custodian | as stated |
| Rebind carries q's epoch, identity record, friend list and view of p's friends; p′ notifies those revealed (3.3, Alg. 8) | Bob's Accept carries his epoch, his identity record and his friends with their epochs, as after the rename (`ship_rebind_out`); Alice′ adopts them at once. Tell friends passes Bob's view of Alice's friends | as stated |
| A message to a lost key is lost (3.3) | on this platform a joint act needs every party's vote, so an attempt toward the lost Alice waits until the platform gives up (about 0.3 h), and holds the agent's lock meanwhile | differs: an Accept can wait behind such attempts. Skipping them outright made the optimized platform reopen the act at once, a loop with no time passing, so it is not done |

**Contract.** `contract/build.sh` prints the variant with the Calculus's verdict "syntactically_grassroots". The contract's text, the box, is PR 144's, unchanged. Its clauses are carried out as follows:

- **Clause 2:** Tell, plus "Send record ... her friends and her identity record", which is the list in the befriending.
- **Clause 3:** the Checkpoint carrying the list.
- **Clause 4:** the direct heal.
- **Clause 5:** Replace, Vouch, Present, Accept, Tell friends and Tell change, with the rename.

Restore, Checkpoint tell, Checkpoint record and Checkpoint threshold stay in the Logic pragmas but are unused. Restore must stay, because it is the only act that reads the state loss, and without it the platform drops the fault.

**Tests.** `test/ship.sh`: 38 cases, all pass.

## Checked against the SPM paper's SGSG contract (Appendix A, the box)

The SPM paper prints a newer SGSG than PR 144's text. Here is how each of its clauses is carried out in this simulation.

| SPM SGSG clause | Here | |
|---|---|---|
| 1. Name custodians, seal the identity record once, threshold > half; **befriend only once each has sealed** | Name custodian and Identity record (threshold 2 of 3); the opener befriends only once sealed (`genN.sh`), and the other approves a befriending only once its own record is sealed (`sf_approve`) | as stated, by the persons, not by a condition of Befriend: Befriend is GSG's act |
| 2. Friend record: Bob records Alice's identity record and keeps it when the friendship ends | both records go in the befriending act (commit and vote); unfriend removes only `friend` | as stated |
| 3. Friends of friends: Alice tells Bob of every other friend; checkpoints from time to time both ways; each records the friends of the other | Tell, with its epoch; the Checkpoint carrying the list, sent by each person at random times | as stated |
| 4. State recovery: after a minor fault, Alice recovers from Bob's checkpoint their friendship, his identity record and his friends, unless another has taken his place | direct heal by epoch, records and identity record from the list | as stated. A friend replaced by a new identity has no old key to send a checkpoint with, and his epoch is renamed |
| 5. Vouching: Carol, a custodian who knows Alicia, vouches once, by an act of Carol and Alicia; Alicia learns from it the friends of Alice that Carol records | Replace (Alicia asks), then Vouch carrying Carol's view of Alice's friends | as stated, plus PR 144's asking step. In SPM Carol offers |
| 6. Replacement: Bob receives every vouch Alicia holds; once the threshold of the custodians Bob records have vouched, Alicia, **who has sealed her own identity record**, takes Alice's place; she then learns from Bob the friends of Alice he records | Present (one vouch per message), Accept with the threshold condition **and "Alicia has a fixed identity record"** (added to the Logic pragmas), rename, the rebind carrying Bob's list, Tell friends | as stated, but the vouches go one per message, and Accept is Bob's act, not Alicia's Replace |

`contract/seal.diff` shows the Accept condition. The Calculus's verdict is still "syntactically_grassroots".

## What the scenarios found, and the fixes

- **A friend frozen by a restarted coordinator (platform, `opt/rehello.sh`).** Bob voted yes on Carol's attempt, and so held his lock for it. Carol then lost her state, and with it the attempt, so its outcome never came, and Bob could act no more. Now, when Carol meets Bob again after her restart (her hello), Bob releases any lock he holds for an attempt Carol coordinates. In the paper's asynchronous model no one waits, so the question does not arise.
- **A person stuck on one who never answers (`genN.sh`).**
  - A restarted person met its planned peers in a fixed order, so the first one, if it was the lost Alice, held it back forever. Now the one to meet is drawn at random among those not yet met.
  - Alice′ asked her custodians in a fixed order, so she kept asking Carol, who had lost her state and with it her custodianship. Now the custodian to ask is drawn at random among those who have not vouched.
- **Befriend only once sealed (SPM SGSG:1):** see the section above.
- **The stranded friendship (GSG 3.4), as the algorithms have it.** Alice and Bob lost their states 20 minutes apart, before either had a checkpoint from the other. Each recovered every other friendship, but not theirs, though Carol and Frank still record it. In Algorithms 4 and 7 only an endpoint's own checkpoint gives a friendship back (direct heal); a third party's records serve only the observer heal. Section 3.4 says a friendship is recoverable "as long as some surviving agent still records it". That would need a heal from a third party's record, which the algorithms do not have.

## Six scenarios (the replay page's tabs)

All on the optimized platform with the final code, `GLP=<worktree with contract/build.sh applied>`:

| # | Scenario | Command | Outcome |
|---|---|---|---|
| 1 | State loss, epochs climbing | `sim.sh --platform optimized --faults "p01:state:16000" --ring 6 '1' '' 12 3 s1.log` | every friendship back, at its epoch (up to 5) |
| 2 | Two friends lose their states | `--faults "p01:state:14000 p02:state:14000" --ring 6 '1 2' '' 12 4` | all back but their own friendship: stranded (GSG 3.4) |
| 3 | Identity loss, everyone moves | `SF_UNFRIEND=0 ... --faults "p03:identity:12000:q03" --ring 10 '' '3' 32 3` | all four friends accept Alice′, the non-custodian one through the vouch's list |
| 4 | A custodian loses her key | `SF_UNFRIEND=0 ... --faults "p02:identity:12000:q02" --ring 8 '' '2' 30 6` | all four accept; those she was custodian of take Alice′ as custodian |
| 5 | Identity loss and a custodian's state loss | `SF_UNFRIEND=0 ... --faults "p03:identity:12000:q03 p04:state:20000" --ring 8 '4' '3' 24 5` | three of four accept; the custodian who lost her state is stranded from Alice and Alice′ |
| 6 | Twelve persons, all faults | `--faults "p02:state:18000 p08:state:22000 p05:identity:15000:q05" --ring 12 '2 8' '5' 16 7` | both state losses heal; four accept Alice′ amid 22 ends of friendship |

## What still limits size

When a friendship forms, both sides owe many messages at one instant:

- a Tell to each old friend;
- a Tell to the new friend about each of their friends;
- a Send record per custodian and a Send threshold.

The attempts collide, and each commits after 3 to 6 tries. Bundling the record into one message, and giving the new friend one checkpoint of all the friends, would cut most of these. Neither can be written in the contract language as it stands:

- In the Calculus an act's effect is a fixed set of atoms. There is no "for each custodian" or "for each friend" effect, and no place that holds a list.
- So "Alice sends Bob her identity record" cannot add one `records_custodian` atom per custodian. "Alice sends Bob a checkpoint of her friends" cannot add one `records_friend` atom per friend. That is why PR 144's Checkpoint is a marker, with its contents sent piece by piece.

Bundling needs one of two extensions of the Calculus and the compiler:

- an effect quantified over the states of the act's taker ("for each z such that Alice has z as an identity custodian, Bob records z as an identity custodian of Alice");
- or a place that holds a list, with a condition of membership in it.

Either is a change to the language, and so Udi's.
