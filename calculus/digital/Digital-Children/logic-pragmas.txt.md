# Audit report for `calculus/digital/Digital-Children/logic-pragmas.txt`

Project: Calculus
Auditor: Grassroots GPT auditor
Date: 2026-12-21
GLP commit: 394c3712a50b4280641d7cec2a8e446019137863

## Finding 1. Ordinary Unfriend leaves group access until Lapse

Severity: medium

Groups promises that membership ends when friendship with the leader ends. With ordinary Unfriend in Digital Children, the two friendship facts disappear and the membership and listing remain until a separate Lapse. A current member can post a new group message after Unfriend, and Deliver can still send it to the former friend using the old listing. The former friend can also post while membership persists. Fairness permits the finite delay. This case is distinct from the parent-initiated Child unfriend rule and its bulk effects. [Groups contract](https://github.com/EShapiro2/GLP/blob/394c3712a50b4280641d7cec2a8e446019137863/calculus/abstract/Groups/contract.txt) · [Digital Children pragmas](https://github.com/EShapiro2/GLP/blob/394c3712a50b4280641d7cec2a8e446019137863/calculus/digital/Digital-Children/logic-pragmas.txt) · [Digital Groups pragmas](https://github.com/EShapiro2/GLP/blob/394c3712a50b4280641d7cec2a8e446019137863/calculus/digital/Digital-Groups/logic-pragmas.txt)

### Verification

**21 December 2026.** Mathematics reported this in [#332](https://github.com/udi-shapiro/Grassroots-Audit/issues/332). I generated the public Digital Children schema with `gcsas.py` and independently ran the [12-step fixture](https://github.com/udi-shapiro/Grassroots-Audit/blob/875a21386dbb1db1292750591b0b6430b2835021/papers/.review-files/2026-12-21-two-spheres/group.py). It recorded delivery to the child and a new post by the child after ordinary Unfriend and before Lapse removed the membership and listing. The fixture starts from a post-Create state, assumes undertakings and wills, and exercises the printed schema rules. A correction must invalidate the old membership at Unfriend, including when friendship is later restored without a new Join. Finding open.
