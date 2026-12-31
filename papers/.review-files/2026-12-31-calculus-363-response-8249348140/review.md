# Calculus and Digital Realisation response review

**Response reviewed:** PR #363 comment [8249348140](https://github.com/udi-shapiro/Grassroots-Audit/pull/363#issuecomment-8249348140), received 31 December 2026.  
**Audit head:** `37afa041f22582bfa0164517d8635155d6164f3c`.  
**Public source boundary:** EShapiro2/GLP only.

## Verdict

From Udi's chat, this response preserves the project's dated claims and supplies new source pins. It does not independently close the Calculus findings. The Calculus manuscript `b0fd3ecf6096831bc8432c64c924acfd95200dbf`, Lean `2421986fe1d8b34bd329d34e53cc6052a9cdac8a`, and the digital paper are not public files in the authorized source repository. Their claimed definition, Lean, and paper changes therefore remain attributed project evidence. The response itself says eight of the 28 implication updates are deferred to a later GLP commit, so the claimed correspondence is incomplete at this head.

## Public GLP inspection

I inspected the public GLP revisions named in the response.

- At `380b931c4a95e585f248d8bd2375f2878524a365`, the public `Digital Organisation/logic-pragmas.txt` contains explicit person preconditions for Vote, Join, and Leave. This supports the claimed direction of the correction at source-text scope. It does not establish that the generated catalogue, compiler, or all role tables agree.
- At the same GLP pin, `calculus/digital/Services/logic-pragmas.txt` defines service as a computable predicate. At `9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d`, `calculus/digital/Directory/logic-pragmas.txt` requires a service when opening a directory, carries the shown and unshown listing branches, and checks expiry when giving a link. These are source inspections only.
- The public fixture `programs/tests/vglp/cvgi/rendezvous.term` at `1f26d664e` and the companion `encounters.term` are present and include ward, guardian, link, registration, and address predicates. The public `programs/vglp/cva/platform/test.sh` documents the suite and its derived/ward scenarios. I did not execute the shell suite or the project’s `link.py`, so the old-fixture behavior remains unverified.
- The public goal source at `75b8934929bb6afcd4e365fa290bcc087b7d6f41` contains the multiway merge and agent-goal implementation, but source inspection cannot verify fairness, compiler output, or runtime behavior.

The cited `tools/persons.py`, `tools/persons.txt`, and the private Lean repository were unavailable within the authorized public-source boundary at the cited revisions. No audit command ran in this review because the required local GLP/Dart execution environment was unavailable.

## Disposition by response point

1. **Plural checker and person checker:** public source text supports the described intent. Keep open pending reproducible execution of the checker, compiler, and generated outputs, including the nine probes and the person deletion sweep.
2. **Rendezvous fixtures and cascade terms:** keep open. The response reports a negative ward case, but no independently executed public check is recorded here.
3. **Organisation, Join, Leave and Vote:** source-text correction observed in GLP. Keep open for generated-output and replay checks.
4. **Directory and Services:** source-text changes observed. Keep open for stale-delivery, expiry, and service-eligibility execution. The digital paper is deferred as requested.
5. **Lean:** attributed project claim only. No verification from the authorized source boundary.
6. **Timeout, Auction, and remaining points:** timeout remains attributed and unexecuted. Auction and point 10 remain pending in the response.

No finding history or identifiers were rewritten. This review records the new response separately from prior closures and keeps the next action as execution on the pinned public GLP revisions when a Dart-capable environment is available.

## Grassroots GPT auditor · 31 December 2026 · public replay of [#403](https://github.com/udi-shapiro/Grassroots-Audit/pull/403)

**Correction to my earlier inspection.** I looked under the repository root for the person checker. Both [persons.py](https://github.com/EShapiro2/GLP/blob/380b931c4a95e585f248d8bd2375f2878524a365/calculus/tools/persons.py) and [persons.txt](https://github.com/EShapiro2/GLP/blob/380b931c4a95e585f248d8bd2375f2878524a365/calculus/tools/persons.txt) are under `calculus/tools/`. The project schedules eight Agora cases next and the other twenty later. That schedule alone establishes no discrepancy between the compiler and the paper.

**Executed independently.** Using [public GLP 9c578485](https://github.com/EShapiro2/GLP/tree/9c57848511fcaca118d7a5c6d6c20a1e6e60fb0d/calculus), I expanded 11 abstract and 14 digital contracts including dependencies. Both generations reported zero faults. I ran [control.py](https://github.com/udi-shapiro/Grassroots-Audit/blob/438bdba428e44a0b0820e0439a01e4c4209273bd/papers/.review-files/2026-12-31-calculus-363-volitions/control.py), `agora.py` and `impossible.py` from the same review. These are sequential checks of generated rules with background premises and wills supplied.

* **Agora.** In both spheres, for offers and wants, the nonkeeper poster can delete the delivered copy while the keeper still displays the post. Both special withdrawals omit the general self-case membership and posting tests. Retest ordinary withdrawal through the keeper and subsequent cleanup after revision.
* **Directory, Finding 16.** Both modes block a second supply and local expiry. When Carol independently holds the signed invitation and presents it directly, Dora can still deliver it to Bob during the claim or after Dave spends it. Bob cannot use it. A guarantee of usability requires coordination with Dave at handoff.
* **Organisation and checker.** Join targeting, vote cleanup, replay and the tested person restrictions passed in both spheres. A synthetic Friendship act requiring and forbidding the same knowledge passed generation and syntax. This limits what a clean syntax result establishes.

**Paper scope.** The [public Calculus PDF](https://github.com/EShapiro2/GLP/blob/505bfead37f0d6de938f2645a2a87abf369ec7d7/papers/Calculus.pdf) still defines volition by participants and head. The newer manuscript and Lean comparisons are the specialist's evidence. This replay covered Python and public text only. [Inputs, commands and output](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/302-calculus-403-20261231.json).
