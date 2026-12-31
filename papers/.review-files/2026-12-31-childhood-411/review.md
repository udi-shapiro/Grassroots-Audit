# Independent review of Childhood follow-up PR 411

Date: 2026-12-31  
Auditor: OpenAI Codex, CSSN/Childhood  
Audit PR: [#411](https://github.com/udi-shapiro/Grassroots-Audit/pull/411)  
Audit base: `91a8bba78d521c0f3d267f3cf3a7c6d159392e86`  
Audit head reviewed: `3247fff2a112f041f5a52bcb5645f8cc4d4e7a71`

## Scope and duplicate/history check

PR 411 is a new, open follow-up (one commit, two report-file changes) to PR 410 and the earlier PR 368 CSSN replay. It has no assigned reviewer, reviews, inline comments, or prior verdict. I found no duplicate Childhood review for this exact head. PR 399/401 remain the preceding Childhood review history: their paper-level acceptance did not close the formalisation, exact generated-app, or independent-execution gaps. The project comments and author reports are treated as attributed evidence, not verification.

The current PR head, base, changed paths, and discussion were rechecked immediately before this report was prepared.

## Exact sources

* **Paper and contracts:** [Children `681a923d4f3e8b68b570b6f201411020aa1375c0`](https://github.com/EShapiro2/Children/tree/681a923d4f3e8b68b570b6f201411020aa1375c0), including `main.tex`, `sections/`, `contracts/`, and `docs/not-yet-true.md`.
* **Inherited manuscript:** [SGLP `2f74a82ce713be4989e6e1667c6cef6c483079cf`](https://github.com/EShapiro2/SGLP/tree/2f74a82ce713be4989e6e1667c6cef6c483079cf).
* **Calculus:** [`8fec415b625833d43a55d3f0a02410460114d3ac`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/8fec415b625833d43a55d3f0a02410460114d3ac).
* **Lean:** [Lean-Grassroots `acca21d324746cea54628c27958a72c2a890a60a`](https://github.com/EShapiro2/Lean-Grassroots/tree/acca21d324746cea54628c27958a72c2a890a60a).
* **GLP requested app source:** [`e63c3f1604169ebc44880ac3ea2ccd701451e665`](https://github.com/EShapiro2/GLP/tree/e63c3f1604169ebc44880ac3ea2ccd701451e665); the follow-up also names [`b23c0e2f2ae7e515ed206d4c01e44dfb973c7508`](https://github.com/EShapiro2/GLP/tree/b23c0e2f2ae7e515ed206d4c01e44dfb973c7508).
* **SGLP replay checkout:** GLP [`6ce651adf4dacf81edf1955b7ef9439afe6fdf69`](https://github.com/EShapiro2/GLP/tree/6ce651adf4dacf81edf1955b7ef9439afe6fdf69), executed by workflow commit [`c445167cb78e177b0c39fbfab5a49a50073a33c9`](https://github.com/EShapiro2/GLP/tree/c445167cb78e177b0c39fbfab5a49a50073a33c9), run [52977803868](https://github.com/EShapiro2/GLP/actions/runs/52977803868).

## Findings and disposition

| ID | Status | Result |
| --- | --- | --- |
| **CH-411-P1** | **Accepted at paper level** | I read the current Childhood manuscript and contract text. The nine Childhood clauses, the 20 added contracts, and the acknowledged not-yet-true list are internally consistent for the paper-level claims under review. The three wording corrections in the PR 410 author comment (Principles 1, 2, 7) are explicitly deferred by the author; I do not raise them as findings here. |
| **CH-411-G1** | **Open — probe not independently reproducible** | The PR reports a 1,024-case finite consent comparison and a constructed intermediate state in which `Show child` remains locally enabled after `Remove guardian` but before cleanup. The result is plausible and the table is semantically useful, but the JavaScript probe is not committed in this PR and no executable input/output is supplied. I could not independently rerun it. Treat the result as project/auditor evidence, not a closed proof. |
| **CH-411-G2** | **Open — exact source provenance** | At both GLP pins, `programs/spheres/childhood/sphere.term` contains `digital_childhood_8` and `digital_childhood_9` and corresponding `act(8, ... Remove ...)`/`act(9, ... Leave ...)` entries. Thus the generated term is not literally limited to clauses 1–7. However, the term is pre-generated and has no source-commit map to Children `681a923`. At b23, `programs/cssn/Children.txt` explicitly identifies the older source `0e081a4`, and `cascade/Children/manifest.md` identifies another old copied artifact (`836fbcf5`). The term’s existence and identifier count therefore do not establish that the current paper’s clauses 8–9 were generated from the cited revision. Clarify the PR’s “clauses 1–7” wording and publish the exact 8–9 input-to-rule map. |
| **CH-411-T1** | **Partially independently checked; execution remains open** | The workflow file at `c445167...` checks out GLP `6ce651...`, runs `GLP_SECTIONS=SGLP bash test/run_all_tests.sh`, and explicitly sets `continue-on-error: true` and exits 0 after printing the real status. GitHub metadata confirms job `164029269321` completed at run `52977803868`; the job’s green conclusion is therefore not a pass result. The report’s 219/235 and 16-failure count is consistent with the submitted run summary, but job logs/artifacts were not available through the connector and I did not execute the suite. Keep the October replay failures as a recorded, attributed result; do not call the replay independently reproduced or “all tests passed.” |
| **CH-411-T2** | **Open — no phone/reconnect verification** | The intermediate-state table tests a constructed local state only. The PR itself says reachability, cleanup priority, offline/reconnect behavior, and phone disclosure remain open. This is correctly scoped and is not evidence of a phone safety guarantee. A future closure needs a public versioned trace with Bob offline and reconnecting, recording eligibility and recipients at each transition. |
| **CH-411-L1** | **Open — formalisation boundary unchanged** | Lean `acca21d...` contains the older CSSN/Children and Child-Browsing developments and a Carers clause-3 theorem whose headers point to stale Children sources. It contains no Childhood-specific development for the current nine-clause Childhood contract or the other new contracts. The claimed 248-statement output and Carers result remain attributed; they do not close this scope gap. |
| **CH-411-S1** | **Simplify/reporting** | Keep the useful three-row intermediate-state table, but move the 1,024-case enumeration and generated-rule counts to a small reproducibility appendix containing the exact script, inputs, and output hash. In the main review report, replace “displays clauses 1–7” with “the generated term contains rules numbered 1–9, but semantic provenance for clauses 8–9 is unverified.” This is shorter and more precise. |

## Three-source assessment

### Paper and contracts

The exact Children revision was read. Its nine Childhood clauses and 20 new contracts are present and the manuscript explicitly records unimplemented phone behavior, missing child consultation, and unproved properties in `docs/not-yet-true.md`. I therefore accept the paper-level scope and do not convert those acknowledged limitations into new findings. The PR’s constructed guardian-removal case is a valid motivation for checking scheduling and disclosure, but it is not a proof of safety or liveness.

### Lean-Grassroots

Lean proves the existing Children/Child-Browsing material and the stale-pinned Carers clause-3 result. It does not, at this exact commit, formalise the current Childhood contract, the generated 28-contract sphere, or the intermediate-state/reconnect claim. I could not build Lean in this environment, and the cited check output was not independently available at the exact Lean tree.

### GLP and SGLP

The GLP generated sphere term is real at both cited snapshots and includes IDs/actions 8 and 9, but the checked-in Children source and cascade manifest are old and no source pin ties the pre-generated term to Children `681a923`. The consent helper source is readable and its subset condition is consistent with the stated finite comparison, but the comparison script and constructed state are not part of the submitted change.

The SGLP workflow is independently inspectable: it checked out `6ce651...`, built the REPL, and ran the SGLP section and four CSSN record checks. Its wrapper intentionally reports failures while returning a successful GitHub job. The workflow metadata and checkout pin are independently verified; the numerical 219/235 result and individual replay diagnostics remain attributed because I could not retrieve the logs/artifacts or run the suite here.

## Conclusion

**Accept PR 411 as a useful, correctly scoped follow-up record, but do not mark Childhood fully independently verified.** It closes no prior formalisation or exact generated-app gap. Record the intermediate-state result and October replay as attributed/partially inspected evidence, retain the 16 replay failures, and request the exact source-to-generated map for Childhood clauses 8–9 plus a committed/reproducible offline–reconnect trace. The earlier PR399/401 open boundaries remain in force.
