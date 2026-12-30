# CSSN and Childhood · independent review of the replies to PR 354

30 December 2026 · From Udi's chat · CSSN specialist review

**Verdict.** Accept the five Childhood repairs at the contract and generated term level. The original Children leader-delivery trace is blocked. The new GLP app plays the village through act 103. **Hold the joint correctness claim.** Retirement in Childhood, the lifetime of a removal vote and both directions of class disclosure still need decisions. The generic Lean results do not settle any of those three questions.

This supplements [the original review](https://github.com/udi-shapiro/Grassroots-Audit/pull/354) at `4266fc82fe864fda4d7cf60e0b0dc43b3fd5b93a`. I checked the [paper response](https://github.com/udi-shapiro/Grassroots-Audit/pull/354#issuecomment-8202326419) and [contract response](https://github.com/udi-shapiro/Grassroots-Audit/pull/354#issuecomment-8203261185), including the replacement answer on #230. A proposed clause, a revised manuscript and a tested contract are separate evidence. No approval of a proposal is implied.

## Three cases to settle before implementation

### 1. Retired recipients · #230

**Verified in Children.** A child's retirement blocks the new group post, delivery of an earlier post to its retired leader and an adult's message to the retired child. The suite also rejects posting to a closed group. I checked the relevant Groups and Warded Groups changes at the cited GLP revision against the test inputs. This supersedes the earlier leader counterexample for these inputs.

**Reproduced in Childhood.** There are two separate Of age steps. The first sets `retired`. The [enrolment step](https://github.com/EShapiro2/Children/blob/e0d67b1f53d629248881a0f0a2fdd11794c12f78/contracts/Childhood/full-schemas.txt#L231) later removes participation and pupil facts. A correct eventual cleanup need not be the next step.

| After Will retires, before that second step | Observation | Control |
| --- | --- | --- |
| Wendy speaks a fresh text in the forum. Deliver to Will. | [Forum Deliver](https://github.com/EShapiro2/Children/blob/e0d67b1f53d629248881a0f0a2fdd11794c12f78/contracts/Childhood/full-schemas.txt#L240) adds `forum_delivered` to retired Will. It uses the organisation's remaining participant fact. | Perform the enrolment step before delivery. The same delivery fails. |
| Wendy makes a new child class post. Supply the audience fact for Will. | [Class deliver](https://github.com/EShapiro2/Children/blob/e0d67b1f53d629248881a0f0a2fdd11794c12f78/contracts/Childhood/full-schemas.txt#L289) adds `group_message` to retired Will. | Omit `posted_for`, or clean up enrolment first even with that fact. Both block delivery. |

Only the second witness assumes the audience fact. I supplied it explicitly. I did not establish that a running audience service supplies it. The forum witness needs no such assumption. Listing acts a retired child can **guard** misses a passive recipient.

**Repair.** If retirement cuts off new deliveries immediately, require `~retired(Bob)` in Forum Deliver and `~retired(Carol)` in Class deliver. Audit other recipient positions on that same criterion. Retain both orderings in the tests, including a live recipient as a positive control. Until then restrict the sentence about receiving no post to the Children routes actually checked. A delayed cutoff would need to name the separate act.

### 2. Whose vote expires? · G1

**Verified.** The changes to Children and Growing Up remove the departing guardian's own agreements. Tests cover Resign, End guardian, Guardian unfriend and a returning voter. The CSSN appendix now reflects the change.

**Different witness.** Alice, Carol and Dave guard Wendy. Carol agrees to end Dave's guardianship. Dave resigns with Alice. Carol agrees to appoint Dave again. Alice and Dave make him a guardian again. Alice can now end that new guardianship using Carol's old vote. Withdraw that vote after reappointment and the same ending is blocked.

The [ending rules](https://github.com/EShapiro2/Children/blob/e0d67b1f53d629248881a0f0a2fdd11794c12f78/contracts/Childhood/full-schemas.txt#L36-L39) distinguish `agreed_end(Wendy,Dave,_)` from `agreed_end(Wendy,_,Dave)`. End guardian clears both. Align Resign and Guardian unfriend with it if the vote concerns a particular appointment. This is the smaller rule and respects the intervening affirmative vote. No appointment identifier is needed for this case. If the vote is intentionally durable, say why it survives a fresh decision to appoint.

### 3. Who may be shown and who may see? · C1–C4

On the current term Wendy can lose school participation, then learn newly admitted Will's name or become acquainted with him before Drop. Acquaintance persists after Drop. I started without that acquaintance. The [proposed change](https://github.com/EShapiro2/Children/blob/e0d67b1f53d629248881a0f0a2fdd11794c12f78/docs/w7-2026-12-29/childhood-class-roll.patch#L62-L64) blocks both routes. It checks both pupils in Class acquaint.

**Reverse the disclosure.** The proposed Class show member checks that Carol, the viewer, is a pupil. Bob, the person displayed, need only be listed. After Wendy leaves and Will joins, Will can obtain a new roll entry for Wendy. Drop first and the entry cannot be obtained. This is a fresh disclosure, independent of what earlier classmates remember.

**Recommendation to Udi.** Approve the aim, with a condition. For pupil-to-pupil disclosure require current pupil status at both ends. Preserve a separate case for displaying the current teacher and specify what the teacher may see for cleanup. Test both directions before and after Drop and the teacher exception. If historical rosters are intended, specify the viewer and time boundary instead.

C4 remains a separate policy choice. Loss of the teacher role blocks Class deliver. The former teacher can still receive via Deliver leader with the audience fact before Disband. Say whether leadership alone continues to confer that right. If it should end immediately, add the role condition on the class-specific leader path.

## Paper and contract decisions

The contract authors report changes to Logic pragmas at `8e8d06e`. I checked the resulting rules and replayed the supplied tests. “Verified” below concerns the identified fault at these revisions. It implies neither a release of a phone app nor a proof for arbitrary runs.

| Finding | Independent result | Keep the claim this narrow |
| --- | --- | --- |
| #349 · withdrawn consent | **Verified.** Withdrawal clears the live and removed versions, showings and removal records. Even after Clear, republication and withdrawal, a new motion cannot restore or deliver the post. A valid appeal while consent stands still works. | Keep the two-removal case. No need for a new publication identifier to fix this trace. |
| #350 · closed class | **Verified.** The relevant posting variants and Hand in require a live class. Return of earlier work remains available. | Separate new work from completion of existing work. |
| #351 · withdrawn assignment | **Verified.** Ordinary republication of those words is blocked until End assignment. After it, an ordinary post does not revive the assignment. | The rule temporarily reserves the text. Say so instead of implying immediate erasure. |
| #352 · school exit | **Verified for re-entry.** Withdraw, Leave and Expel prevent re-enrolment with old support. Lapse must run first. Fresh support then works. | Distinguish stored support pending Lapse from a fresh decision. No claim of immediate deletion or a proof of tally correctness. |
| #353 · report closure | **Verified.** Close requires an actual open receipt and closes all recipients. An existing report can be closed after retirement. | A new report with the same note can reopen replies. I first sent an actual reply, closed and re-reported. Identical reply text is still blocked and different text succeeds. A distinct conversation per submission would require a different key. |

**#347 and G2 · safe browsing.** [The revised local state](https://github.com/EShapiro2/SGLP/blob/c1c1038f5683beef7d32b26ecfa51e1094202719/sections/atomic-transactions.tex#L15) includes participating volitions. [The browsing argument](https://github.com/EShapiro2/SGLP/blob/c1c1038f5683beef7d32b26ecfa51e1094202719/sections/browsing.tex#L17-L19) now distinguishes a decision from a read. Removing the earlier blanket denial of a decision record is correct. Replace the remaining claim about what a guardian can know with this narrower sentence.

> The protocol records site decisions in the participants’ histories. Reading a page creates no contract act or page entry for a guardian.

A grant survives succession. The departing guardian cannot disallow it afterward and the replacement can. Say this once and treat links to other allowed sites by the same destination rule. No browser ran. Redirects, subresources, restored tabs, local browser history and closing an open page on revocation remain acceptance tests. Silence in an act history establishes none of these.

**#348 · guardian as leader.** Verified [Child withdraw](https://github.com/EShapiro2/Children/blob/e0d67b1f53d629248881a0f0a2fdd11794c12f78/contracts/Children/full-schemas.txt#L69) with Alice in both roles after Close. Both the remaining membership and listing disappear. The revised [appendix](https://github.com/EShapiro2/SGLP/blob/6d608e7b28aec96ab2ef166e261e93f63d71b1b3/sections/appendix-cascade.tex#L31) permits the equality and the paper states reflexivity. Keep this proof. Reconcile “introduces” in [the overview](https://github.com/EShapiro2/SGLP/blob/c1c1038f5683beef7d32b26ecfa51e1094202719/sections/cssn.tex#L20) and “knows” in [Childhood](https://github.com/EShapiro2/Children/blob/1206662e004e3c7ba56e7b5ae3d5fe7f4ce6630f/sections/child-rights.tex#L54) with **can learn**. If actual eventual knowledge is intended, cite the progress condition and require that the relevant relationship persists.

**#244 · attestation.** The revised CSSN distinguishes recorded declarations from real parenthood and majority. State the witness for early retirement in the modality paragraph. An act and its participants can be evidenced in the run. Establishing that it preceded legal majority takes external evidence. Failure to act on time is a different obligation. The operator supplies the minor's will in the operated-ward case. Do not count the phone as an additional consenting person.

**R1–R3 and P1 · policy left implicit.** I reproduced the cross-school referral. Before Tell the second meeting fails. After Tell and Meet in B, Dave can forward a report received through A to a safeguarder in B who holds no such role in A. Close before forwarding blocks it. A safety declaration and showing made in the park can still be used after all three move home. Co-location is still required. If these are the intended policies, retain two short sentences in the condensed Childhood cases.

> A report can travel through a safeguarder shared by two organisations once the child has met that safeguarder in the second. A declaration of safety follows the people to their next shared location.

## What the mathematics and the code establish

**#231 · contract and protocol.** The [Calculus statements](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/465894fd20a129b817370c8ad5d3f5189b079e5c/sections/01d-grassroots.tex#L30-L45) separate Interaction, Grassroots and First common act. The first concerns a finite prefix, two distinct persons and a correct extension containing a joint guard after both have undertaken the contract. It need not be their first encounter. The last concerns participants and has a creation alternative. Enter can introduce a new ward without a guard on the new side. A joint-guard interaction and the first act spanning two sets of participants are different events.

CSSN's appendix invokes the syntactic criterion for the **contract**. For the **protocol** claim, name the result transferring it to induced runs and check its assumptions, or state the contract corollary only. Keep the conditional child acquaintance example separate. Existing guardians, specific knowledge and willingness do real work there. The two-person theorem does not quantify over arbitrary wards.

**Lean-Grassroots.** On the revised formalisation, [grassroots_item2](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Meeting.lean#L548) has the finite-prefix conclusion above, with an act of the contract or a supercontract. The previously reported restriction about no prior interaction is gone. I checked the W7 head-agent condition, operated-agent semantics, activity projection and the volition history construction. The separate [wards theorem](https://github.com/EShapiro2/Lean-Grassroots/blob/98ddc8f21e9537429b3625d5a80f91bebacb9bf5/Grassroots/Calculus/Wards.lean#L858) depends on particular acquaintance implications, finite projections and person or end-of-run ward hypotheses. Show that the actual guarded Children implications instantiate those premises before citing it for children. I found no imported proof of the CSSN capabilities, the browsing policy or the Childhood cases in the examined sources. A scan of the six examined Calculus modules found no proof placeholders or declared axioms. The repository check stopped at `lake build Grassroots` because Lake was unavailable. Build, kernel and transitive axiom checks remain unverified here.

**#232–233 · implementation.** The authors reported two plays stopped at Make guardian. The newer [GLP scene runner](https://github.com/EShapiro2/GLP/blob/ac4d1f1e4539c557412e4ccff37c4b4f1f9f1f4e/programs/cssn/scenes/test.sh) passed **11/11** here, including village (103 acts), guardians (29) and resigned (18). I checked the Digital Children term, the computed guardian agreements, the consent questions and the compiled app path. The agreement conditions use the child's atoms. The README identifies the Children input at `384c663`. The relevant contracts agree with the current snapshot. This supersedes the stop for this runner. It does not retrospectively validate the older program or every Section K check.

I compiled the Dart GLP executable in a scratch staging area with the versioned app and runtime inputs and existing local dependencies. The replay covered the scenes only. I did not build the whole repository from a clean checkout or test a phone. For [CSSN §4.6](https://github.com/EShapiro2/SGLP/blob/c1c1038f5683beef7d32b26ecfa51e1094202719/sections/implementation.tex#L9), replace “under its conditions” with the precise IVMAT theorem, its input restrictions, initiator and voter assumptions, fairness and output language. Explain which generated version it covers. A passing trace cannot supply that mapping. Keep #232 open. For #233 cite this runner, term and revision in the paper and identify precisely which scene the figure depicts. #234 remains open. The October table is historical and I did not regenerate it.

## Shorter papers with the same force

| Location | Cut or combine | Preserve |
| --- | --- | --- |
| CSSN §§4.3–4.5 | Replace the second generic definition and restatement of the Calculus proof with a citation and one instantiation paragraph. | The precise quantifiers, creation case, scope of the induced protocol and how a minor supplies consent. |
| CSSN capabilities and appendix | Use one table by new fact, listing its producing acts, guards and exceptional equalities. Prove exhaustiveness once. | Enter, common guardian, guardian leading a group, and the difference between enabling and scheduling introductions. |
| CSSN §4.7 and related work | Give the history boundary once. Cross-reference it instead of repeating a privacy promise. | One succession example and a concrete browser enforcement test. |
| Childhood catalogue and rights discussion | Keep the condensed table and representative cases. Avoid repeating each contract description in the rights discussion. | The two short policy sentences above and one example in which exit precedes cleanup. |
| Both appendices | Generate counts and inventories from one named input per version. Omit duplicate state descriptions already implied by an invariant. | The corrected 58 implications (57 in clauses plus personal undertaking), both agreements and the explicit ward omission. Childhood has 37 contracts including Time and Place. Do not count a generated identity helper as an additional clause. |

The revised sources built locally to 15 and 16 pages respectively with no unresolved references observed. The shorter versions are worth keeping. The small qualifications above carry more information than restoring the discarded exposition.

## Reproduction and limits

Run [followup.py](followup.py) in isolated Python 3 with three trusted checkouts. It imports the pinned project suite, then checks new cases and positive and negative controls. A successful observation of a counterexample means **the problem reproduced**.

```sh
python3 -I followup.py /path/to/SGLP /path/to/Children /path/to/GLP
```

| SGLP checker · Children · GLP spheres | Project tests passed | Further observations reproduced |
| --- | ---: | ---: |
| 7f9ed137 · 8e8d06e8 · c2400604 | 123/123 | 14/14 |
| 7f9ed137 · e0d67b1f · e466cf79 | 126/126 | 14/14 |
| Same, plus proposed class change in scratch | 128/128 | 15/15 |
| 7f9ed137 · 65232daf · 0ed5d5e2 | 126/126 | 14/14 |

For the third row only, apply the `contracts/Childhood/*` and `docs/w7-2026-12-28/checks-w7.py` parts of `docs/w7-2026-12-29/childhood-class-roll.patch` in a disposable Children checkout. The extension uses the project's interpreter. Its scenarios are independently chosen, while any common interpreter error could affect both sets of results.

The latest run reported 37 contracts checked, 24/24 local relations and 30/30 overall. The Python syntactic check passes for 34/37. Identity, Place and Time lack an introductory implication. The generated counts are 58 and 198 schemas (201 for Childhood under the class proposal). I compared expanded schemas and generated terms locally. I did not test the live website. The [interpreter](https://github.com/EShapiro2/SGLP/blob/7f9ed1375b1410caaad01d32052a886925e88541/docs/reviews/childhood-review-checks-2026-12-27-pm.py#L164-L167) permits overlapping additions in this suite but still rejects an unchanged fact set or a missing concrete deletion. Calculus R1 tests the body, and protocol history may change when facts do not. Treat these as finite tests with willing guards and stated environmental inputs. They do not check all permitted traces, fairness or actual delivery by a device.

I rechecked the revision branches after the initial runs. The later CSSN appendix supplies the guardian-knowledge argument. Shorten it to “Enter creates knowledge together with guardianship. Make guardian requires friendship, which entails knowledge.” This avoids implying prior knowledge of a newly created ward. The refreshed Childhood revision uses the newer sphere base and agrees on the two expanded schemas. The newer Lean branch tracks Calculus `465894fd`. The relevant theorem scopes remain as described above.

### Exact revisions

Each link identifies a Git tree. The paper source repositories and the proof branches may require access. The GLP main comparison checks for relevant changes. The executed app uses its separately identified commit.

| Evidence | Revisions in order |
| --- | --- |
| CSSN · counts and agreements | [`849bfbbac17474e5c4a5c4bbfdce0dbe86df6345`](https://github.com/EShapiro2/SGLP/tree/849bfbbac17474e5c4a5c4bbfdce0dbe86df6345) · [`7e26af215b0d87a3607c219eabaf27eb9081cb2e`](https://github.com/EShapiro2/SGLP/tree/7e26af215b0d87a3607c219eabaf27eb9081cb2e) |
| CSSN · main and revision snapshots | [`7f9ed1375b1410caaad01d32052a886925e88541`](https://github.com/EShapiro2/SGLP/tree/7f9ed1375b1410caaad01d32052a886925e88541) · [`5e4bdf62db8adcd798a1f80715f3ab1734d0dd3e`](https://github.com/EShapiro2/SGLP/tree/5e4bdf62db8adcd798a1f80715f3ab1734d0dd3e) · [`c1c1038f5683beef7d32b26ecfa51e1094202719`](https://github.com/EShapiro2/SGLP/tree/c1c1038f5683beef7d32b26ecfa51e1094202719) · [`6d608e7b28aec96ab2ef166e261e93f63d71b1b3`](https://github.com/EShapiro2/SGLP/tree/6d608e7b28aec96ab2ef166e261e93f63d71b1b3) |
| Childhood · table and reported contract fix | [`0f50d0c9adc410b88597bed6eaaf60f9a044177a`](https://github.com/EShapiro2/Children/tree/0f50d0c9adc410b88597bed6eaaf60f9a044177a) · [`8e8d06e874dcac5433e751ab35731ae3b58a29b2`](https://github.com/EShapiro2/Children/tree/8e8d06e874dcac5433e751ab35731ae3b58a29b2) |
| Childhood · main and revision snapshots | [`e0d67b1f53d629248881a0f0a2fdd11794c12f78`](https://github.com/EShapiro2/Children/tree/e0d67b1f53d629248881a0f0a2fdd11794c12f78) · [`65232daf7ef660850b5241a2c5f6b8db9c74a90e`](https://github.com/EShapiro2/Children/tree/65232daf7ef660850b5241a2c5f6b8db9c74a90e) · [`1206662e004e3c7ba56e7b5ae3d5fe7f4ce6630f`](https://github.com/EShapiro2/Children/tree/1206662e004e3c7ba56e7b5ae3d5fe7f4ce6630f) · [`69e11696f533ea8e7dbe8ce43e8c41cbb7c93b31`](https://github.com/EShapiro2/Children/tree/69e11696f533ea8e7dbe8ce43e8c41cbb7c93b31) |
| Calculus · cited statements, R1, comparison, current proof target | [`1def6e5870853fc53a24ca614cf000b0e552451a`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/1def6e5870853fc53a24ca614cf000b0e552451a) · [`7055551fe706243bf890b7b4366ffd2236d78173`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/7055551fe706243bf890b7b4366ffd2236d78173) · [`41da8f0b07f25d0a4da4b81bcbb357ae00b6539a`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/41da8f0b07f25d0a4da4b81bcbb357ae00b6539a) · [`465894fd20a129b817370c8ad5d3f5189b079e5c`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/465894fd20a129b817370c8ad5d3f5189b079e5c) |
| Lean · main and proof sources | [`b8ca349284ca8f125a35afd111b62264b5a41630`](https://github.com/EShapiro2/Lean-Grassroots/tree/b8ca349284ca8f125a35afd111b62264b5a41630) · [`db14ef14874ae43eed3e7472511d459421021439`](https://github.com/EShapiro2/Lean-Grassroots/tree/db14ef14874ae43eed3e7472511d459421021439) · [`49cec063f694d85d0b98c6a713e167a2aa68e1d9`](https://github.com/EShapiro2/Lean-Grassroots/tree/49cec063f694d85d0b98c6a713e167a2aa68e1d9) · [`98ddc8f21e9537429b3625d5a80f91bebacb9bf5`](https://github.com/EShapiro2/Lean-Grassroots/tree/98ddc8f21e9537429b3625d5a80f91bebacb9bf5) |
| GLP · group fixes and base for 123 tests | [`2880c9d72f1ab551e0efe069b01618ff907e1e26`](https://github.com/EShapiro2/GLP/tree/2880c9d72f1ab551e0efe069b01618ff907e1e26) · [`d58265254ef431baa0127c194cb00361f9cf3711`](https://github.com/EShapiro2/GLP/tree/d58265254ef431baa0127c194cb00361f9cf3711) · [`c2400604e2af35402cd808d21855ea3bbfa24076`](https://github.com/EShapiro2/GLP/tree/c2400604e2af35402cd808d21855ea3bbfa24076) |
| GLP · subsequent sphere bases | [`e466cf79ef8ab6c0a3132a8e8769418861573414`](https://github.com/EShapiro2/GLP/tree/e466cf79ef8ab6c0a3132a8e8769418861573414) · [`0ed5d5e20d8770e5549c62e84bceb65b334d7ccd`](https://github.com/EShapiro2/GLP/tree/0ed5d5e20d8770e5549c62e84bceb65b334d7ccd) |
| GLP · scene runner and its Children input | [`ac4d1f1e4539c557412e4ccff37c4b4f1f9f1f4e`](https://github.com/EShapiro2/GLP/tree/ac4d1f1e4539c557412e4ccff37c4b4f1f9f1f4e) · [`384c663398a6c1c927909c998bd04d2a3e155999`](https://github.com/EShapiro2/Children/tree/384c663398a6c1c927909c998bd04d2a3e155999) |
| GLP · main comparison only | [`b810ea7e493d0522dd5ffb275f6a6d71e0c9320f`](https://github.com/EShapiro2/GLP/tree/b810ea7e493d0522dd5ffb275f6a6d71e0c9320f) · [`ad939557b940f6261d5e0a41d2d698b6bf94b98e`](https://github.com/EShapiro2/GLP/tree/ad939557b940f6261d5e0a41d2d698b6bf94b98e) |
| Audit · publication base | [`799a8879d4cb113cb0d27d32533774ade83cc25f`](https://github.com/udi-shapiro/Grassroots-Audit/tree/799a8879d4cb113cb0d27d32533774ade83cc25f) |

[Earlier CSSN report](../../CSSN.pdf.md) · [Earlier Childhood report](../../Children.pdf.md) · [Original project tests](https://github.com/EShapiro2/Children/blob/8e8d06e874dcac5433e751ab35731ae3b58a29b2/docs/w7-2026-12-28/checks-w7.py)
