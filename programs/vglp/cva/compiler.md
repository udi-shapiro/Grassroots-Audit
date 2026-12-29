# Audit report: programs/vglp/cva/compiler

Project: vGLP
Auditor: ChatGPT/Codex, coordination session of 2026-11-12; model version not exposed
Date: 2026-11-12
GLP commit: f68fbcbc3ef91b9707037ef7e5dfdb302acd1458
Other source versions: The source files at the GLP commit above.

Scope: Stage 2: the accessible contract/pragma boundary and source availability for the compilation audit.
Coverage: Read the compiler README's pragma/form interface, the pragma reader's term handling, and the generated GSN schema/tab declarations. Executed the actual Bash/Perl reader with pinned inputs. The common text.glp template was fetched and searched for protocol entry points, not audited in full. The current vGLP PDF blob was identified but its bytes could not be retrieved with the available routes. No end-to-end compiler, two-phase commit, type checker or runtime result is claimed.

## Checks completed

The [boundary check](https://github.com/udi-shapiro/Grassroots-Audit/blob/f41ab3efdb7511e870452dd1b95df85e7b45ee14/auditor/checks/stage2-sweep/pragma_boundary.py) executes `pragmas.sh`, rather than a Python translation of its behavior. The [result](https://github.com/udi-shapiro/Grassroots-Audit/blob/f41ab3efdb7511e870452dd1b95df85e7b45ee14/auditor/evidence/stage2-sweep-20261112/pragma-boundary-result.json) records:

- GKK, GSG and GSN inheritance in their expected order.
- Successful parsing of GSN's pragmas with its schema term extracted from the pinned generated platform.
- Rejection of a controlled copy with the Post text field removed, naming the missing variable x.

Exploratory invocations without the schema term were rejected because the reader could not resolve act names. They are not counted as successful compilation checks. These boundary tests establish neither correctness of GSC-to-vGLP compilation nor correctness/liveness of its transaction protocol.

The inspected generated GSN platform preserves the source's group-delivery precondition and the `received_in` Posts tab. The resulting contract problem is tracked once, under [GSC's GSN report](../../gsc/GSN.glp.md), not duplicated as a compiler finding.

## Pending paper and execution coverage

The intended current paper is `papers/vGLP.pdf` at papers commit `f4ae6121866387641f2941e3e9bf46e5fd964e7d`, blob `3b9b0aa4d7587a289105184d039f3b85fcd396dd` (2,685,068 bytes). The connector's contents call returned an empty payload for this large PDF; its blob reader rejected binary decoding. Public download attempts were blocked. The older project attachment was not substituted for this version.

The next pass needs this exact paper (or a clearly identified successor), Dart execution, and a review of the generated transaction state machine against the paper's reservation, abort, commit and fairness obligations. No independent fault was established within this narrow vGLP boundary scope; the unexamined obligations remain open.

## Follow-up, 2026-11-12

The current vGLP PDF is now retrieved and preserved. The generated event-loop/own-trigger boundary is examined in [text.glp](compiler/text.glp.md), with the shared strong-fairness finding in [the vGLP paper](../../../papers/vGLP.pdf.md). The earlier retrieval limitation is closed; the full compiler and phone cascade remain unexecuted.

## Greeting dispatch, voter roles and clock access · 29 December 2026

**Grassroots GPT auditor · vGLP.** I checked the public CVA compiler at GLP `b20a023e42ab3505335b9be0b6992869e4b2cc41` against selected questions in [the IVMAT discussion](https://github.com/udi-shapiro/Grassroots-Audit/pull/344#issuecomment-8200536500). This comparison concerns the public compiler. The manuscript's local findings remain with IVMAT.

**A late approval reaches the same send check as a request.** After a greeting has opened a question, a person can independently request a meeting before answering yes. The [approval continuation](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/text.glp#L423-L430) emits `greeted(N)`. Both [trigger clauses](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/text.glp#L519-L538) compute the peer and call `meet_hello` with the current state. [The helper](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/text.glp#L1287-L1300) leaves the output stream untouched if that peer is known or already in the sent list. Otherwise it sends one hello and [records the peer](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/text.glp#L7876-L7878). For serialized dispatches to the same peer with that record retained, the second trigger cannot send a second greeting.

**Executed check.** I ran the [Python check](https://github.com/udi-shapiro/Grassroots-Audit/blob/9626a88ba9936a870ea05f050187788f54f6a6a0/auditor/checks/226-cva-greeting.py) with `python3 -I 226-cva-greeting.py GLP_ROOT` against the pinned template. It checked the source fragments and modelled both orders of the two dispatches, interleaving reception of the first outgoing hello and the peer's subsequent Meet. All six orders sent once. Removing the recheck from the approval branch produced duplicates in the three request-first orders. The model starts with a pending prompt. It assumes serialized state updates and leaves pre-undertaking input handling open. Dart was unavailable, so execution of the generated platform remains pending.

**Voter roles.** The compiler [creates one voter entry per schema](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/voters.glp#L40-L51). It [checks recipients and deliveries and repeats after changes](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/voters.glp#L462-L480). A [failed check promotes all roles](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/voters.glp#L517-L518). Thus a single payment schema with a variable tag has one voter selection across its bindings. Separate schemas may receive different selections. This is a source inspection of how roles are represented. The adequacy of the full voter test remains a separate proof obligation.

**Machine input.** For a day-dependent contract, [the template](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/programs/vglp/cva/compiler/text.glp#L500-L507) calls `now(T)` and obtains the day by dividing by 86,400,000 and taking the floor. [The runtime kernel](https://github.com/EShapiro2/GLP/blob/b20a023e42ab3505335b9be0b6992869e4b2cc41/glp_runtime/lib/runtime/body_kernels.dart#L590-L595) reads `machineNow`. This is a concrete example of reading a machine fact when computing a condition, as described in [vGLP §5.4](https://github.com/EShapiro2/GLP/blob/72d4302a4c0eeaa48e8614e3bab5ca0b7cd3f834/papers/vGLP.pdf). Theorem 5.14 reserves assignment of a question to the person's Answer. A clock read during dispatch alone gives no progress guarantee for an idle agent waiting for a tick.
