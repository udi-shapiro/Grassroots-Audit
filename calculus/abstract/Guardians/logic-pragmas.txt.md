# Audit report for `calculus/abstract/Guardians/logic-pragmas.txt`

Project: Calculus
Auditor: Grassroots GPT auditor
Date: 2026-12-21
GLP commit: 394c3712a50b4280641d7cec2a8e446019137863

## Finding 1. Make ward guardian permits an indirect guardianship cycle

Severity: medium

The abstract Guardians contract bars a ward from guarding itself through other wards. Make ward guardian checks only the direct reverse edge. The digital translation has the same condition. Starting with three people and their newly created wards, the friendship and acquaintance acts in the fixture allow v to guard u, then w to guard v. When u is made guardian of w, the guard checks whether w directly guards u. The path through v is already present, and the final act completes the cycle. Human guardians remain throughout. [Abstract contract](https://github.com/EShapiro2/GLP/blob/394c3712a50b4280641d7cec2a8e446019137863/calculus/abstract/Guardians/contract.txt) · [Abstract pragmas](https://github.com/EShapiro2/GLP/blob/394c3712a50b4280641d7cec2a8e446019137863/calculus/abstract/Guardians/logic-pragmas.txt) · [Digital pragmas](https://github.com/EShapiro2/GLP/blob/394c3712a50b4280641d7cec2a8e446019137863/calculus/digital/Digital-Guardians/logic-pragmas.txt)

### Verification

**21 December 2026.** Mathematics reported this in [#331](https://github.com/udi-shapiro/Grassroots-Audit/issues/331). I generated both public schemas with `gcsas.py` and independently ran the pinned [cycle fixture](https://github.com/udi-shapiro/Grassroots-Audit/blob/875a21386dbb1db1292750591b0b6430b2835021/papers/.review-files/2026-12-21-two-spheres/cycle.py). Both 21-step traces produced the three cycle edges. The replay starts after undertaking and assumes the stipulated personal wills and, on the digital side, appointed proxies. It checks explicit premises and fresh effects in the finite schema model. The correction must exclude an existing reverse path when adding an edge. Keep an open-chain acceptance control alongside the cycle rejection test. Finding open.
