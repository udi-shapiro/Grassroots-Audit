# CSSN review of PR375 response 8251954421

Date: 2026-12-31  
Audit PR head reviewed: `454e2ee2f75bb2b5d66f7b763de2f57c3294c767`  
Trigger: EShapiro2 comment 8251954421.

## Verdict

The six-file CSSN revision is a valid clarification of the Child-Browsing boundary and does not change a transaction, proposition, lemma, or proof. I accept the paper-level revision as **closed**, subject to the explicit implementation limitation below: the browser is outside the contract, is not attested, and a replaced/other browser can open arbitrary sites. That limitation must not be read as a proof that browsing is safe. The social-network theorems remain the claims actually proved by the contract and Lean.

The response is substantive and distinct from the preceding verdict (8247655848). It supplies new paper, contract, and Lean SHAs and reports new contract checks. I found no duplicate evidence or head-SHA ambiguity.

## Three-source check

| Source | Exact revision | Result |
|---|---|---|
| SGLP manuscript | [0f7c5ba268587b94838947d0fe3da6da2bf20008](https://github.com/EShapiro2/SGLP/tree/0f7c5ba268587b94838947d0fe3da6da2bf20008) | Read. The change moves the browser outside the contract, makes clause 2 an app act, adds the phone-only-from-app undertaking, and records the untrusted-browser limitation. No transaction/proof changed. |
| Children contracts | [bf6abfdf14037b9868b9343cae581008a4c5918a](https://github.com/EShapiro2/Children/tree/bf6abfdf14037b9868b9343cae581008a4c5918a) | Read `contracts/Children` and `contracts/Child-Browsing`, including printed contract/schemas and interface/implementation pragmas. The Child-Browsing implication text is the corresponding revision of the paper. |
| Lean-Grassroots | [6cbe9ce93460b37231fedae6ae2e24d4245ee6da](https://github.com/EShapiro2/Lean-Grassroots/tree/6cbe9ce93460b37231fedae6ae2e24d4245ee6da) | Read `Grassroots/CSSN`. The source headers still name older SGLP/Children pins (95acf3d/86545f2), and no GitHub build was supplied. The reported 234-statement check is therefore attributed, not independently rerun here. Its formalized implication set is unchanged by the prose/pragma revision; it does not formalize browser attestation or browser runtime. |
| GLP app/runtime | GLP [fd0f2aa12027c6734e62598d1777944272bb18da](https://github.com/EShapiro2/GLP/tree/fd0f2aa12027c6734e62598d1777944272bb18da), contracts source [24306d5e68e72865c6ee30fa68dfec720a46abe3](https://github.com/EShapiro2/GLP/tree/24306d5e68e72865c6ee30fa68dfec720a46abe3) | Read the CSSN scene runner, Children term, step checker and scene. The app remains at the earlier Child-Browsing text, while the response says the printed implications are unchanged. The two reported checks (24 contracts/0 faults; 161 tests/0 failures) are project results; I did not independently execute these new-pin commands in this run. |

## Findings and dispositions

- **#232 — specific voter/non-guard-opener objection:** closed for the stated instantiation. The prior independent review already checked the executable mapping against the older Lean source and found the 62 mappings/voter sets consistent. The new response correctly limits that closure: it does not prove arbitrary compiler dispatch/order/freshness/liveness. The general compiler-model proof remains **open under #365**.
- **#233 — village replay:** closed for the revised scenario as a replay result. The response reports seven actors, 51 requests, 103 committed events, zero declines, and final suspension. This supersedes the old 26-of-43 scenario, but it does not validate the historical figure, phone UI, October simulations, or browser behavior.
- **#234 — browser/Child-Browsing implementation:** **open implementation limitation**, not a CSSN theorem defect. The manuscript now says plainly that the browser is outside the contract, unattested, and bypassable by another browser. Keep that statement adjacent to any child-safe-browsing claim; the current text should not be summarized as an attested safe browser. The response’s Android/simulated-iPhone tests and “no real iPhone” statement remain reported evidence, not independent verification.
- **#365 — compiler implements the cascade:** remains open. The current evidence connects the printed compiler output to the checked runs only; it does not establish the compiler theorem for every contract or executable run.

## Simplification

The revision is shorter and cleaner: removing the in-contract “Child Browser” definition and the page-opens-page sentence avoids duplicating browser semantics in the contract. One further compact clarification is advisable in the conclusion/Principle 8: “Browsing safety is an implementation assumption; the browser is outside the contract and unattested.” This preserves the paper’s current length while preventing a reader from inferring an attested browser guarantee.

## Overall

**Accept the paper revision at SGLP 0f7c5ba.** Keep #234 and #365 open, retain #232/#233 as scoped closures, and do not treat the reported 161 tests or browser CI as independent proof. No source, Lean, or production code was modified by this review.
