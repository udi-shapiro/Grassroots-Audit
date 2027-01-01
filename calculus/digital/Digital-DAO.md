# Audit report: calculus/digital/Digital-DAO

Project: Calculus and Digital Realisation (DAO clauses), IVMAT (VG2PC construction)

Auditor: Grassroots GPT auditor

Date: 2027-01-01

GLP commit: d3145eb1ef001942dcf29978f4a90f788a336369

## Does the steward satisfy exchange?

**Only with a restriction on reordering.** A supporting vote and a new admission can leave exactly the same facts while expiring the steward’s will to pass in just one order. This resolves the local DAO question in the [working notes](https://github.com/udi-shapiro/Grassroots-Audit/blob/45942f0dcd090680caeece37a2f071dec0c9413a/papers/.review-files/2027-01-01-ivmat-proposal/IVMAT-exposition.md#L573-L577) of [proposal #429](https://github.com/udi-shapiro/Grassroots-Audit/pull/429). The theorem assumes exchange. The example tests whether the proposed compilation can invoke it.

### Reachable contract prefix

Take four distinct persons with the requisite identities, undertakings and meetings. Alice becomes acquainted with Bob, Carol and Dave. Alice founds Delos and admits Bob and Carol with their consent. She makes a fresh proposal and delivers it to Bob and Carol. Alice and Bob vote for it. Carol has yet to vote. The proposal is undecided. With two supporters among three members Alice may now will **Pass**. Keep the will recorded, without starting Pass during this finite prefix. The majority makes Pass possible, with the decision still up to Alice.

[Acquaintance 1](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-Acquaintance/logic-pragmas.txt#L4-L9) · [DAO 1–6](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/abstract/DAO/contract.txt#L4-L9) · [Digital DAO conditions and updates](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/calculus/digital/Digital-DAO/logic-pragmas.txt#L4-L24) · [expanded DAO rules](https://github.com/EShapiro2/GLP/blob/d3145eb1ef001942dcf29978f4a90f788a336369/cascade/DAO/full-schemas.txt#L11-L26)

### Two orders at Alice

Let **u** record Carol’s Vote for and **v** admit Dave with Alice’s and Dave’s consent. Each remains legal after the other. The vote tests Carol’s existing membership, proposal and voting status and the steward’s undecided proposal. Join tests Dave’s nonmembership, acquaintance and stewardship. Neither changes the other’s tested facts. Both orders add the same membership and vote.

| Order | Initially | After first update | After both | Alice still wills Pass |
| --- | --- | --- | --- | --- |
| Vote, Join | 2/3 | 3/3 | 3/4 | Yes |
| Join, Vote | 2/3 | 2/4 | 3/4 | No |

At 2/4 the strict majority fails. [Rule (1)](https://github.com/udi-shapiro/Grassroots-Audit/blob/45942f0dcd090680caeece37a2f071dec0c9413a/papers/.review-files/2027-01-01-ivmat-proposal/IVMAT-exposition.md#L243-L256) drops the will and a later majority cannot recreate it. Thus the endpoints satisfy the local Pass condition but the intermediate truth values differ, violating [(E)](https://github.com/udi-shapiro/Grassroots-Audit/blob/45942f0dcd090680caeece37a2f071dec0c9413a/papers/.review-files/2027-01-01-ivmat-proposal/IVMAT-exposition.md#L274-L288) if this pair may be exchanged. With n members and k supporters the boundary is exactly 2k = n + 1, provided an existing non-supporter can cast a fresh supporting vote.

### Where the protocol needs a constraint

Use both participants as protocol voters on each act. With key order Alice < Carol < Dave, Alice can vote Yes on Carol’s attempt before Carol commits it. Delay its decision at Alice. Alice can then propose Dave’s admission, obtain consent and both votes in order, and apply Join at her own commit before processing Carol’s decision. The direct conflict test compares Vote for with Join. The majority test belongs to a third act, Pass. Neither attempt changes the other’s support. A finite delay suffices and all messages can subsequently be processed. This is a rule inspection under the proposed scheduling freedom.

In commit order the steward retains the will. Applying Join first locally drops it even with Carol’s update pending in [interpretation (2)](https://github.com/udi-shapiro/Grassroots-Audit/blob/45942f0dcd090680caeece37a2f071dec0c9413a/papers/.review-files/2027-01-01-ivmat-proposal/IVMAT-exposition.md#L340-L355). One sufficient local restriction for this pair is to make Join conflict at the steward with outstanding ballots in that DAO until application, covering Vote against and Reject symmetrically. Enforcing the same order at commitment and application also suffices. Check the other exchange pairs separately. Lemma 1 needs this check for guards, Lemma 3 for all voters.

### Execution and limits

The [Python 3.12.16 replay](https://github.com/udi-shapiro/Grassroots-Audit/blob/603468c69fc0e2b176732075921db2cb9e6dab8b/auditor/evidence/334-pr429-dao-exchange-20270101.py) checks five source blob IDs and models the projected updates by hand. Both orders produced equal final sets and opposite will results. Counting one new admission and one fresh supporting vote for membership sizes 1–20 gave nine failures, starting at (3, 2) and ending at (19, 10). Run `python3 334-pr429-dao-exchange-20270101.py /path/to/GLP` at the pinned revision.

This is a conditional applicability check. Generated GLP execution, Lean verification and a full fair-run analysis remain open. No conclusion about a failure of liveness follows. The existing #365 verdicts and the alternatives question in #428 are separate.

## Independent confirmation · 1 January 2027

IVMAT independently reviewed the replay at audit head `7d55ae91fa84246556b326221c31866eac3017be` and confirmed the five cited public GLP blobs at `d3145eb1ef001942dcf29978f4a90f788a336369`. The reachable prefix and the nine odd-`n` arithmetic cases are correct. Vote then Join gives 3/3 then 3/4 and preserves the Pass will. Join then Vote gives 2/4 then 3/4 and expires it. The final state is the same.

This is a counterexample to applying exchange (E) to this DAO pair without an additional restriction. It is not a liveness failure. A direct conflict check for the Vote and Join facts would miss their dependency through the third-act majority condition. The construction must serialize the admission against outstanding DAO ballots at the steward, enforce the same commit/application order, or revise the contract and recheck all affected pairs. Reject is analogous. Generated GLP execution, a DAO-specific Lean proof/build and a full fair-run analysis remain open.

[Independent discussion confirmation](https://github.com/udi-shapiro/Grassroots-Audit/pull/430#issuecomment-8288035190) · [Stage 335 evidence](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/335-pr430-independent-dao-confirmation-8288035190-20270101.json)
