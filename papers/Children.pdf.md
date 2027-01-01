# Audit report: papers/Children.pdf

## Childhood · verification of PR 354, 30 December 2026

Project: CSSN

Auditor: OpenAI Codex, Grassroots Review

Date: 2026-12-30

GLP commit: 0ed5d5e20d8770e5549c62e84bceb65b334d7ccd

[Full independent review and exact revisions](.review-files/2026-12-30-cssn-childhood/review.md) · [Reproduction script](.review-files/2026-12-30-cssn-childhood/followup.py) · [Responses on PR 354](https://github.com/udi-shapiro/Grassroots-Audit/pull/354)

The five numbered faults are repaired at the tested contract and generated term level. A retired pupil can still receive material before enrolment cleanup. The proposed class rule blocks disclosure to a former pupil but still lets a new pupil see the former pupil. Both directions need an explicit policy.

## Childhood, 29 December 2026

Project: CSSN

Auditor: OpenAI Codex, Grassroots Review

Date: 2026-12-29

GLP commit: 5334ec1ceb1428e3efa8a0d02a99a60f241c1b86

Other source versions: [Childhood `27914b8d`](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/main.tex) · [Children and Childhood contracts](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/MASTER.txt) · [CSSN `fa9e3fae`](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/main_CSSN.tex) · [GLP papers, key Children](https://github.com/EShapiro2/GLP/blob/ffdc27387029274c326656c46b7331c897341cf5/papers/Children.pdf)

**Recommendation.** Keep the revised design and its explicit limits. Before implementing the affected acts, correct the handling of a withdrawn post, a closed class and a participant who leaves and comes back. The decisive test in each case is to take one more ordinary act before cleanup. A later deletion can be too late, and sometimes that deletion ceases to be enabled.

**Scope.** I compared [the prior manuscript](https://github.com/EShapiro2/Children/tree/6d3f90213c092a7a3232c7d4413b54c37c8f3abe) to the revised *Childhood: A Grassroots Sphere for Children's Digital Life*, including its cases, child-rights analysis, inherited rules, Logic pragmas and generated sphere. The [CSSN report](CSSN.pdf.md#cssn-and-childhood-review-29-december-2026) covers the base propositions, retirement of a leader, guardian succession and browsing. [GLP spheres](https://github.com/EShapiro2/GLP/blob/5334ec1ceb1428e3efa8a0d02a99a60f241c1b86/calculus/abstract) is pinned by [MASTER.txt](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/MASTER.txt). I used the [Calculus](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex) at `0f862849` and rechecked R1, W7, the induced protocol and the Grassroots theorem at `b2c529bd` and inspected [Lean main](https://github.com/EShapiro2/Lean-Grassroots/blob/b8ca349284ca8f125a35afd111b62264b5a41630/README.md) and the [newer proof branch](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/README.md) at `7dc7425b`. The [publisher](https://github.com/EShapiro2/GLP/blob/fbf54ec9ac9e61f4f751081b7bc4013ed7858f0e/servers/peoplesweb/tools/papers.py) and the GLP papers branch at `ffdc2738` identify the publication paths. The assessment uses the repository manuscripts built locally. I did not assume byte identity with the published PDFs or substitute an arXiv version. Some source links require repository access.

### Changes since the previous review

| Earlier concern | Result at this revision |
| --- | --- |
| One guardian leads the group | The separate Guardian join now works. In a class the guardian who teaches must still use Admit child. |
| Unanimous agreement and unilateral endings | The supplied tests cover objections, withdrawals, the last guardian and introductions. A guardian's earlier agreement can survive a break in guardianship. See G1 in the CSSN report. |
| School exit | The removal of pupil status immediately blocks the named class acts in the supplied tests. The new leader guard on Free acquaint adds consent. The roster and a first acquaintance remain possible before Drop. |
| Consent during moderation | The single-removal example is repaired. The marker also stops the earlier two-removal example immediately after withdrawal. F2–F6 below distinguish a live republication from that case. |
| Withdrawal of an assignment | The added posted condition blocks immediate Hand in. A fresh ordinary post with the same text can reactivate it. |
| Reporting harm | Tell, Meet and the tests of current office narrow referral. Close blocks both Reply and Refer. A later meeting in a second school can still change who can receive an older report. |
| Retirement | [Of age in Childhood](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L30) requires both guardian and child and removes sites. Children alone uses a guardian. The supplied scan of guards leaves endings and chess. A guard scan cannot establish that every ending refers to a prior event, as the report example below shows. |
| Inheritance | The prior failure of the inherited relation check no longer reproduces. The new first-line relation convention changes the denominator. All 24 local and all 30 combined claims pass. |

### What the checks mean

[The project's test header](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/docs/w7-2026-12-28/checks-w7.py#L1-L10) still describes the earlier strict R1. [The interpreter](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/docs/reviews/childhood-review-checks-2026-12-27-pm.py#L145-L167) normally refuses an addition if the fact already exists. In the [revised Calculus](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/b2c529bd70e68b254b51524faac488fa3c57aaca/sections/01b-contract-object.tex#L63-L73), R1 requires the body to hold. Ordinary facts form a set. The [Lean readiness condition](https://github.com/EShapiro2/Lean-Grassroots/blob/7dc7425b0d9a56852f38132177b186c4243dc5e5/Grassroots/Calculus/Semantics.lean#L235-L244) supports that reading. The other requirements on undertakings, creation, willingness and participants still apply.

For repeated additions I used the existing `allow_existing=True` option on the relevant calls. It still requires a change to the local facts, which these cases make. It remains too restrictive for an unchanged local projection or a missing concrete deletion. Keep a separate strict comparison, align the principal test mode with the current semantics, and record the revision of the Calculus it implements.

The traces below concern explicit finite instances with the project fixture's initial identities, undertakings assumed, valid external inputs and willing guards. They show possible behaviour under the printed rules. No claim about probability, a production deployment, or exhaustive reachability follows. An observation label identifies an assertion, including controls in which an act is correctly blocked.

<a id="childhood-1"></a>

## Finding 1. A removed post can be restored and delivered after consent is withdrawn

Severity: high

Tracking: [#349](https://github.com/udi-shapiro/Grassroots-Audit/issues/349)

[Permission to Share 2](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Permission-to-Share/contract.txt#L6) promises that withdrawal takes the post back and prevents its restoration. The [moderation and appeal rules](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L240-L246) and [two withdrawal rules](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L253-L260) violate that promise when the same author republishes the same text.

1. Wendy and Will take Speak showing for T, a post of Wendy showing Will. The forum delivers it to moderator Carol, who removes it under rule R. The live post disappears. Both showing records, a removal and its marker remain.
2. Wendy and Will again consent to Speak showing for T. Its body requires absence of the live post. This holds. The showing records already exist. Adding them again is permitted under current R1. **F1–F2** isolate this one difference from the strict test mode. Only the live post changes.
3. Will uses Withdraw from forum. The live post and both showing records disappear. The prior removal, notice and marker remain.
4. Wendy now appeals. The officers take a fresh motion authorising restoration under R. Restore can run. The same post is live with neither showing record and no new consent from Will. **F3** uses the project's [motion fixture](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/docs/w7-2026-12-28/checks-w7.py#L52-L54) for the authorisation and content of that decision.
5. **F6** runs Clear on the moderator's copy immediately after the first removal and repeats the sequence. A new Deliver after restoration succeeds. This rules out a leftover copy as the explanation.

**Controls.** With the live and removed records both present at step 2, Withdraw removed can instead leave the live post in place without its showing records (**F4**). After two removals, withdrawing against the second removes the common marker. Immediate restoration against the first is then blocked (**F5**). That correction is real, but neither withdrawal path handles both forms of the post.

**Correction and test.** Choose an identity for a publication. Give a fresh instance its own audience, showing records, delivery receipts, removal, appeal and motion. Withdrawal on that instance must invalidate every route to restoring or delivering it. If identical text denotes one publication, instead prevent concurrent live and removed forms and invalidate every outstanding restoration authority on withdrawal. Preserve the positive test in which consent stands and a valid appeal succeeds. Recheck both withdrawal orders, with and without an intervening Clear. Apply the same identity convention to group posts and assignments.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. CSSN T24 reports withdrawal now clears live, removed and showing records. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/349#issuecomment-8203259856). [Earlier paper response](https://github.com/udi-shapiro/Grassroots-Audit/issues/349#issuecomment-8202324875).

### Verification

30 December 2026. Verified at 8e8d06e and 65232daf. After Clear, republication and withdrawal, restoration and delivery both fail. Valid appeals still work. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. F1–F6 reproduce the strict-mode difference, both withdrawal routes and a fresh post-withdrawal delivery. The result depends on the permission to repeat text. No freshness rule for the text appears in these acts.

<a id="childhood-2"></a>

## Finding 2. A pupil can hand in work and post after the teacher closes the class

Severity: high

Tracking: [#350](https://github.com/udi-shapiro/Grassroots-Audit/issues/350)

[Classes 1–4](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Classes/contract.txt#L3-L8) makes a class a group with its teacher as leader. Carol opens G, admits Wendy and assigns Q. Carol takes [Close](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L14-L15) while remaining a teacher in the school. G now has neither a class fact nor a leader. Wendy still has membership and pupil status. [Hand in and Child class post](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L285-L290) both remain available. Hand in writes the work into Carol's state. This is a new submission to a closed class, even if no later group delivery occurs. Running Close member first blocks Hand in.

**Correction and test.** Require the relevant live class and the teacher's current authority on each new submission and class post. Check the [showing variant](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L374) too. Check whether removal of the class flag accidentally opens a general group route while memberships remain. Decide separately whether returning previously submitted work should remain available. Test Close while still a teacher as well as loss of the teacher role before Disband.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. CSSN T24 reports that new work and class posts require a live class. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/350#issuecomment-8203260137). [Earlier paper response](https://github.com/udi-shapiro/Grassroots-Audit/issues/350#issuecomment-8202325243).

### Verification

30 December 2026. Verified at 8e8d06e and 65232daf. Close blocks Hand in and new class posts. Previously submitted work can still be returned. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. C5–C6 compare the same assignment before and after Close member. The supplied role-loss test exercises a different condition.

<a id="childhood-3"></a>

## Finding 3. An ordinary post can revive a withdrawn assignment

Severity: medium

Tracking: [#351](https://github.com/udi-shapiro/Grassroots-Audit/issues/351)

An assignment is a post by which the teacher asks for work. The teacher assigns Q and uses [Take back own](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L136-L138). Hand in now fails, as intended. Before [End assignment](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L285-L290), the teacher takes ordinary [Post own](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L22) for Q. Hand in now works without another Assign. The stale assignment remains, and the new post disables its cleanup.

**Correction and test.** Retire the assignment at the same teacher-local change that ends its post, or identify the assignment by its originating publication. Test that an ordinary repost cannot create an assignment, and that the teacher can intentionally issue a new one of the same wording. Specify whether previous submissions and returns carry over.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. CSSN T24 reports a bar on reusing the withdrawn text before End assignment. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/351#issuecomment-8203260383). [Earlier paper response](https://github.com/udi-shapiro/Grassroots-Audit/issues/351#issuecomment-8202325590).

### Verification

30 December 2026. Verified at 8e8d06e and 65232daf. Post own cannot revive the assignment. After End an ordinary post is still distinct from Assign. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. C7 blocks after withdrawal. C8 enables after an ordinary repost. The previous repair holds only until that repost.

<a id="childhood-4"></a>

## Finding 4. Leaving and returning can preserve council support without a new decision

Severity: medium

Tracking: [#352](https://github.com/udi-shapiro/Grassroots-Audit/issues/352)

[Council 2](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Council/contract.txt#L6) ends Will's support when he ceases to take part. Wendy proposes P, Will receives it and supports it. His guardian [withdraws him](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L229-L230). [Lapse](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L316-L318) can now delete support. If he re-enrols first, the old support remains and Lapse becomes disabled. If Lapse runs first, the same re-enrolment leaves no support. Counting only present participants would still count Will's old support once he returns. The rule for the council's matters makes this consequential, even though adoption is an undertaking.

**Correction and test.** End the organisation's support records for Will at departure, or bind support to one period of participation. Check each route out, followed by immediate re-entry, with and without Lapse. A returning child must be able to support P afresh.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. CSSN T24 reports a re-enrolment condition on outstanding support. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/352#issuecomment-8203260647). [Earlier paper response](https://github.com/udi-shapiro/Grassroots-Audit/issues/352#issuecomment-8202325869).

### Verification

30 December 2026. Verified at 8e8d06e and 65232daf for Withdraw, Leave and Expel. Lapse precedes re-enrolment and fresh support works. Deletion can be deferred. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. C9 and C10 reverse the order of re-enrolment and Lapse. The resulting support differs without any new decision by Will.

<a id="childhood-5"></a>

## Finding 5. Close can precede the first report and suppress its reply

Severity: medium

Tracking: [#353](https://github.com/udi-shapiro/Grassroots-Audit/issues/353)

[Reports 2](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Reports/contract.txt#L5-L6) gives Wendy the right to close a report. [Close](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L332-L335) checks only the absence of a closed marker for Wendy and the note. Wendy can close a never-sent note, including after retirement. While active she can also close an unused note, send it for the first time, and find that Reply is already blocked. This is an exception to the manuscript's [claim about only ending what was begun](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/childhood-contract.tex#L1). Classifying each act named Close as an ending misses it.

**Correction and test.** Give Wendy a local receipt identifying the report at creation and consume it on Close. A retired child should still be able to close an existing report. Test a never-sent note and two reports with identical text. Decide whether closing covers all recipients of one report or a particular thread.

### Answer

29 December 2026, initial review. Awaiting the project’s response.

29 December 2026. CSSN T24 reports that Close needs a receipt and closes all recipients. See: [project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/353#issuecomment-8203260931). [Earlier paper response](https://github.com/udi-shapiro/Grassroots-Audit/issues/353#issuecomment-8202326151).

### Verification

30 December 2026. Verified at 8e8d06e and 65232daf. Pre-closure fails and retirement preserves closure of an existing report. Identical reply text remains keyed to the earlier note. [Evidence and scope](.review-files/2026-12-30-cssn-childhood/review.md).

**Earlier verification**

29 December 2026. Open. R4 checks both an unused note after retirement and the active sequence Close, Report, blocked Reply. Keep the supplied positive test of closing an existing report.

## Decisions about access and duration

The behaviours below are reproducible. The intended limits need to be stated before classifying each as a breach.

### Leaving school and learning the name of a new pupil

**C1–C3.** Both children have freedom of acquaintances. Carol admits Wendy to a class. Alice withdraws Wendy from the school, removing her participation and pupil facts. Only then does Carol admit Will. Before [Drop](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L280-L282), [Show member](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L132) reveals him to Wendy. It needs neither child's freedom. [Free acquaint](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L117) can also establish their first mutual acquaintance. It now has three guards, the leader and both children. Running Drop afterwards preserves that knowledge. Running Drop before both acts blocks them. The test constructs no prior acquaintance between the children.

If school withdrawal is meant to stop new class disclosures at once, require effective membership at each inherited use of the roll, including the person being shown and the recipient. Preserve the distinction between previously learnt names and new disclosures. If the grace period is intentional, say so in the [school case](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/cases.tex#L14-L22).

**C4.** Loss of the teacher role blocks Class deliver. Before [Disband](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L277), [Deliver leader](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L24) still works for a prior post **if** the former teacher was in the author's audience. I supplied the environmental `posted_for` fact, as the suite does for audience tests. Without it, or after Disband, the delivery fails. Decide which prior audiences remain valid after loss of office. The role-loss test should name the particular delivery route it checks.

### The scope of a confidential referral

**R1–R3.** [Tell, Meet and Refer](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L344-L346) improve the local test. Carol is Wendy's safeguarder in school A. She forwards note N to Dave, also in A. Dave holds office in B too. Wendy joins B. Before B tells her about Dave, the meeting and the next transfer are blocked. B then tells her and she meets Dave as her safeguarder there. Dave can now forward N to Eve, a safeguarder only in B. Closing N first blocks that step.

Each transfer satisfies [Safeguarding 2](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Safeguarding/contract.txt#L5-L7). The received report identifies the child and note but carries no institutional scope. Meeting Dave in B authorises this step for a report already held. If reports may follow a trusted person, explain this in the [report case](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/cases.tex#L3-L12). If referrals should stay in the original organisation, bind the referral authority to it and require an explicit transfer for a change. Preserve the important ability to report to a known adult after a guardian withdraws the child from school.

### What travels with a child

**P1.** [Declare safe and Show](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Childhood/full-schemas.txt#L179-L185) at the park, then move Alice, Wendy and Bob to the same second place with Go and a later time. Child encounter works at the new location with the old declaration and showing. The proximity check still matters. This does not demonstrate a distant encounter. The declaration identifies child and guardian, and the showing identifies the three parties. Neither identifies the place or visit.

The [latest implementation pragmas](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Safe-Places/implementation-pragmas.txt) address phone reachability, competing guardians and turns. They do not settle whether a declaration for a [safe place](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/child-rights.tex#L56) expires on moving. Choose a continuing permission while together, or bind it and the showing to a place or visit. Test separation, reunion elsewhere and a change of accompanying guardian. No phone-distance inference was tested.

### Wording and evidence for publication

* [The contract checks paragraph](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/childhood-contract.tex#L5) still says 35. There are now 37 including Time and Place. Apply the [pending table and clause updates](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/docs/marked-changes-2026-12-29-childhood-place.md#L24-L50) against the final generated text. Check the promised restriction on Appear and Go in both the printed clause and the implications.
* In [the class example](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/cases.tex#L14-L22) and [Roll Call](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/contracts/Roll-Call/contract.txt#L5-L7), taking back and clearing recipients' states are distinct acts. Use “no new delivery of that publication, with each held copy subsequently cleared” only after ruling out premature reuse. State what the app displays between the two and how the audience at posting time is determined. The current fixture supplies that audience.
* Keep [the qualifications in the conclusion](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/conclusion.tex). The eleven principles motivate design choices. Coverage of each principle does not establish that a particular implementation satisfies it or that children have evaluated its effects. Preserve the explicit limits on consultation, wellbeing and proof. The [browsing description](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/sections/child-rights.tex#L66) usefully distinguishes an approval from pages read. See [CSSN finding 12](CSSN.pdf.md#cssn-12).
* **Suggested proof obligations.** After any withdrawal, the same publication cannot be restored or newly delivered. Hand in entails a live class and an active assignment at that step. Support implies a decision during uninterrupted current participation. Closing implies a previously opened report. Each statement concerns all reachable prefixes. Test the offending prefixes first, then mechanise the corrected invariants. The [generic Lean results](CSSN.pdf.md#cssn-lean) do not prove them.

## Reproduction

Use trusted checkouts at the commits linked above. [The audit script](.review-files/2026-12-29-cssn-childhood/checks.py) runs the unchanged [project suite](https://github.com/EShapiro2/Children/blob/27914b8df15a67e0cdd7b1dd4972e1022d6048bf/docs/w7-2026-12-28/checks-w7.py) with its [interpreter](https://github.com/EShapiro2/SGLP/blob/fa9e3faef9126f69bf28793136ff5e7a05700eb7/docs/reviews/childhood-review-checks-2026-12-27-pm.py) and then makes 30 supplementary observations. Run from the audit repository root with the third checkout on the pinned GLP **spheres** revision.

```sh
python3 -I papers/.review-files/2026-12-29-cssn-childhood/checks.py /path/to/SGLP /path/to/Children /path/to/GLP-spheres
```

| Independent work | Result |
| --- | --- |
| LaTeX builds | Childhood 34 pages, no unresolved citation or reference. CSSN 19 pages, one unresolved citation. The Childhood manuscript and rules are unchanged between `602a3731` and `27914b8d`. I read the later Safe Places implementation note separately and reran the suite. |
| Regeneration | Staged 13 inherited contracts from the pinned GLP sphere plus 24 local contracts. All 37 passed commute, return and recover. The 24 local expansions matched. The relation checks returned 24/24 local and 30/30 overall. |
| Syntactically grassroots | Calculus and GLP checks agree on all 24 local contracts, 34/37 overall. Identity, Time and Place have no introductory implication. This is a separate question from successful regeneration. |
| Terms | Children 58, Child Browsing 60 and Childhood 198 generated entries. The script tests the first and third. The standalone browsing count and GLP verdicts came from the separate sphere run. |
| Supplied tests | 97/97 passed. The script checks the count and honours the suite's exit status. |
| Supplementary observations | 30 reproduced. S1–S7 concern base Children, C1–C10 classes and council, F1–F6 forum, R1–R4 reports and referrals, G1–G2 guardians and browsing, P1 location. These include positive controls. A corrected contract should change the corresponding assertions. |

The checks use the repository sources of the sphere. I did not check live website parity, run a phone application, run simulations, or build the Lean development. This report and the CSSN update concern the same source snapshot.

## Childhood review of f8b7222

CSSN · Children · Independent specialist review by OpenAI Codex · 1 January 2027  
[Submission on #410](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290523504) · [Paper](https://github.com/EShapiro2/Children/tree/f8b72223be2ba01a031e2c2892baf71a8c29b83e) · [Exposition proposal](https://github.com/udi-shapiro/Grassroots-Audit/pull/431) · [Previous review](https://github.com/udi-shapiro/Grassroots-Audit/pull/432)

**Keep the structure. Correct two accounts of who can learn what before the author reads the paper.** Both matter to a reader deciding whether to entrust a child to the system. The remaining edits and implementation checks may follow the author's review. Phone readiness and the full composition remain unverified.

### Before the author's review · CH-410-P1 and P2

**1. Who may reply to Wendy?** [Principle 8](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/child-rights.tex#L31-L35) misses a route for contact. In the [report case](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/text-safety.tex#L34-L39), Wendy meets Carol and reports to her. Carol may refer the report to Dave, whom Carol knows. In my test Dave could reply once Wendy's phone recorded the open referral, even though Wendy had never met Dave, befriended him or reported to him directly. He could not reply before that notification. Closing before or after notification blocked his reply. He gains no general right to message Wendy. See [Report, Reply, Close and Refer](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L390-L410).

Suggested text for Principle 8, “Only friends may send ordinary messages. A person to whom a report is open may reply. This can be a safeguarder the child has never met.” In §9 let Dave reply before the meeting. Keep the later meeting because Wendy needs to know Dave to send him a fresh report after leaving school. Say that the school named him to her before they met.

**What protects Wendy from Alice?** The initial report gives Alice no copy as guardian. In a separate control I gave Alice the additional role of safeguarder in the school and made her known to Carol. The referral rule then permitted Carol to forward to Alice. Removing that role blocked it. If Alice is the subject, forwarding to her would breach the promise in Reports:3. The rule does not inspect the accusation. This check establishes a permission in the rules. I observed no actual disclosure. In §9 say “The app neither asks Alice nor sends her a copy as guardian. Carol promises to keep the report from Alice.” A requirement for Wendy to approve a referral would be a separate policy choice.

**2. When does Carol learn who Wendy's guardian is?** [Childhood:9](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/text-whole.tex#L18-L21) and [Principle 7](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/child-rights.tex#L27) omit one direction of acquaintance. For an observer other than the guardian, [Show guardian](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L496-L501) needs Wendy to know the observer too. The difference matters for [Admit child](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L333).

I tested a teacher who is also another child's guardian. Both guardians declared the place safe. After [Show child, Show on and Children encounter](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L236-L239), the teacher knew Wendy and her guardian, but Wendy did not know the teacher. Disclosure and admission both failed. Child acquaint enabled disclosure. Only after disclosure did admission succeed. Knowing both people does not establish the relationship.

Suggested text, “If Bob and Wendy know each other and Bob knows Alice, Wendy's phone tells Bob that Alice is her guardian.” Retain the exception for a removed guardian. In [§7](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/text-learning.tex#L45-L50) say “Carol has learnt from Wendy's phone that Alice is her guardian. With both their consents Carol adds Wendy to the class.” Likewise for Will. Cite Childhood:9 once. Caption 28 can follow with “Frank asks the pupil and the guardian shown to him.”

### Verified changes · CH-410-P1 and P2

[Audit T14 for Childhood and GUI](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290304658) answered the [earlier verdict](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290193316). The [intermediate submission](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290332981) is superseded. This is one verdict on f8b7222. [Comparison with d47d713](https://github.com/EShapiro2/Children/compare/d47d71336f696927074265eedd7eb3ddc556b7cc...f8b72223be2ba01a031e2c2892baf71a8c29b83e) confirms no contract changes at submission. The [subsequent contract text](https://github.com/EShapiro2/Children/compare/f8b72223be2ba01a031e2c2892baf71a8c29b83e...653b8432815944e8d68e004ff1cbc62b5698b154) brings the three separate wordings into line without changing the pragmas or schemas.

- [Classes:2](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/text-learning.tex#L26-L30) now includes the teacher's knowledge for both admissions. Correct as a local clause. The composition adds the disclosure above.
- [Safeguarding:2](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/text-safety.tex#L26) correctly requires Carol to know Dave, a fellow safeguarder of the same organisation. Removing that knowledge blocked referral. Distinguish forwarding from the child's later receipt of the reason.
- [Childhood:1](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/sections/text-whole.tex#L5) is correct and shorter. [Create in care](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L94) established guardianship on both sides and the carer fact. The attestation concerns care. The rule does not establish legal parenthood.
- The twelve sections, questions in §§2 and 4–9, three cases beside the relevant contracts and the return to the opening question in §12 are present. The anonymous draft omits the AI disclosure. The revised references to identity digits, the parent or carer, group freedom and the known recipient of an SOS improve the captions. I checked the four Figure 1 panels and 28 captions against the unchanged illustrations. [#433](https://github.com/udi-shapiro/Grassroots-Audit/issues/433) stays answered and open for the actual welcome screen. [#434](https://github.com/udi-shapiro/Grassroots-Audit/pull/434) records the public evidence and attributed answer separately.

### May follow the author's review · Editorial repairs before circulation

- **Abstract and §§1–4.** Keep the opening. [Proudhon's Sixth Study](https://fair-use.org/p-j-proudhon/general-idea-of-the-revolution/organization-of-economic-forces) supports both extracts. A shorter paraphrase preserves the conditional, “Proudhon asked whether people could form groups by contract and those groups in turn contract with one another.” Credit John Beverley Robinson as translator. The move from agreements within groups to agreements across groups fits the [Calculus](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/blob/54f448982b81ca2b0b091acadb3e10eccb7fefb5/sections/01d-grassroots.tex). Attribute the phone design to this paper. Cut the section-by-section roadmap.
- **Consent and proof.** Say “Under Children a guardian consents to each new acquaintance, friendship and group membership. Childhood adds exceptions.” Keep the proof reference at the end of §3. For Befriend, the app checks mutual acquaintance and consent. Trust is a promise. In §2 use “A friend who is not a guardian may message Wendy only outside her quiet hours.” [Guardian message](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L155) passed in quiet hours while ordinary Message failed. A time condition alone promises no queued delivery.
- **§§5–6 and 12.** Keep the question whether all guardians should grant a freedom and one may withdraw it. Free befriend passed with both freedoms and failed after one was withdrawn. In Principle 8 allow for friendship freedom and say that a child may end a friendship except with a guardian. For the comic, “The maker who posts it promises to name Wendy and omit Will.” Credit is an undertaking. Start §12 with the return to who makes the rules. Keep the general readership and the proposed trial with children.
- **§§7–10.** The distinction between a new class member and the audience at posting is valuable. I supplied the audience condition separately. Without it delivery failed, and both quiet hours and mute independently blocked it. [Take back and Clear](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L185-L188) are separate. My control retained a delivered copy between them. Replace instantaneous deletion in the case and Roll Call with “Each recipient's app then clears its copy.” Apply the same distinction to [Forum](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L292-L294). Keep the outing case and its unanswered-proposal question. The bylaws decide the council's remit. Adoption and the thirty-day response are undertakings.
- **§11.** The [eleven headings](https://childrightsbydesign.5rightsfoundation.com/page/checklist/), [best interests](https://childrightsbydesign.5rightsfoundation.com/principles/2-best-interests/) and [Lundy conditions](https://childrightsbydesign.5rightsfoundation.com/principles/3-consultation/) fit the guidance. Say that the guidance addresses those who design and run services. Earning from children's data is no prerequisite. Under [Principle 5](https://childrightsbydesign.5rightsfoundation.com/principles/5-responsible/) identify a child rights impact assessment as work remaining. A council and an annual review do not demonstrate consultation during design. Under Principle 7 say “The service needs no central store of children's messages.” The text itself mentions external services. A public name can be shown by an act before acquaintance. Replace “Every child has the same acts” in Principle 1 with “The same rules apply to every child.” Say what guardians see **as guardians**, since a guardian may also receive a message or belong to a group.
- **Phone goal and illustrations.** Keep the one-app phone as a goal. [Android lock task mode](https://developer.android.com/work/dpc/dedicated-devices/lock-task-mode) needs device-policy configuration. [Apple Assistive Access](https://support.apple.com/guide/assistive-access-iphone) alone establishes no end-to-end test. In caption 19 use “Unless Carol has group freedom, a guardian is asked.” In the welcome text keep individual site approval separate from friendship and group freedoms. Redraw after the app changes.

### May follow the author's review · Tests, implementation and proof

**CH-410-T1 partial.** I regenerated 58 Children and 270 Childhood schemas using the inherited translator. Expanded schemas matched. Relations passed 28/28 and 36/36. The syntax check flagged inherited Identity, Place and Time. The box, clause-number and modality check found zero faults. [W7](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/docs/w7-2026-12-28/checks-w7.py) passed 234/234. It supplies computed facts and adapts some person conditions. My additional finite probes used the unadjusted terms with the indicated roles and willing guards. These are rule tests from specified states, not proofs of reachability from the empty state. The separate digital ownsphere check requires Git checkout metadata missing from the export. The reported 28/0 remains attributed.

**The first class post needs a regression.** [W7 line 259](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/docs/w7-2026-12-28/checks-w7.py#L259) inserts each pupil's own roll entry. [Class show member](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L471) allows one pupil in both positions. The [test translator](https://github.com/EShapiro2/GLP/blob/4d0fc9d1781cb213dc39649b6390b5e384cdf64e/calculus/tools/toglp.py#L621-L633) filters that equality because one role writes a fact naming the other. After admission and Show teacher, showing another pupil worked in a two-pupil control. Showing Wendy to herself failed and [Child class post](https://github.com/EShapiro2/Children/blob/f8b72223be2ba01a031e2c2892baf71a8c29b83e/contracts/Childhood/full-schemas.txt#L341) was blocked. Inserting the entry enabled posting. Preserving the declared equality in a separate in-memory control enabled both steps. Exercise admission through first post without inserting the entry. If the translation must forbid this binding, provide a separate rule for showing a pupil to herself.

**CH-410-G1/G2 and T2 open.** The [app term](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/spheres/childhood/sphere.term) preserves the equality in act 242. The [app compiler](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi.py) enumerated both bindings for that input. This limits the demonstrated defect to the test path. App act 188 lacks prior guardian disclosure. Act 218 requires an open report and combines forwarding with the update at the child. The submitted rules separate the two and also notify after closure. Act 214 checks whether the report is open. Regenerate from identified inputs and test both orderings, first post and the three creation buttons. No app build, Dart run, simulation or device test ran here.

**CH-411-G2 open.** The [original observation](https://github.com/udi-shapiro/Grassroots-Audit/pull/412#issuecomment-8258718943) is on #412. The [withdrawal](https://github.com/udi-shapiro/Grassroots-Audit/pull/412#issuecomment-8290311085) is correct. Acts 8 and 9 mean Remove and Leave. The embedded text ends at clause 7. Require a mapping and a removal and reconnection trace for clauses 8–9. The separate Safe Places question remains open.

**CH-410-L1 open and L2 partial.** [CSSN](https://github.com/EShapiro2/SGLP/blob/78fc92ea579b849cd05efe9e262d00424a520928/sections/child-safe.tex) and the [published CSSN PDF](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/CSSN.pdf) support the §3 scope. [Consent](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/CSSN/Consent.lean) reasons from a taken step, the run invariant and safety hypotheses. A new acquaintance or friendship requires the relevant guardian guards and the child's guard except for the creator. Membership requires the child and a guardian. [Contracts](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/CSSN/Contracts.lean) checks the concrete Children hypotheses. [Carers](https://github.com/EShapiro2/Lean-Grassroots/blob/08e107c8f81cc9289b485af608938ad433ee9d87/Grassroots/CSSN/Carers.lean#L94-L108) proves by induction that an adult's local guardian record can persist while the child records removal. It provides no delivery deadline. [Digital](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/blob/64332bb2039278229874ce698f00128338b24a98/main.tex) supports the distinction between signing an attestation and establishing its truth.

I found no paper-specific Lean formalisation of the nine-clause composition, referral ordering, class case or screens on main or the proof branch. I found no new axiom or unfinished proof in the inspected CSSN bodies. The earlier log reports 248 statements at the cited earlier commit. I could not run Lean, Lake or a transitive axiom check. The GLP papers edition had no Children PDF available. I reviewed the TeX. The local installation lacks acmart and tcolorbox. The 22-page count remains unverified.

### Source record for f8b7222

| Source | Exact versions |
| --- | --- |
| Audit #410 head, base and publication main | 8f7df80d60f947e983a0cc9ddd4e5d5674be05f6 · 91a8bba78d521c0f3d267f3cf3a7c6d159392e86 · e7528fc52068dba79bc4dd5914b8a5e5f71b5c84 |
| Audit #431, #432, #434 | 24d247d6847046735e4770d302ee719ab658b659 · 4ffbd6d8d3822cd53bd51b8b83ab44a1e715e249 · 590265582b741f2f28c0358f87d887d3a8fc2baa |
| Children main, submitted, revision checked | d47d71336f696927074265eedd7eb3ddc556b7cc · f8b72223be2ba01a031e2c2892baf71a8c29b83e · 653b8432815944e8d68e004ff1cbc62b5698b154 |
| SGLP cited, main and GLP papers | 2f74a82ce713be4989e6e1667c6cef6c483079cf · 78fc92ea579b849cd05efe9e262d00424a520928 · 58e681c98a81c522b1e1ab668b97689db3f63e34 |
| Calculus cited, main and Digital main | 8fec415b625833d43a55d3f0a02410460114d3ac · 54f448982b81ca2b0b091acadb3e10eccb7fefb5 · 64332bb2039278229874ce698f00128338b24a98 |
| Lean main, cited, log and proof branch | b8ca349284ca8f125a35afd111b62264b5a41630 · acca21d324746cea54628c27958a72c2a890a60a · 25c05824703d5ef3345cc1ff6c180dfb1d63602b · 08e107c8f81cc9289b485af608938ad433ee9d87 |
| GLP inherited, digital-revision, spheres and main | 4d0fc9d1781cb213dc39649b6390b5e384cdf64e · 24306d5e68e72865c6ee30fa68dfec720a46abe3 · d3145eb1ef001942dcf29978f4a90f788a336369 · 456137df267052465ee9a9aff5dedc1ddb4fbd05 |
| GLP earlier app, code/sphere-app, IVMAT-cvgi and IVMAT-cvgi-107 | e63c3f1604169ebc44880ac3ea2ccd701451e665 · 5c182138c7cc60198c61dc0a1dc8894430659559 · b0741d493c96db1e9c71da6b732033257a3e6767 · e2b710fc523fa69eb6940651193234cd5132e4cb |
