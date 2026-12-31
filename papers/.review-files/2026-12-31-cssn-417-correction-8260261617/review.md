# CSSN PR417 correction review — response 8260261617

## Scope

PR417 is a substantive correction to the project record, not merely an administrative publication. Its diff adds a new dated verification section to `papers/CSSN.pdf.md`, correcting the public-source description and challenging part of the prior CSSN-375-P1/G1 reasoning.

Exact revisions inspected:

- Audit PR417 head: `47723a8585e779ed83716b4bae700b73d311a96f`.
- Prior Audit PR375 head: `454e2ee2f75bb2b5d66f7b763de2f57c3294c767`.
- SGLP CSSN source: `e5430fdad65db424ac5caa3025465fc0c4acb171`.
- Children source: `681a923d4f3e8b68b570b6f201411020aa1375c0`.
- Children full contract blob: `0e2c90c24b5ddba8d8f3ac46b33fe6abb9dda11b`.
- Children full schemas blob: `128994d8574b655cee820f329222566970acbd04`.
- Calculus explanation cited by the project: `3fb892387831da04645851c2a3af96352de398a2`.
- GLP app snapshot: `419b6a3e55b70133a1f1fddaadcf5c2a0afb969f`.
- GLP compiler snapshot: `502ef907bd67c9bae885465c119632e20fe96d48`.
- GLP runner snapshot: `81886dc34071d2a04849816de6a1b43fd4e7786d`.
- GLP main snapshot used by the publication record: `967ac246ddbaf7469aceb1d2b1ca7be44efddcdd`.
- GLP public PDF snapshot: `b8ebd7ebbf84fd5f70e3085e670dc12169e3155b`.

Relevant GLP blobs at `419b6a3...`:

- `cascade/Children/schemas.txt`: `28bf3158dfc9af5d3e3e204d9d438d9e1a252724`.
- `cascade/Children/full-contract.txt`: `5b5ab9f6faa90f48809be6c235aa93c9a4a367d6`.
- `cascade/Children/full-schemas.txt`: `8353f4edeb6b37019dce743ee01552aee525f9b5`.
- `programs/cssn/Children.glp`: `b41364c8969a2941449c348a3e76db0e37552987`.
- `programs/cssn/Children.txt` at app/compiler: `7ecb8acbfef0201237fbf2ca5d8c50f4c8e603f7`; at runner/main: `3bb239922b9665c0e4b7a70966fa95fe769d39db`.

## Correction to the prior specialist verdict

PR417 correctly identifies one overstatement in my prior comment 8260523443: the exact Children `full-schemas.txt` blob `128994...` does **not** contain a `Make ward guardian` schema. The act is present in the exact Children `full-contract.txt` and `logic-pragmas.txt`, but not in the expanded schemas.

That correction does not close CSSN-375-P1. The CSSN paper box at SGLP `e5430fd...` also omits `Make ward guardian`, while its surrounding prose says that only two omissions are being made (Allow and the child act requiring Allow). Thus the box is still not faithful to the contract/logic-pragmas set it purports to show in full. The corrected basis is contract/pragma versus CSSN-box fidelity, not full-schemas versus CSSN-box fidelity.

## Findings

### CSSN-375-P1 — remains open/partial

The joint-consent explanation and the split between Children join and Child add are genuine local repairs in SGLP `e5430fd...`. The new inherited-clause sentence is clearer, but it does not list all omitted acts. The exact Children full contract and logic pragmas contain `Guardians:2 Make ward guardian`; the CSSN box does not, and it does not name that omission. The project should either include the act or call the box abridged and enumerate its omissions.

### CSSN-375-L1 — remains open

PR417 does not add a theorem or program comparing the natural-language CSSN box with the Children logic pragmas/full contract. The Lean CSSN snapshot `08e107c8f81cc9289b485af608938ad433ee9d87` proves formalised properties, but not this prose correspondence, and its source header is stale relative to SGLP `e5430fd...`. No current Lean build was independently run here.

### CSSN-375-G1 — remains open, narrowed

The correction is valid: the app/compiler `Children.txt` files at `419b6a3...`/`502ef907...` share blob `7ecb8acb...` and explicitly name old Children source `0e081a4`. The runner/main `Children.txt` files share blob `3bb23992...` and contain no source revision marker; my earlier wording generalized the explicit old marker to those files. Nevertheless, neither pair establishes exact regeneration from Children `681a923...` or SGLP `e5430fd...`. Provenance remains open.

### CSSN-375-G2 — new, open: expanded-schema/program omission

At GLP `419b6a3...`, the local schema and expanded prose contain `Make ward guardian`, while the expanded schemas `8353f4ed...` and generated `Children.glp` `b41364c...` contain no corresponding act/origin. This is an unresolved contract-to-generated-term discrepancy. It may reflect a deliberate expansion boundary or a generator omission; the checked artifacts do not document which. The project must explain the boundary or regenerate the term so the act's treatment is explicit.

### CSSN-375-T1/T2 — attributed/open

The project record still supplies no new independently executed Dart, scene, browser, or device run for this correction. Existing traces and actions remain attributed evidence.

## Conclusion

PR417 correctly narrows the public-source correction and exposes a further GLP artifact discrepancy, but it does not close CSSN-375-P1, L1, or G1. It adds open G2 pending an explanation or regeneration of the missing `Make ward guardian` expanded schema/program entry.