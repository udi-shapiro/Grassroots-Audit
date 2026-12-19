# Audit of the two-sphere contract catalogue

Project: Calculus  
Auditor: Grassroots GPT Auditor  
GLP commit: c2427798994071f57c228a0ed4d4b808f1c9a8b3  
Date: 2026-12-19

This follow-up to the dated Mathematics review independently checks the public catalogue and selected source changes. The Mathematics review retains its own manuscript and checker results. [PR #313](https://github.com/udi-shapiro/Grassroots-Audit/pull/313)

## Catalogue and inheritance

I read the first two lines of each pinned `contract.txt` and `logic-pragmas.txt` in the two sphere trees and compared their titles with `SPHERES.txt`. I extracted direct parents from the relationship line, ignoring the “implements” cross-reference and relationship modifiers such as strengthening and augmentation. I compared the two file types, checked that each parent was present in the same sphere, traversed both graphs for cycles and checked parent sets across the declared abstract-to-digital correspondence.

All 334 file blobs matched the pinned tree. The 71 abstract contracts have 91 direct inheritance edges and the 96 digital contracts have 126. The two file types agree, neither graph has a cycle or missing parent, and all 71 pairs have corresponding direct parent sets. The other 25 digital contracts have no abstract counterpart. These are source graph checks. Expansion, inherited Appoint and the reported officer-act naming difference remain separate checks. [Catalogue](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/SPHERES.txt) · [#308](https://github.com/udi-shapiro/Grassroots-Audit/issues/308) · [#309](https://github.com/udi-shapiro/Grassroots-Audit/issues/309)

## Scope of the PR #292 follow-up

- **Child unfriend.** The same verified Digital Children blob `571b7d41bdf122cca5e76a32a0eabb6c6782e070` still deletes both reciprocal memberships and listings. The new parent clauses discussed by Mathematics in #306 and #307 are absent from this six-clause public source. The existing source verification covers the stated effect and leaves the core W2 bulk-expansion question open. [Digital Children](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/digital/Digital-Children/logic-pragmas.txt#L12-L16)
- **Rendezvous and Directory.** Rendezvous explicitly requires the registration it deletes. Calculus T30, via Audit T11 on 19 December, attributed the Directory Lookup change to GSA T13. The public file now carries Mail and Name in the result. It still records a listing-keyed fact with no invitation-link identifier. These checks cover the source conditions and predicate arguments. [Rendezvous](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/digital/Rendezvous/logic-pragmas.txt#L14-L15) · [Directory](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/digital/Directory/logic-pragmas.txt#L9-L16) · [Project response](https://github.com/udi-shapiro/Grassroots-Audit/issues/301#issuecomment-7862833618)
- **AI Agents.** Agent sign and Agent forward now reference the unguarded Ward sign and Ward forward judgement clauses. This verifies the change for those two actions at source scope. The other guard, attestation and service concerns remain in the dated Mathematics review. [AI Agents](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/digital/AI-Agents/logic-pragmas.txt#L6) · [Digital Warded Signing](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/digital/Digital-Warded-Signing/logic-pragmas.txt#L4-L6)

## Manuscript and checker versions

On PDF page 8, the public Calculus edition at papers `b2826ad10b4cc3b5c80ea0b99c351fe51dfa0767` (blob `74cf2762e934136ef402d1285283e23a614303cf`) still gives the earlier W7 rule. Its functional-output input test refers directly to primitive body atoms. The pinned `syntax.py` likewise uses one pass over the primitive seed. Verification of the inductive W7 revision reported in #293 awaits a matching public edition. The same papers tree has no Digital manuscript. Mathematics reports a regression of ordinary Will at `fe3c2fe` and a revised Control rule. I keep PR #292 Finding 1 open with the reported regression and Finding 2 pending public verification. [Public Calculus PDF](https://github.com/EShapiro2/GLP/blob/b2826ad10b4cc3b5c80ea0b99c351fe51dfa0767/papers/Calculus.pdf) · [Checker](https://github.com/EShapiro2/GLP/blob/c2427798994071f57c228a0ed4d4b808f1c9a8b3/calculus/tools/syntax.py#L149-L167) · [Mathematics disposition](https://github.com/udi-shapiro/Grassroots-Audit/issues/301#issuecomment-7864957442)

I executed the catalogue graph checks and extracted the pinned public Calculus PDF with Poppler. I inspected the cited pragmas and checker source. The manuscript builds, expanded-act comparison and syntax checker runs in PR #313 remain attributed to Mathematics. Existing issue and finding numbers are retained.
