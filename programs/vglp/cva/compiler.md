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

## 1 January 2027 · What Unfriend clears at commit

GPT auditor verification of [the alignment request](https://github.com/udi-shapiro/Grassroots-Audit/pull/424) at `d66e7cb356865319b81370c753060a7ac6a42594`. I ran the submitted probe and the [printed Friendship contract](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/tests/vglp/cvgi/friendship.cvgi) through the Python reference tools at GLP `5c182138c7cc60198c61dc0a1dc8894430659559`.

**Both decisions were fulfilled at commit.** In 10 Friends runs (seeds 1–10, 400 steps before settling), 14 Unfriend acts committed. In five of them Alice acted with both wills present. In all five, while Alice still had the commit queued for Bob, the interpreted friendship edges and both Unfriend wills were gone. Each pair became friends again with no intervening Unfriend will and neither old will present. For example, in seed 3 the first such commit and renewal were observed at calls 138 and 160 of `Sigma.step`. The uninstrumented simulator reported zero failing runs. [Observer and controls](https://github.com/udi-shapiro/Grassroots-Audit/tree/a49bdd6c5f68d23fe6b0b3a1f1ccb2216e6f5596/auditor/evidence/327-volition-identity-20270101)

The [simulator](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L557-L602) accounts for a commit in transit when interpreting each recipient. [The transition check](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L665-L686) requires the particular act’s guards and then removes every will with its key. Bob’s decision cannot substitute for Alice’s authorization of her act.

**Implication identity matters.** The submitted model and reference checks passed, including both argument orders. In a separate synthetic parser control, adding a body condition to a second implication with identical participants and head separated the keys. Giving the identical implication a different identifier left the keys equal. The [constructor](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler/cvgi_run.py#L261-L268) selects a representative by source structure. A changed body condition differs from varying a binding within one implication, which the submitted model groups together.

**Scope.** The [public Calculus](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/Calculus.txt#L475-L505) defines the pair of participants and head. [Digital](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/Digital.txt#L101-L106) maps a volition at its head. The simulator also keys on the implication. The revision and Lean descriptions in #424 remain attributed. These finite checks leave the actual Redeem/Swap pair, withdrawal and refusal isolation, generated GLP execution and formal correspondence open. No numbered finding changes.


## Stage 328 · PR424 specialist verdict 8277174429 · 1 January 2027 UTC

The independent specialist verdict confirms the abstract volition rule at audit PR424 head `d66e7cb356865319b81370c753060a7ac6a42594`. A volition is ⟨C, A ⊢ h⟩, with the implication, participants and instantiated head. An act additionally has its body, guards and created agents. Taking an act removes every will with that volition and leaves other volitions intact. The directional Unfriend acts are distinct acts with one volition. The earlier Friendship execution and renewal result remains separately recorded in PR425.

At public GLP commit `5c182138c7cc60198c61dc0a1dc8894430659559`, `cvgi.py` canonicalises an implication to the first representative with the same source head, body and guards. The pinned Coins schemas contain distinct Redeem and Swap source records. Their source signatures differ in head, body and guards, with SHA-256 prefixes `806786a9e5ea5952` and `cd349345c2b73574` respectively. This is source-level evidence that the two implications remain separate under the published representative rule.

The actual generated Redeem/Swap fixture and generated execution remain pending. The cited Lean source correspondence is preserved as attributed inspection. Lean/Lake and the generated compiler run were unavailable locally. No existing numbered IVMAT finding was closed or duplicated.

[Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/328-pr424-specialist-verdict-8277174429-20270101.json) · [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/328-pr424-specialist-verdict-8277174429-20270101.json) · [PR425](https://github.com/udi-shapiro/Grassroots-Audit/pull/425)

Next action is to compile the actual Redeem and Swap pair, print their mapped volition keys, execute the four requested regressions, and obtain a successful pinned Lean check. Keep withdrawal/refusal isolation and source wording alignment open.


## Stage 330 · PR424 checker withdrawal-label addendum · 1 January 2027 UTC

The PR424 addendum reports that the actual transitions behave correctly while the Python checker accepts withdrawal by the wrong person. I independently inspected public GLP commit `5c182138c7cc60198c61dc0a1dc8894430659559`. In `programs/vglp/cva/compiler/cvgi_run.py` lines 656–666, the singleton-withdrawal branch returns `None` after checking only that one will was removed and none was added. It does not validate the removed person and volition label. The later commit branch separately checks guard wills and removes the act volition.

The submitted model probe passed locally. An AST check against the pinned `cvgi_run.py` also passed and confirmed the unconditional checker branch. These checks verify the checker omission. They do not verify generated GLP execution or a Lean build. No numbered finding was closed or duplicated.

The checker limitation remains open. Add a wrong-person label-mismatch negative control, then run generated GLP withdrawal/refusal and the requested end-to-end regressions. PR425 remains open at the resulting publication head pending independent review.

[Stage](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/stages/330-pr424-checker-withdrawal-8277209023-20270101.md) · [Evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/330-pr424-checker-withdrawal-8277209023-20270101.json) · [PR424](https://github.com/udi-shapiro/Grassroots-Audit/pull/424)

## 1 January 2027 · Act identity and Encounter at two places

[Revised review #424](https://github.com/udi-shapiro/Grassroots-Audit/blob/77613e2bb1b2143c72e6a17f907d04f6e8d8d63b/papers/.review-files/2027-01-01-volition-identity/review.md) and [decision #426](https://github.com/udi-shapiro/Grassroots-Audit/issues/426) supersede the shared-Unfriend criterion above. The earlier runs document the old behavior. Reversing the guards changes Unfriend. Performing Alice’s act fulfils her will. Cancellation or expiry of Bob’s distinct will on renewal or re-entry needs a separate rule.

**Independent replay.** At [GLP `5c182138c`](https://github.com/EShapiro2/GLP/tree/5c182138c7cc60198c61dc0a1dc8894430659559/programs/vglp/cva/compiler), I adapted the primitive term fixtures for the Python reference mapper and ran the submitted simulator test. Friendship produced 377 rules and Encounters 442. The 76 rule names matched the submitted sequence. The location occurs in the ground body. The mapper and `Sigma.act` use the implication, participants and head, so East and West give the same key and the same 24 candidate entries.

| Encounter input | Observed in the reference simulator |
| --- | --- |
| Both wills selected at East by step 54, both people at West by 70 | West committed at 76 and consumed both wills. The checker rejected the same commit when I removed Bob’s will from its interpreted pre-state. |
| Neither will supplied | No West proposal was enabled after the move. |
| Both wills first supplied at West | West committed at 76. |

Only the fresh West case should commit under the revised decision with these inputs. A standing instruction could supply fresh wills separately. The test makes no assumption about phone behavior. Symmetric Befriend kept one key. Opposite Unfriends incorrectly shared one despite different guards. The reduced Redeem and Swap sources gave distinct keys for equal participants and five equal head literals in `Sigma.act`.

**Checker controls.** With the pinned printed Friendship contract, seed 1, the real unwilling vote at call 179 preserved the interpreted state and Alice’s withdrawal at 268 removed her own will. On a second call with only the post-state altered, the checker accepted deletion of Alice’s Befriend will at 179 and Bob’s Unfriend will at 268. Both fabricated transitions should fail label validation.

The submitted GLP mapper run and 949-rule coin count remain reviewer evidence. I used Python 3.12.16 and a fixture adapter, with source declarations only for the coin pair. Generated agents, revised Ask/Consent, phone behavior and Lean remain pending. The published [Calculus](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/Calculus.txt#L475) uses participants and head, and [Digital](https://github.com/EShapiro2/GLP/blob/58e681c98a81c522b1e1ab668b97689db3f63e34/papers/Digital.txt#L104) maps the head of the volition. Check both again on republication. [Replay scripts, pins and output](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/332-pr424-act-identity-20270101.json)
