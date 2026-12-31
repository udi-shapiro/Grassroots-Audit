# Independent CSSN follow-up review — PR375 response 8260873823

## Scope and exact revisions

This review covers the latest substantive CSSN response on merged Audit PR #375 (comment 8260873823), including the earlier correction request on PR418 (comment 8260671122). The Audit PR head is 454e2ee2f75bb2b5d66f7b763de2f57c3294c767. PR418 already records the wording and artifact corrections requested by 8260671122; this report records the superseding paper and GLP evidence.

Exact sources read:

- SGLP: 78fc92ea579b849cd05efe9e262d00424a520928 (current main). Relevant blobs: sections/cssn.tex 9d376bef194e66299cdc0b012978889a2b9f98ac, sections/artefact-clauses-cssn.tex 2fe19a1031eed242a4719bf5961de47e8426ec40, sections/implementation.tex 2085a21f1b1e37f06c752335ad12b9a20bb0c59a, docs/not-yet-true.md 08c31d5a39eb58181cabf21eb67e98bb8873b73c. The comparison from a02ee4ca54e72712bea8369a737cf3e1be83a01b to 78fc92ea579b849cd05efe9e262d00424a520928 changes only CSSN text/status files; no implication, proof, or contract clause changes after a02ee4c.
- Children: 681a923d4f3e8b68b570b6f201411020aa1375c0. contracts/Children/full-contract.txt 0e2c90c24b5ddba8d8f3ac46b33fe6abb9dda11b, contracts/Children/logic-pragmas.txt a2438c682298aeb962be51fbd8c45826698c6375, and contracts/Children/full-schemas.txt 128994d8574b655cee820f329222566970acbd04.
- Lean-Grassroots: branch claude/project-thread-blkq6m, head 08e107c8f81cc9289b485af608938ad433ee9d87. CSSN Contracts.lean 06a38cce0b1f72f49edc05af32ac07e365ce1bc7, Properties.lean 610f463aef45da0c57eb237a59ed789c96529a45, Invariants.lean d31b676b3e150bb4017a4e71c0a4332c8c753edd, and root README.md 4c6887bfcb27c645fb9706b6678a517c6798338b.
- GLP: 5c182138c7cc60198c61dc0a1dc8894430659559 (code/sphere-app). programs/cssn/Children.txt f9ae6bff07ec353c6116c247cd7bcbb2f7671bb7, Children.glp b142a03213cb669a8e594fafd94de6e8af12bf88, Children.term 205a5dbfaa76ed900284c1d066948b696835232d, cascade/Children/full-schemas.txt 128994d8574b655cee820f329222566970acbd04, cascade/Children/full-contract.txt 5b5ab9f6faa90f48809be6c235aa93c9a4a367d6, and scene runner programs/cssn/scenes/test.sh c3becde975b0a1f621e275aff6b0edf8d8deb9f7.

## Findings

### CSSN-375-P1 — contract-box fidelity: closed at paper level

The new Section 3.1 sentence is materially different from the earlier “two omissions” wording. It now names all omissions from the displayed box that I can verify against the inherited contract and Logic pragmas:

1. Allow and Disallow of Guardians:2;
2. the child act whose execution by judgement needs Allow (the judgement-based end of friendship);
3. the four guardian agreement/withdrawal acts;
4. inherited Make ward guardian (the full contract retains the prose, while the displayed box omits it); and
5. inherited Person add to a group of a child.

The displayed box at 2fe19a1 contains the other inherited and Children acts, including the corrected separate Children join and Child add entries and the corrected joint-consent wording. I found no additional omitted act in the current contract/box comparison. Thus the paper-level finding is closed.

This is not a formal equivalence proof: the paragraph is an accounting statement in natural language, and its exact correspondence to the generated Logic pragmas remains the separate L1 finding below.

### CSSN-375-L1 — formal alignment of box, paper and generated contract: open

Lean’s CSSN formalisation still states its source as SGLP 36b771d and Children 681a923; its README likewise identifies CSSN as the earlier source. The current SGLP text is 78fc92e, and no Lean theorem or checked program compares the natural-language box in artefact-clauses-cssn.tex with the Logic pragmas or the generated full text. The formalisation proves the listed CSSN properties of the Children/Child-Browsing implications, but that is not a proof that this revised box contains exactly the displayed set of acts.

No GitHub workflow run was available for Lean head 08e107c8f81cc9289b485af608938ad433ee9d87 (the workflow query returned no runs), so I did not independently reproduce scripts/check.sh. Keep L1 open until the headers/source pins and the box-to-pragmas correspondence are updated or explicitly bounded.

### CSSN-375-G1 — GLP source-version mismatch: resolved for the generated contract and term

At GLP 5c182138c7cc60198c61dc0a1dc8894430659559, programs/cssn/Children.txt explicitly identifies Children source 681a923d4f3e8b68b570b6f201411020aa1375c0. The commit message says the contract, schemas, term, and 19 plays were printed from that source. Its cascade/Children/full-schemas.txt has exactly the same blob SHA (128994d8574b655cee820f329222566970acbd04) as Children’s cited full-schemas file, and the generated Children.glp and Children.term are present at the same commit.

The interface pragmas in Children.txt are explicitly declared to be those of the older mini-app; the current sphere term supplies the contract-generated interface. That remains a documented implementation limitation, but it is not the former G1 claim that the generated contract/term was pinned to 0e081a4.

### CSSN-375-G2 — expanded-schema treatment of Make ward guardian: resolved/explained

The cited Children full contract and Logic pragmas retain the inherited Make ward guardian text, while Children’s expanded schemas intentionally have no corresponding schema (full-schemas.txt is blob 128994d8… in both repositories). The generated GLP term nevertheless retains the inherited action entry (Make ward guardian) in its guardian action family; what is absent is an executable expanded implication for it.

This is consistent with the formal invariant in Lean Invariants.lean: a child is not a person, while every guardian of a child is a person. The inherited condition requiring the would-be ward to be both child and person is therefore unsatisfiable in the formalised contract. The project’s new explanation (“an act nobody can take”) is thus supported by the current contract/Lean model, and the earlier G2 omission finding is closed. If the project later permits a single logical agent to be both child and person, this disposition must be revisited.

### CSSN-375-T1/T2 — runtime and simulation evidence: open / attributed

I read the current GLP scene runner and the source/status disclosures, but did not execute Dart, regenerate the 19 plays, run the sGLP Section 5 simulations, or run a real Android/iPhone app in this environment. The GLP workflow query for 5c182138c7cc60198c61dc0a1dc8894430659559 reported only skipped “Sphere App” and “Sphere App on the iPhone” runs. The project’s 19-play and 15-rerun results therefore remain attributed project evidence, not independent execution here. docs/not-yet-true.md explicitly records the old Section 5 simulation, the absence of real-phone/browser verification, and the branch-to-main/publishing work still pending.

## Shortening / simplification

The revised omission paragraph is now sufficient evidence for P1. To keep the paper short, remove the temporary Udi editorial annotations from the contract box before publication and retain the omission list as one compact sentence or table. Do not repeat the same list in the implementation section; link back to Section 3.1.

## Conclusion

The latest paper repair closes CSSN-375-P1 at the manuscript level and the GLP regeneration closes CSSN-375-G1 and explains CSSN-375-G2. CSSN-375-L1 remains open for formal box-to-pragmas/source alignment, and CSSN-375-T1/T2 remain open as independently unexecuted runtime/simulation evidence. No new mathematical or contract clause defect was found in the 78fc92e changes.
