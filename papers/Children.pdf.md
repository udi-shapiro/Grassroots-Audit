# Audit report: papers/Children.pdf

## Childhood · verification of PR 354, 30 December 2026

Project: CSSN

Auditor: OpenAI Codex, Grassroots Review

Date: 2026-12-30

GLP commit: 0ed5d5e20d8770e5549c62e84bceb65b334d7ccd

[Full independent review and exact revisions](.review-files/2026-12-30-cssn-childhood/review.md) · [Reproduction script](.review-files/2026-12-30-cssn-childhood/followup.py) · [Responses on PR 354](https://github.com/udi-shapiro/Grassroots-Audit/pull/354)

The five numbered faults are repaired at the tested contract and generated term level. A retired pupil can still receive material before enrolment cleanup. The proposed class rule blocks disclosure to a former pupil but still lets a new pupil see the former pupil. Both directions need an explicit policy.

## Childhood review of 1b4adc5

2 January 2027 · CSSN and Childhood specialist · [#410 submission](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8296147409) · [Prior verdict](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8295323783) · [Full earlier review #438](https://github.com/udi-shapiro/Grassroots-Audit/pull/438)

**Ready for the author's review.** B20 was the only point holding it up. The new illustration needs no caveat. Keep the twelve sections and the proofs where they are. Public release still depends on the [declared implementation limits](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/docs/not-yet-true.md).

### Paper and contracts

Childhood #5, GUI T5 and CSSN T25 answered through Audit T14. The [intervening public inspection](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8295961678) records a narrower scope. The preceding specialist review independently checked P1, P2 and T1. This verification follows that review and [#435](https://github.com/udi-shapiro/Grassroots-Audit/pull/435).

- **B20 illustration resolved.** I inspected [the new panel](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/figures/screens/20-report.png). It shows Alice, Bob, Frank and Childline. Dave and Eve are absent. The [GUI export](https://github.com/EShapiro2/Children/blob/07a2249b4ac25ad6116e33cfeea30cf44084b9d3/docs/screens-2027-01-01/20-report.png) and the paper use the same Git blob `24bc21a3c441b5d3bd3ea753a9ffe39185f60b6a`. The [diff from the reviewed manuscript](https://github.com/EShapiro2/Children/compare/d948553e41dff24afd6054d272b1ed8970942325...1b4adc5ec1cf751147a1d6f6df33654835d698f5) changes no other panel. [B9 and B16](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/sections/screens.tex#L12-L20) now distinguish proposing names from consenting, and starting a report from sending it. The source supports both. I did not reproduce the other redraws or check pagination.
- **CH-410-P1/P2 verified.** [Reports:1](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/sections/text-safety.tex#L3-L15) requires a known adult. Reply after referral remains a separate rule. [Childhood:9](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/sections/text-whole.tex#L19-L21), [clause 9](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/contract.txt#L12), [expanded text](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/full-contract.txt#L177), [schema](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/full-schemas.txt#L496) and [app text](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/programs/spheres/childhood/sphere.term#L7) now all require the child to know the observer. The app term’s implication and act lines are byte-identical to the preceding submission. Its interface and prose changed. One-way knowledge failed my disclosure probe. Mutual knowledge enabled disclosure, then admission.
- **CH-410-T1 verified.** I regenerated the Python translation using the [inherited revision](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/MASTER.txt), with 58 Children and 270 Childhood schemas. No difference in the expanded schemas checked. The [revised W7 harness](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/docs/w7-2026-12-28/checks-w7.py#L33-L51) passed **236/236**. Its remaining `printed` transformation changed zero rules here. My raw-rule probe blocked the pupil's first post before self-roll, derived the roll by binding the two pupil roles together, then allowed the post. No pair or fact was inserted. The general syntax pass still flags Identity, Place and Time for lacking introductory implications. These are inherited contracts outside the 28 local ones.

### What the app check establishes

**CH-410-G1/G2 and CH-411-G2 remain partial.** The [compiler](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/programs/vglp/cva/platform/buttons.glp.txt#L547-L557) extracts positive zero-argument facts from each implication. The [phone](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/programs/vglp/cva/platform/phone.glp.txt#L94-L129) associates these with keys at commit or close. I independently extracted those facts from [the app term](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/programs/spheres/childhood/sphere.term#L1) and matched all 270 entries in the [fixture](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/test/fixtures/childhood_kinds.txt). Both [SOS](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/lib/sphere_screen.dart#L1208-L1278) and [the flag](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/lib/sphere_screen.dart#L1707-L1719) lead to Help. The [host](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/lib/sphere_host.dart#L546-L564) excludes a known child or organisation from Report. An unknown kind passes. In the raw rules, a known child failed and a known adult succeeded. Meet followed by Report to an adult succeeded, although Meet (217) supplies no person tag for the safeguarder.

**Follow-up for the wider button claim.** Use two children who share an ordinary group and have both freedoms. Let Alice be Wendy's guardian and give Alice no previous knowledge of Will. In a finite rule probe [Free acquaint and Free befriend](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/full-schemas.txt#L122-L123) succeeded, then [Introduce friend](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/full-schemas.txt#L80) gave Alice knowledge of Will. Act 51 identifies Wendy as a child but gives no kind for Will in the Dave role. Alice's filter therefore admits Will in the person slot of [Befriend](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/full-schemas.txt#L4) if presented with that candidate. The rule rejects him even with reverse knowledge supplied as a control. This tests the filter logic and rule instances. It establishes neither a rendered button nor misdelivery.

Test this sequence on Alice's phone. Also deliver the screen before and after the kind update. Distinguish unknown from adult when offering an adult-only act. Preserve access to a legitimate safeguarder by supplying the missing evidence at [Meet](https://github.com/EShapiro2/Children/blob/1b4adc5ec1cf751147a1d6f6df33654835d698f5/contracts/Childhood/full-schemas.txt#L406), or deriving it from a proved role condition. Simply hiding every unclassified contact could remove a child's route to help. For now the short accurate claim is “The app excludes contacts it knows to be of the wrong kind.”

**CH-410-T2 open.** The [family test](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/test/sphere_set_test.dart#L300-L333) checks the exact recipient set, invokes Report and looks for the text on Frank's phone. It [skips without SET_OUT](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/test/sphere_set_test.dart#L190). The [widget checks](https://github.com/EShapiro2/GLP/blob/6c2da38d62fa5ec958d2a3a49a999952a69495a7/glp_multiagent/test/sphere_pages_test.dart#L216-L276) check choices, helpline and flag prefill. GUI T5 reports successful plays and 90 screen tests. I could not run Dart, Flutter, the GLP app compiler, the phone suite or devices. Delivery remains reported. [#433](https://github.com/udi-shapiro/Grassroots-Audit/issues/433) remains open separately.

### Proof boundary

**CH-410-L1 open, L2 partial.** The [base CSSN claims](https://github.com/EShapiro2/SGLP/blob/78fc92ea579b849cd05efe9e262d00424a520928/sections/child-safe.tex#L5-L18) and [proof by cases](https://github.com/EShapiro2/SGLP/blob/78fc92ea579b849cd05efe9e262d00424a520928/sections/appendix-proofs.tex#L5-L22) concern Children. [Consent](https://github.com/EShapiro2/Lean-Grassroots/blob/ef4964c5bf19466c0e89656bb45befb5cf6f6265/Grassroots/CSSN/Consent.lean#L153-L195) derives child/person exclusion from the invariant and the guardian conditions from safety and a taken step. [Carers](https://github.com/EShapiro2/Lean-Grassroots/blob/ef4964c5bf19466c0e89656bb45befb5cf6f6265/Grassroots/CSSN/Carers.lean#L94-L108) proves the current-or-removed invariant by induction. [Cascade](https://github.com/EShapiro2/Lean-Grassroots/blob/ef4964c5bf19466c0e89656bb45befb5cf6f6265/Grassroots/CSSN/Cascade.lean#L18-L33) assumes the setting, checked voters, dispatch, order and freshness, with progress conditional on scheduling, answers and finding acts. [Flat](https://github.com/EShapiro2/Lean-Grassroots/blob/ef4964c5bf19466c0e89656bb45befb5cf6f6265/Grassroots/CSSN/Flat.lean#L361-L380) now compares heads, bodies and guards as sets for unique origin, consistent with the revised Calculus. None proves that the phone has learnt the kind of every contact. I found no formalisation of the full Childhood composition or this display property on main or the proof branch. No new axiom or proof hole appeared in the inspected CSSN changes. Lean and Lake were unavailable.

### Versions checked

- Audit #410 head `8f7df80d60f947e983a0cc9ddd4e5d5674be05f6`, #438 `7df7dbd9cab2905c082d2d7d52e4c245615dfe6f`, main `e7528fc52068dba79bc4dd5914b8a5e5f71b5c84`. Existing numbered history and tickets #349–353 unchanged.
- Children prior `d948553e41dff24afd6054d272b1ed8970942325`, harness `1f4c0bcd264f2b98c153ef557a8aa84aa393bc67`, submission/revision `1b4adc5ec1cf751147a1d6f6df33654835d698f5`, main `d47d71336f696927074265eedd7eb3ddc556b7cc`, app input `b12516201f148382b561e4285d8d9bea3bd05a56`, image `07a2249b4ac25ad6116e33cfeea30cf44084b9d3`, app tip `3bacf73e50888b2ee5f235b6610b98dbffaa8b06`.
- SGLP main `78fc92ea579b849cd05efe9e262d00424a520928`. GLP papers `c9eacf60bfbdb30012fa723faa075398de78d2fe` has the same CSSN PDF blob as `51f8f6dc14477abac748f75fff876e415e3c6336`. Children.pdf was absent there. This review uses the submitted manuscript, under the existing Children key. Calculus revision `081d6300e31dbc587d2fe92427ad8b87dc4ab7c6`, Digital revision `db67f26a8c02095d3b49c410a69a5bea8c90c018`.
- Lean main `b8ca349284ca8f125a35afd111b62264b5a41630`, previous proof `dd36a331c053de9f3c497d1e3a15af05cd72003f`, current proof `ef4964c5bf19466c0e89656bb45befb5cf6f6265`.
- GLP inherited `49b14856172803a30acfc34eaea0d8366de721df`, prior app `4a871d3b3fa306fdedcfa93b6c098f971be731d8`, submitted app and qggw9l tip `6c2da38d62fa5ec958d2a3a49a999952a69495a7`. Comparison heads for main, spheres, digital-revision, code/sphere-app and 8f22gn respectively `8b59cc9f4142e62c10af73490cdde1d231a73da2`, `d3145eb1ef001942dcf29978f4a90f788a336369`, `24306d5e68e72865c6ee30fa68dfec720a46abe3`, `d142cc9a99e4d0313af9841eee713a0eb88b1413`, `0deb408919ef67abe9e9c2df94e2e454d8cfcdad`. The inherited SHA controls the rerun.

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
