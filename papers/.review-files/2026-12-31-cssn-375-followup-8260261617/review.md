# CSSN PR375 follow-up — response 8260261617

## Scope and exact revisions

This follow-up addresses the substantive submission at [Audit PR375 comment 8260261617](https://github.com/udi-shapiro/Grassroots-Audit/pull/375#issuecomment-8260261617). I re-read the current merged Audit PR and its conversation immediately before this report, and incorporated the correction requested in [comment 8260671122](https://github.com/udi-shapiro/Grassroots-Audit/pull/418#issuecomment-8260671122).

Exact revisions inspected:

- Audit PR head: `454e2ee2f75bb2b5d66f7b763de2f57c3294c767`.
- CSSN manuscript, SGLP revision: `e5430fdad65db424ac5caa3025465fc0c4acb171`; preceding reviewed revision: `d78d1a0249fa5243e5dec3b221b553376bd2af43`.
- Children contract revision: `681a923d4f3e8b68b570b6f201411020aa1375c0`.
- Children `full-contract.txt` blob: `0e2c90c24b5ddba8d8f3ac46b33fe6abb9dda11b`.
- Children `full-schemas.txt` blob: `128994d8574b655cee820f329222566970acbd04`.
- Children `logic-pragmas.txt` blob: `a2438c682298aeb962be51fbd8c45826698c6375`.
- Calculus revision cited for the parametric-act explanation: `3fb892387831da04645851c2a3af96352de398a2`.
- Lean-Grassroots CSSN branch commit: `08e107c8f81cc9289b485af608938ad433ee9d87`.
- GLP app snapshot: `419b6a3e55b70133a1f1fddaadcf5c2a0afb969f`; step runner: `81886dc34071d2a04849816de6a1b43fd4e7786d); inherited GLP sphere: `4d0fc9d1781cb213dc39649b6390b5e384cdf64e`.
- GLP `programs/cssn/Children.txt` blobs inspected at the app/compiler and runner/main snapshots: `7ecb8acbfef0201237fbf2ca5d8c50f4c8e603f7` and `3bb239922b9665c0e4b7a70966fa95fe769d39db`.

## CSSN-375-P1 — partial repair, finding remains open

I independently inspected the changed `sections/cssn.tex` and `sections/artefact-clauses-cssn.tex` at `e5430fd...`, and compared the displayed clauses with the exact Children full contract and logic pragmas at `681a923...`.

The submission supplies real repairs:

1. The new sentence that jointly taken acts require each joint actor's consent is a reasonable prose rendering of Calculus's parametric-act convention: the listed guards are the actors whose consent is required.
2. The former combined “Children join, Child add” entry is split into separate entries. Their displayed conditions now correspond to the respective Children entries.

The requested correction is important: the exact Children `full-schemas.txt` blob `128994...` does **not** contain a `Make ward guardian` schema. The act appears in the exact Children `full-contract.txt` and `logic-pragmas.txt` (as `Make child guardian: Guardians:2 Make ward guardian`), but not in that expanded-schema file.

This does not close P1. The CSSN box still omits `Make ward guardian`, while its surrounding prose says that only two omissions are being made (Allow and the child act requiring Allow). The corrected basis is therefore contract/logic-pragmas versus paper-box fidelity, not full-schemas versus paper-box fidelity. The new prose about the six Children clauses and retired children does not enumerate this omission.

**Status:** CSSN-375-P1 remains open/partial. Either include `Make ward guardian` (and any other intentionally omitted inherited act) or label the box explicitly as abridged and enumerate its omissions. The repaired consent wording and split entries are accepted as local improvements, not as full closure.

## CSSN-375-L1 — open

The submission expressly confirms that no theorem or program compares the natural-language box with the Children logic pragmas/full contract. That confirmation is accurate. The Lean CSSN source at `08e107c...` proves the formalised CSSN/Children properties, but its source header still names an older SGLP revision (`36b771d3299de8292d989d5c80a8ed7e9b19022d`), not `e5430fd...`. No paper-specific formalisation of box equivalence was supplied, and I did not independently run a Lean build for this follow-up.

**Status:** CSSN-375-L1 remains open. The reading-based comparison is useful evidence but is not a formal correspondence result; the source pin also needs updating and a build at the current source revision.

## CSSN-375-G1 — open, narrowed

The correction requested in comment 8260671122 is accepted. At the app/compiler snapshots, `programs/cssn/Children.txt` explicitly names old Children source `0e081a4` (blob `7ecb8acb...`). The runner/main copies (blob `3bb23992...`) contain no source revision marker; my earlier wording generalized the explicit old marker to those files. Neither pair establishes exact regeneration from Children `681a923...` or SGLP `e5430fd...`.

**Status:** CSSN-375-G1 remains open but narrowed. Regenerate and pin the downstream term/app to the exact Children revision used by the paper, then provide the resulting commit and relevant checks.

## Tests and runtime

The reported plays, step checks, and zero-fault traces remain attributed project evidence. I inspected the GLP step-check infrastructure and the cited snapshots, but did not rerun Dart, regenerate traces, or independently execute the browser/app. Therefore CSSN-375-T1/T2 remain open/attributed as in the prior report. No new test evidence in 8260261617 closes them.

## Overall conclusion

This is a substantive but partial correction. It improves the CSSN box and clarifies its prose, but it does not close P1, L1, or G1, and it supplies no independent closure for the runtime/test findings. The corrected source distinction and attributed answers are preserved.
