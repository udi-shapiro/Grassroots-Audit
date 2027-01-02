# Audit report: papers/Children.pdf

## Childhood review of d948553

2 January 2027 · CSSN and Childhood specialist · [Request on #410](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8295078257) · [Prior verdict](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290654412) · [Earlier review #435](https://github.com/udi-shapiro/Grassroots-Audit/pull/435)

**Keep the twelve sections. Before the author reads the paper, correct or annotate one illustration, Appendix B, screen 20.** The two paper changes requested in the preceding review are sound. The author can review the paper without waiting for another app build, a phone trial or a full Lean development.

Childhood #5, CSSN T25, Calculus T33 and GUI T5 answered through Audit T14. [#437](https://github.com/udi-shapiro/Grassroots-Audit/pull/437) records that answer. The checks below address the same submission independently. P1 and P2 here refer to the dated findings on f8b7222. The earlier [December dispositions](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8258723257), [#412 correction](https://github.com/udi-shapiro/Grassroots-Audit/pull/412#issuecomment-8290311085) and [#432](https://github.com/udi-shapiro/Grassroots-Audit/pull/432) / [#434](https://github.com/udi-shapiro/Grassroots-Audit/pull/434) stand. The five original tickets [#349](https://github.com/udi-shapiro/Grassroots-Audit/issues/349)–[#353](https://github.com/udi-shapiro/Grassroots-Audit/issues/353) are closed. This follow-up leaves the numbered index and answer counts unchanged.

### Before author review · the SOS illustration

[Screen 20](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/figures/screens/20-report.png) offers Carol five recipients. [§2](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/sections/read.tex#L3-L6) defines a person as an adult. [Reports:1](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/sections/text-safety.tex#L3-L15) and [the formal rule](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/contracts/Childhood/full-schemas.txt#L390) require an adult the child knows. The welcome screen also directs the child to a grown-up.

The names change roles between the examples. The decisive evidence is in the **same run**. The [fixture](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/glp_multiagent/test/sphere_set_test.dart#L222-L271) creates Dave and Eve as Bob’s children and makes them friends of Carol. [The picture test](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/glp_multiagent/test/sphere_set_pictures_test.dart#L45-L51) opens Help from Carol’s saved state. [The cards](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/glp_multiagent/lib/sphere_screen.dart#L1241-L1278) offer the two children alongside the adults. [App act 213](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/programs/spheres/childhood/sphere.term#L1) requires the recipient to be a person. In my regenerated rule test a known child failed and a known adult succeeded. The screen offers two invalid choices. What happens after a tap, including whether anything is sent, remains untested.

This is a concrete instance of the [known reporting limitation](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/docs/not-yet-true.md). It matters now because the illustration contradicts the explanation a reader is asked to assess. For this draft add **“In this run the app also offers Dave and Eve, who are children. Neither is eligible to receive a report.”** Or omit that panel pending regeneration. Keep Reports:1.

**The implementation repair may follow author review.** Offer positively identified known adults, including non-friends. Test the exact choices Alice, Bob and Frank in this state, with Dave and Eve absent and the helpline still available. Repeat through the [flag route](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/glp_multiagent/lib/sphere_screen.dart#L1703-L1725), including a message from a child. Check selection, dispatch and receipt separately. Then replace the panel and remove the caveat.

### Verified corrections

- **CH-410-P1 · verified in §9 step 5 and Principle 8.** [Case](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/sections/text-safety.tex#L33-L41) · [rules](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/contracts/Childhood/full-schemas.txt#L390-L411). Wendy reports to Carol. Carol can forward to Dave while Wendy is offline. Dave can reply only after the open referral reaches Wendy’s state, even before they meet. I tested both orders of closure and notification. Both blocked reply. Alice gets no copy by virtue of guardianship. If Alice is also an eligible co-safeguarder, the formal referral conditions can permit forwarding to her. Keeping the report from its subject is Carol’s undertaking. This distinction makes steps 3 and 4 defensible.
- **CH-410-P2 · verified in §§7, 10 and Principle 7.** [Admissions](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/sections/text-learning.tex#L43-L47) · [disclosure](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/contracts/Childhood/full-schemas.txt#L496-L501) · [admit](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/contracts/Childhood/full-schemas.txt#L333). A Safe Places encounter let the observer know Wendy and her guardian without Wendy knowing the observer. Disclosure failed. Child acquaint enabled disclosure. Admission still required prior disclosure. Both examples now respect that order. Own-guardian disclosure has its own rule. The [successor text](https://github.com/EShapiro2/Children/compare/d948553e41dff24afd6054d272b1ed8970942325...bcc65b0f2e7a3ea0166988edaef7293cb0aa04d0) corrects both contract files without changing the rules. **Before public distribution** regenerate the [app text](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/programs/spheres/childhood/sphere.term#L7), which still omits Wendy’s knowledge even though act 264 checks it.
- **CH-410-T1 · verified for the first post.** I reran [W7](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/docs/w7-2026-12-28/checks-w7.py#L270-L283) on both the submitted and successor texts with [the updated translator](https://github.com/EShapiro2/GLP/blob/70baa8327b7c95b7481bec6a298d5bcfd05d41a3/calculus/tools/toglp.py). **236 passed, 0 failed on each.** The harness supplied computed facts and adjusted person conditions in 38 entries. It restored zero missing alias pairs. On the unadjusted term I admitted a pupil, showed the teacher, checked that posting failed, showed the pupil to herself and posted successfully. No roll fact was inserted. The one-way disclosure test at line 888 should cite **P2** when next edited. Retain the raw first-post check and fail explicitly if the harness has to restore aliases again.

### Figures and captions

I compared [Figure 1](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/sections/read.tex#L52) and [all Appendix B captions](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/sections/screens.tex) with the supplied images and the corresponding rules. The only correction I would require now is B20. Each screen shows a point in a sequence. The image alone cannot establish completion of the act.

| Panels | What the comparison supports |
| --- | --- |
| Fig. 1, 1–4 | Alice’s children, Wendy’s page, Wendy’s choice about Will with SOS visible, and Alice’s site decision match. The digits help distinguish non-friends. |
| B1–5 | Phone type, undertaking, the two names, nearby identification and the friendship question fit the sequence. The screens cannot establish personal trust. |
| B6–9 | The revised introduction distinguishes grants, followed by choosing a nearby guardian and selecting the child’s phone. At B9 the guardian proposes names and the child agrees. Say that directly. |
| B10–14 | Alice’s pending decisions, Carol’s information, the child and guardian selected together, the menu and a reason for ending a site fit. Only the site example is pictured. Childhood:7 supplies the other reasons. |
| B15–18 | Carol’s pending choice and friends, the message flag, location visibility and quiet hours, and the group control fit. At B16 say the flag **starts** a report. B18 correctly allows for group freedom. |
| B19–21 | Pupil work and posts fit. B20 has the recipient error above. B21 shows the site decision and the reason. The helpline in B20 illustrates one country. |
| B22–24 | Frank’s home, class and work pages fit the teacher’s role. The last screen offers return with remarks. |

**[#433](https://github.com/udi-shapiro/Grassroots-Audit/issues/433) · wording substantially corrected, ticket still open.** The [page fixture](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/glp_multiagent/test/fixtures/childhood_page_lines.txt) and B6 agree. I checked friendship with both freedoms and after withdrawal, group creation before and after grant and withdrawal, and ordinary versus class admission. Free join still requires the leader. Site Allow still requires child and guardian. A short clarification can follow the review. “Your grown-up must agree to each new site. They can let you choose friends and groups.” Keep the visibility sentence. Add “They can see where you are while the app is open, even when you ask for help.” B17 and §9 explain why that matters.

### Other changes may follow author review

The opening question about who agrees for a child gives the reader a reason to follow Proudhon’s idea of an agreement between the parties. §2 makes the distinction between rules, promises and attestations concrete. §§3–4 take the reader from the base contract to children’s choices. Keep the cases in §§5–9, the combined rules in §10, the eleven principles and limits in §11, and the general conclusion on revising the rules with children. The paper distinguishes the authors’ assessment from consultation with children. Keep that distinction and the proofs in the cited technical work.

1. Shorten the roadmap. After the opening rule of Children add “Growing Up lets guardians agree in advance to some choices.” In Principles 7–8 qualify access **as guardian** and distinguish ordinary messages from replies. Mention assessment of the effects on children under Principle 5.
2. In §7 step 4 separate withdrawal and clearing. In my probe a delivered copy survived Take back until [Clear](https://github.com/EShapiro2/Children/blob/d948553e41dff24afd6054d272b1ed8970942325/contracts/Childhood/full-schemas.txt#L188). “Wendy takes back her post. Each member’s phone then clears its copy.” A copy retained in a report is a separate case.
3. State the limitation on removal once under Principle 2 and refer to it under Principle 8. The two passages differ over who requested the interrupted act. “If a guardian’s phone goes off during an act, removal may have to wait until it reconnects.” A timed example cannot establish that every interruption blocks removal.

### Implementation and proof limits · may follow author review

**CH-410-G1/G2 and CH-411-G2 · partial.** The Childhood logic pragmas and expanded schemas at the reported program input and submission agree. The [submitted program](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/programs/spheres/childhood/sphere.term) contains all nine clauses. Acts 251–263 implement visibility and cleanup for clause 8. Acts 264–269 handle disclosure, hiding and restoration for clause 9. Act 188 now requires disclosure, 246 permits the pupil’s own entry, and 218 forwards separately from open and closed notification in 219–220. Act 214 checks openness. These specific gaps are repaired at rule level. Acts 8 and 9 are Remove and Leave.

I regenerated the abstract test terms at the inherited base with the cited translator. The checker reported 44 contracts with zero faults, 28/28 and 36/36 relations, 58 Children and 270 Childhood entries and no expanded-schema differences. The separate syntactic grassroots test still flags Identity, Place and Time. I did not regenerate the complete digital app. The submitted compiler matches the code/sphere-app compiler, whose tracked term differs. The newer project branch has the same submitted term and Help path but a changed compiler. Rebuild with a recorded source map and compare both rules and displayed text before release.

**CH-410-T2 · open.** I counted 33 entries in the [play record](https://github.com/EShapiro2/Children/blob/c280985f8e998fc6087cd08bf1c300b567db6b2e/docs/lines-2026-12-31/results-28.txt). It identifies a generated input and the d142cc9 compiler. Some organisation plays end one actor short by design. The reported removal test succeeds with a delay and fails without it. The reconnection test uses availability of an acquaintance action as a proxy. Check the actual guardian facts after removal, reconnection and reappointment too. The [three creation checks](https://github.com/EShapiro2/GLP/blob/4a871d3b3fa306fdedcfa93b6c098f971be731d8/glp_multiagent/test/sphere_phones_test.dart#L241-L281) distinguish child, care and group. I inspected the assertions. I could not run Dart or Flutter. No simulations or phones were run here.

**CH-410-L1 open, L2 partial.** The [CSSN paper](https://github.com/EShapiro2/SGLP/blob/78fc92ea579b849cd05efe9e262d00424a520928/sections/child-safe.tex), its [proofs](https://github.com/EShapiro2/SGLP/blob/78fc92ea579b849cd05efe9e262d00424a520928/sections/appendix-proofs.tex) and the [GLP edition](https://github.com/EShapiro2/GLP/blob/51f8f6dc14477abac748f75fff876e415e3c6336/papers/CSSN.pdf) support the base scope. In the Lean proof branch, [Consent](https://github.com/EShapiro2/Lean-Grassroots/blob/dd36a331c053de9f3c497d1e3a15af05cd72003f/Grassroots/CSSN/Consent.lean#L167-L255) uses a taken step, safety and the run invariant to recover guardian guards and the child’s guard, with the creator exception for acquaintance and friendship. [Contracts](https://github.com/EShapiro2/Lean-Grassroots/blob/dd36a331c053de9f3c497d1e3a15af05cd72003f/Grassroots/CSSN/Contracts.lean#L99-L114) checks concrete hypotheses and derives both guards for adding a site. [Carers](https://github.com/EShapiro2/Lean-Grassroots/blob/dd36a331c053de9f3c497d1e3a15af05cd72003f/Grassroots/CSSN/Carers.lean#L94-L108) proves by induction that a guardian recorded at the adult is current or marked removed at the child, exclusively. This allows temporary disagreement and gives no deadline. [Cascade](https://github.com/EShapiro2/Lean-Grassroots/blob/dd36a331c053de9f3c497d1e3a15af05cd72003f/Grassroots/CSSN/Cascade.lean#L18-L33) treats Children under setting, voter, dispatch, order and freshness hypotheses, with further scheduling and answer assumptions for correctness. It cannot certify the app screens.

I found no paper-specific formalisation of the full Childhood composition, report ordering or SOS eligibility on main or the proof branch. No local axiom or unfinished proof surfaced in the CSSN modules inspected. Lean and Lake were unavailable, so the earlier 248-statement log remains attributed and I did not check transitive axioms. Calculus and Digital support distinguishing a person’s will from the app’s actions and an attestation from its truth. I checked the TeX and pictures. I could not verify pagination or a separate GLP Childhood PDF.

### Source record for d948553

| Source | Full commit IDs in the order named |
| --- | --- |
| Audit #410 head, base, publication main | `8f7df80d60f947e983a0cc9ddd4e5d5674be05f6` · `91a8bba78d521c0f3d267f3cf3a7c6d159392e86` · `e7528fc52068dba79bc4dd5914b8a5e5f71b5c84` |
| Audit #412, #435, #437 | `a570361f0fc03d3bdf5eaa87913234ad7a1ebba5` · `fbfc1f909fa38f5d0e9a9932f75acb482748988a` · `c882b9b9df64f6b679d3a8b30afd1432ee3187fb` |
| Children previous, submission, later revision | `f8b72223be2ba01a031e2c2892baf71a8c29b83e` · `d948553e41dff24afd6054d272b1ed8970942325` · `bcc65b0f2e7a3ea0166988edaef7293cb0aa04d0` |
| Children main, program input, app record | `d47d71336f696927074265eedd7eb3ddc556b7cc` · `c26c7007ee3b0f899a36da799dbc9ad883f9ae6e` · `c280985f8e998fc6087cd08bf1c300b567db6b2e` |
| CSSN cited, SGLP main, GLP papers | `2f74a82ce713be4989e6e1667c6cef6c483079cf` · `78fc92ea579b849cd05efe9e262d00424a520928` · `51f8f6dc14477abac748f75fff876e415e3c6336` |
| Lean main, proof branch | `b8ca349284ca8f125a35afd111b62264b5a41630` · `dd36a331c053de9f3c497d1e3a15af05cd72003f` |
| Lean earlier citation and log | `acca21d324746cea54628c27958a72c2a890a60a` · `25c05824703d5ef3345cc1ff6c180dfb1d63602b` |
| GLP inherited, translator, submitted app | `4d0fc9d1781cb213dc39649b6390b5e384cdf64e` · `70baa8327b7c95b7481bec6a298d5bcfd05d41a3` · `4a871d3b3fa306fdedcfa93b6c098f971be731d8` |
| GLP code/sphere-app, project branch at comparison and recheck | `d142cc9a99e4d0313af9841eee713a0eb88b1413` · `47eeb29c509ad5bec1bbf0a9a4176fe33f4e2356` · `49b14856172803a30acfc34eaea0d8366de721df` |
| GLP main, spheres, digital-revision | `8b59cc9f4142e62c10af73490cdde1d231a73da2` · `d3145eb1ef001942dcf29978f4a90f788a336369` · `24306d5e68e72865c6ee30fa68dfec720a46abe3` |
| GLP IVMAT-cvgi, IVMAT-cvgi-107 | `b0741d493c96db1e9c71da6b732033257a3e6767` · `e2b710fc523fa69eb6940651193234cd5132e4cb` |
| Calculus cited, review-363, main | `8fec415b625833d43a55d3f0a02410460114d3ac` · `0078002cd4a7edd085d322202046b97141c5eac7` · `83dd0e01d53602b0e3bbe4663eb40675c725a179` |
| Digital review-363, main | `7076946aa84c78fb9588d020a24c9f6b1b2fbb89` · `64332bb2039278229874ce698f00128338b24a98` |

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
