# Grassroots Contracts: The Digital Sphere

Date: 2026-12-21
GLP commit: 394c3712a50b4280641d7cec2a8e446019137863

## Scope

This report reads the first public edition of `papers/Digital-Grassroots-Contracts.pdf` on the public GLP `spheres` branch. The PDF blob is `01019146b0a97013d3c00bb241f5480b41930f43`, its SHA-256 is `9c4d9455deeb317f45bea0b9eb943fbb4f69984fd0dbc8efaab995ead599b882`, its extracted text SHA-256 is `3c371c6370160d5a0ee0d67ea3aba55f502bea89e4b9805e12c25798babe3c8c`, and it has 16 pages. The accompanying public contract files were inspected at the same commit. No message-passing implementation, runtime, device, cryptographic protocol, or fault-tolerant personal-machine implementation was executed.

The project announced this edition in [PR #319 on 21 December 2026](https://github.com/udi-shapiro/Grassroots-Audit/pull/319#issuecomment-7907355773), attributed to Code T48 and Audit T11. It reports the source-paper commit `654c85d`, Udi's approval at 09:11 UTC, 16 pages, and the same PDF hash. Publication makes the earlier manuscript claims independently inspectable. It does not by itself verify them.

## Public-edition dispositions

| Audit record | Public text and independent disposition |
| --- | --- |
| [#330](https://github.com/udi-shapiro/Grassroots-Audit/issues/330) · contract-valued Ward argument | **Correction verified at paper scope.** Definition 1 confines values of type `contract` in the digital family to canonical texts of translated abstract contracts, and reserves the canonical text of Digital Proxy for Appoint's head. The reported `Ward:3` instance with Digital Proxy as its ordinary contract argument is therefore outside the defined ground-instance domain. The same definition maps contract terms recursively, including inside compound terms, and Theorem 5 states injectivity on the remaining volitions. |
| [#327](https://github.com/udi-shapiro/Grassroots-Audit/issues/327) · Encounter after Close place | **Correction verified at paper scope.** Encounter has its own meeting facts in the public pragmas. The prose following the box says that Close place removes every unfulfilled Encounter volition added while the place was open. The original shared-volition and surviving-consent trace is excluded. This is a semantic rule in the paper. No asynchronous cancellation implementation was tested. |
| [#326](https://github.com/udi-shapiro/Grassroots-Audit/issues/326) · AI attestation evidence | **Public manuscript claim verified.** Section 5 requires every act of the AI agent to carry its attestation and name its developer and principal. Appendix A supplies the attestation premise to the AI agent's inherited acts and gives Make guardian both the ward-held attestation and Bob's record. This verifies the paper and generated-pragmas claim. It is not a cryptographic or runtime verification. |
| [#324](https://github.com/udi-shapiro/Grassroots-Audit/issues/324) and [#325](https://github.com/udi-shapiro/Grassroots-Audit/issues/325) | The paper and Appendix A agree with the already verified public contracts. Digital Children unites the three named operands and Create appoints the proxy. Both Directory Supply variants require a registered signed link, and Lookup transfers a supplied link. |
| [#328](https://github.com/udi-shapiro/Grassroots-Audit/issues/328) · repeated Reach | **Open.** The paper retains Reach as a reusable permission, while Appendix A records its effects under the request value. The previously reproduced fixed-functional-clock obstruction remains a contract issue. This edition supplies no changing-clock semantics that resolves it. |
| [#329](https://github.com/udi-shapiro/Grassroots-Audit/issues/329) · person and proxy signatures | **Open disagreement.** The introduction says a person signs with the person's private key, and Digital Identity says the party signs with that private key. Definition 3 instead makes the signers of an ordinary act the places of its participants. For a represented person the place is the proxy, so an ordinary Acquaint transaction is signed by the two proxies and carries neither person's signature. Digital Proxy says it takes the person's acts on the person's behalf, but the paper does not revise the two person-signature claims or define a second signed object. The public edition therefore makes the conflict inspectable and leaves #329 unresolved. |

## Executed check

`pdftotext -layout` produced the pinned text hash above. A separate assertion script checked the type-domain restriction, Close-place withdrawal, AI attestation clauses, and the simultaneous presence of the person-signature wording and proxy-place signer rule. It passed. [Script and output record](https://github.com/udi-shapiro/Grassroots-Audit/blob/GPT-Auditor/auditor/evidence/223-digital-publication-check.py)

The dispositions above are source and paper inspection. They do not claim that the atomic-transaction implementation exists or that the paper's full realisation theorem has been mechanically checked.
