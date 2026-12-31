# Independent review of Childhood PR 410

Date: 2026-12-31  
Auditor: OpenAI Codex, CSSN/Childhood  
Audit PR: [#410](https://github.com/udi-shapiro/Grassroots-Audit/pull/410)  
Audit base: `91a8bba78d521c0f3d267f3cf3a7c6d159392e86`  
Audit head reviewed: `8f7df80d60f947e983a0cc9ddd4e5d5674be05f6`

## Scope and history

PR 410 is the single-file request for the Childhood manuscript at Children `681a923...`. Before posting, I checked the exact current head, base, changed file, requested reviewers, reviews, inline comments, and all conversation. It has no assigned reviewer or formal review. The substantive history consists of author comment [8258236765](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8258236765), a prior partial audit comment by Udi [8258508196](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8258508196), and the author's request to end this snapshot before a plainer-text revision [8258536784](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8258536784). I preserve those attributions; neither the author's report nor the prior acknowledgement substitutes for independent verification.

PR399/401 are the earlier Childhood review history. Their paper-level acceptance and subsequent answers did not close the formalisation, exact generated-app, or independent-execution boundaries.

## Exact sources

* **Paper and contracts:** [Children `681a923d4f3e8b68b570b6f201411020aa1375c0`](https://github.com/EShapiro2/Children/tree/681a923d4f3e8b68b570b6f201411020aa1375c0), including `main.tex`, `sections/`, `contracts/`, `docs/decisions.md`, and `docs/not-yet-true.md`.
* **Inherited manuscript:** [SGLP `2f74a82ce713be4989e6e1667c6cef6c483079cf`](https://github.com/EShapiro2/SGLP/tree/2f74a82ce713be4989e6e1667c6cef6c483079cf).
* **Calculus:** [`8fec415b625833d43a55d3f0a02410460114d3ac`](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/8fec415b625833d43a55d3f0a02410460114d3ac).
* **Lean:** [Lean-Grassroots `acca21d324746cea54628c27958a72c2a890a60a`](https://github.com/EShapiro2/Lean-Grassroots/tree/acca21d324746cea54628c27958a72c2a890a60a).
* **GLP digital/app source:** [`e63c3f1604169ebc44880ac3ea2ccd701451e665`](https://github.com/EShapiro2/GLP/tree/e63c3f1604169ebc44880ac3ea2ccd701451e665), with the cited digital contracts at [`4d0fc9d1781cb213dc39649b6390b5e384cdf64e`](https://github.com/EShapiro2/GLP/tree/4d0fc9d1781cb213dc39649b6390b5e384cdf64e).

## Findings and disposition

| ID | Status | Independent result |
| --- | --- | --- |
| **CH-410-P1** | **Accepted at paper level** | The exact manuscript says Childhood has nine clauses, with 20 new contracts. I read the contract text and the corresponding Logic pragmas. The paper’s source-level description is internally consistent, and its `docs/not-yet-true.md` explicitly records absent phone runs, unproved properties, lack of child consultation, and other implementation limits. Those acknowledged limits are not new findings under the request. |
| **CH-410-P2** | **Deferred, not a finding** | The author’s comment 8258236765 identifies three wording changes for the next commit: other guardians removing an out-of-reach guardian, removal waiting for a phone to return, and Principle 7’s “another child also learns” wording. I leave them attributed and deferred as requested; I do not treat the author’s statement as verification. |
| **CH-410-L1** | **Open — no current Childhood formalisation** | Lean `acca21d...` contains the older CSSN/Children and Child-Browsing developments. `Grassroots/CSSN/Contracts.lean` headers point to stale SGLP/Children commits, and `Carers.lean` proves a Carers clause-3 invariant against Children `a85f156`. There is no Childhood-specific file for the current nine clauses or the other 27 contracts. Lean therefore proves only the existing Children/Child-Browsing scope and the stale-pinned Carers result; it does not prove the current Childhood paper. |
| **CH-410-L2** | **Not independently checked** | The request attributes a 248-statement check, `world.py` result, and output blob `25c05824703d5ef3345cc1ff6c180dfb1d63602b`. The cited output was not available through the connector at the exact Lean tree, and I could not run the Lean build here. The count and zero-fault result remain project evidence. |
| **CH-410-G1** | **Open — exact GLP source/app provenance** | GLP `calculus/SPHERES.txt` explicitly places Children in the Childhood sphere, so the absence of Children from the abstract sphere catalogue is expected. But at e63, `programs/cssn/Children.txt` identifies old source `0e081a4`; the generated Childhood `sphere.term` is pre-generated and has no source pin to Children `681a923`. The exact current contract-to-app mapping is consequently unverified. |
| **CH-410-G2** | **Open — generated rules do not establish semantics** | The e63 generated term contains 243 distinct `digital_childhood_` identifiers, and the claimed app has generated rules, but counts and generated predicates do not establish that all 28 current contracts or clauses 8–9 are correctly represented. At the cited GLP tree, the old checked-in Children source and cascade material are not the current paper revision. |
| **CH-410-T1** | **Not independently checked** | The project reports `ownsphere.py --check` as 28 contracts/0 faults and W7 as 234 tests/0 failures. I did not execute either command in this environment. These are attributed test results, not independent closure of the prior PR399/401 execution point. |
| **CH-410-T2** | **Open** | Six plays are reported on the predecessor contract snapshot `b6344cf`, and no play had yet run with Childhood clause 9. This does not establish current Childhood play coverage. |
| **CH-410-S1** | **Simplification** | The repeated “28 contracts/44 inherited contracts/234 tests” prose can be replaced by one reproducible table that names the exact input, generated artifact, command, and output hash. Keep the concise `not-yet-true` boundary and move the historical workflow narrative to the audit report. Clarify “no contract of advertising” as “no Childhood contract monetizes advertising; external sites may display advertising,” avoiding a possible surface tension with Principle 11. |

## Three-source assessment

### Paper, definitions, and consistency

I read the manuscript sections and contract files at Children `681a923...`. The nine Childhood clauses are described as seven inherited acts plus two own acts, followed by the 20 new contracts. The formal-English and Logic-pragmas claims are stated consistently with the contract files. The paper explicitly says which app, phone, consultation, and proof claims are not yet true; I therefore do not convert those listed limitations into findings. The three wording corrections in 8258236765 remain deferred to the next paper commit.

The accepted result is paper-level consistency, not a proof that the stated safety properties hold. The SGLP manuscript and Calculus source were read at the exact pins above; they provide the inherited semantics and paper context but do not add a current Childhood-specific formalisation.

### Lean-Grassroots

The exact Lean tree contains `Children.lean`, `Contracts.lean`, and the Carers files, but their headers identify older Children/SGLP source commits. The proved predicates are computationally decided for the older Children and Child-Browsing contracts. No theorem family covers the current Childhood contract’s nine clauses, the 20 new contracts, or the app/compiler correspondence. The cited 248 statement result is therefore an attributed project check, not independent formal coverage of the current paper.

### GLP implementation

The exact GLP source includes digital Childhood generated assets and an old `programs/cssn/Children.txt` whose header pins source `0e081a4`. The generated sphere term is not enough to establish source fidelity, compiler inputs, or runtime behavior at Children `681a923`. I inspected the compiler/build scripts and relevant generated assets but did not run the app or the two project commands. The prior partial comment 8258508196’s finite JavaScript checks are preserved as Udi’s attributed evidence; they are not treated as independent execution of GLP, Lean, or phones.

## Conclusion

**Accept PR410 at paper level, with explicit open boundaries.** The exact manuscript/contract revision is coherent, and the three author-listed wording changes remain deferred rather than raised. The independent review does not close the two points carried from PR399/401: (1) the contract/app tests were not executed by me and remain attributed, and (2) Lean does not formalise current Childhood beyond the older Children/Child-Browsing scope and stale-pinned Carers clause 3. The exact GLP app provenance from Children `681a923` also remains open.

Full report: separate Audit PR for this review.
