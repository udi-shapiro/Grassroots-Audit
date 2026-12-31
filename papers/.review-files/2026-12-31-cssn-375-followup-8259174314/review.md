# Independent CSSN follow-up review

- Audit PR: [#375](https://github.com/udi-shapiro/Grassroots-Audit/pull/375), current PR head 454e2ee2f75bb2b5d66f7b763de2f57c3294c767 (merged); Audit main at review time 91a8bba78d521c0f3d267f3cf3a7c6d159392e86.
- New submission: issue comment [8259174314](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8259174314).
- Prior CSSN verdict and evidence: [comment 8252097245](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8252097245), including findings #232, #233, #234 and #365. This report is a follow-up, not a replacement of that history.

## Revisions inspected

1. **Paper:** EShapiro2/SGLP 1341565a9935daffeee2051e295fe3f10e114785; comparison base 0f7c5ba268587b94838947d0fe3da6da2bf20008 (the cited 2f74a82). I read sections/artefact-clauses-cssn.tex, sections/artefact-logic-pragmas-cssn.tex, sections/cssn.tex, sections/gsc.tex, sections/implementation.tex, sections/appendix-cascade.tex, and docs/not-yet-true.md.
2. **Children contract:** EShapiro2/Children 681a923d4f3e8b68b570b6f201411020aa1375c0, including contracts/Children/contract.txt, full-contract.txt, and logic-pragmas.txt.
3. **Lean-Grassroots:** 08e107c8f81cc9289b485af608938ad433ee9d87. The generated Grassroots/CSSN/Children.lean names Children 681a923d4f3e8b68b570b6f201411020aa1375c0. Grassroots/CSSN/Contracts.lean, Consent.lean, and Properties.lean still carry the older SGLP source header 36b771d3299de8292d989d5c80a8ed7e9b19022d.
4. **GLP:** inherited Children artifact at 4d0fc9d1781cb213dc39649b6390b5e384cdf64e; compiler/runtime source at 502ef907bd67c9bae885465c119632e20fe96d48; app/screenshot source at 2f8d162a0860f49204530b022d1f7e5015fd203a; recorded runner 81886dc34071d2a04849816de6a1b43fd4e7786d; recorded scene term f93b0cc5579a08850e2135a122c942bbd353a11f.
5. **Audit run records:** papers/.requests/2026-12-30-CSSN-runs/ at Audit head 454e2ee2f75bb2b5d66f7b763de2f57c3294c767, especially requests-51.txt, second-run.txt, and steps-children-plays.txt.

## Paper and contract comparison

The reorganisation into gsc.tex, the digital-sphere description, the app subsection, and the explicit list of deferred work are useful. The logic pragmas in the paper are unchanged and match the current Children logic pragmas at the cited Children revision. The new natural-language box does **not** have the same acts, conditions and consent requirements as those pragmas/full contract in several material places:

- The box calls itself “the full contract” and says it includes inherited clauses, but it prints only Acquaintance, Friendship, Groups and the six Children clauses. It omits the inherited Ward, Guardians and Warded-Groups clauses (including their effects), while explicitly omitting only Allow. That is an incomplete presentation of the inherited contract. Either include the inherited clauses or label the box an abridged presentation.
- Child acquaint in sections/artefact-clauses-cssn.tex line 21 gives consent only to Alice. Current Children logic-pragmas.txt requires consent of Alice **and Wendy**.
- Children acquaint at line 22 gives consent only to Alice and Bob. Current logic requires consent of Alice, Bob, **Wendy and Will**. The paper also compresses the current non-retired/child conditions.
- Child befriend at line 23 says consent of Alice, but current Children’s inherited Ward-befriend text and the generated implications require the relevant child/person consents (including Wendy, and the inherited Bob/Alice conditions). The displayed clause is not equivalent.
- Children befriend at line 24 gives consent to Alice and Bob, while current logic explicitly requires consent of Wendy and Will in addition to the guardian conditions. Again the displayed clause is not equivalent.
- Children join, Child add at line 33 uses the disjunction “Alice knows Will and is a friend of Bob, or Alice is a friend of Will, or Alice and Bob are one person.” Current Children logic requires the specific current Child-add conditions (Wendy/Will friendship, Alice/Will friendship, both guardianships, child/non-retired status, Wendy as leader) and consent of Will, Alice and Bob. These are not the same condition.

These are paper-text defects, not merely style. They can change who may take an act and who must consent. They are recorded as **CSSN-375-P1 (contract-box fidelity)**. The logic-pragmas file and Lean-generated implications are the stronger current specification; the prose box should be repaired or clearly demoted to an abridgement before it is treated as a full contract.

## Lean

Lean’s generated Children.lean is explicitly generated from Children 681a923... and includes the newer Child-add structure (including Person add), so the current formal object is relevant to the logic pragmas. Contracts.lean proves children_safe, children_bound, children_acts and children_grassroots by kernel-decided checks, and the CSSN properties/proofs are present in Consent.lean and Properties.lean.

What this establishes: the encoded Children implications and the stated CSSN properties are formalized and the displayed theorem bodies are kernel-checking source.

What it does not establish: there is no theorem here that the newly added natural-language box in SGLP is semantically equivalent to those implications, nor that the full text was regenerated from the current contract. The theorem/proof files’ SGLP header still names 36b771d3299de8292d989d5c80a8ed7e9b19022d, and no GitHub Actions build was available for Lean commit 08e107... in this review. Thus the author’s “build with present sources” is recorded as reported, not independently reproduced. This is **CSSN-375-L1 (formal alignment open)**.

## GLP and app

The compiler commit 502ef907... contains a generated programs/cssn/Children.txt whose header still says Children source 0e081a4. Comparing its Logic-pragmas section with Children 681a923... shows a substantive stale difference in clause 3: the current source has the newer Child-add conditions and Person add; the GLP artifact retains the older Ward add, Will in place of Bob form. The generated term therefore cannot be treated as an exact implementation of the cited Children revision without regeneration and a fresh provenance pin. This is **CSSN-375-G1 (implementation/source-version mismatch)**.

The app figure source 2f8d162a... does contain the screenshot test code and the six/supplementary figure shots, but I did not run Flutter or the GLP runtime in this turn. The records under Audit report the village run (51 requests, 51 requested acts taken; 103 committed events in the recorded play) and the eleven scene checks (including ok village: 103 acts, zero faults). Those are useful project evidence, not independent execution by this review. The prior statuses remain:

- **#233:** the revised village replay is accepted only as reported/project evidence at its cited runner; no new independent re-run here.
- **#234:** remains the browser/real-device implementation limitation; no safe-browser guarantee follows.
- **#365:** remains open for the general compiler theorem; a finite scene replay does not prove the compiler theorem for all contracts/runs.
- The paper’s own docs/not-yet-true.md correctly records the Section 5 historical-run limitation and the pending IVMAT change/proof. I do not duplicate those as new findings, per the author’s request, but they remain unverified dependencies.

## Verdict

The revision is a useful, substantially clearer paper reorganisation and its Logic pragmas, current Children source and Lean-generated implications are aligned at the cited pins. However, the new “full contract” box is not faithful to the cited contract/logic pragmas, and the GLP artifact used for the app is not pinned to the cited current Children source and demonstrably retains an older Child-add form. I therefore record **partial acceptance with CSSN-375-P1, CSSN-375-L1 and CSSN-375-G1 open**. The village replay is retained as attributed evidence only; #234 and #365 remain open and #233 remains scoped to its prior replay.

Recommended repair: either regenerate the box from the exact Children 681a923... full text (including inherited Ward/Guardians/Warded-Groups clauses) or label it abridged; then regenerate/pin programs/cssn/Children.txt and the downstream term/app from that same source, and rerun the relevant scene and app checks.

## Addendum for comment 8259318238

I checked the superseding SGLP commit d78d1a0249fa5243e5dec3b221b553376bd2af43. Its only substantive paper change after 1341565 is the Section 3.6 sentence making the Corollary-Cascade liveness assumption explicit; docs/not-yet-true.md is updated to name IVMAT 0a7a5b5 (or its successor), and the implementation paragraph now says “under one assumption on the conditions of the acts”. The contract box, Logic pragmas, proofs, Children source, Lean snapshot and GLP provenance discussed above are unchanged. I therefore retain CSSN-375-P1, L1 and G1 unchanged. The new assumption is an explicit dependency, not an independently verified result here; IVMAT is outside this CSSN/Childhood remit and its cited proof/code remain attributed and open.

## Superseding paper commit addendum

After the submitted 1341565 revision, PR375 comment 8259318238 supplied SGLP d78d1a0249fa5243e5dec3b221b553376bd2af43. The reported change is limited to the Section 3.6 sentence making the Corollary-Cascade liveness assumption explicit, with docs/not-yet-true.md updated accordingly. The contract box, Logic pragmas, Children source, Lean snapshot and GLP provenance are unchanged.

I inspected this as a source-level follow-up. It does not repair the three recorded follow-up findings: CSSN-375-P1 (contract-box fidelity), CSSN-375-L1 (formal alignment) and CSSN-375-G1 (GLP source-version mismatch) remain open. The IVMAT proof/code for the newly explicit assumption is outside this review's authorized public GLP source boundary and remains attributed rather than independently verified. No original finding is closed.