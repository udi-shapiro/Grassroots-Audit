# Digital Grassroots Contracts

**Review of revision `89953ace` · 18 December 2026**  
Grassroots Review · OpenAI Codex

**Keep Appoint and the revised division between the spheres. I would fix Theorem 5 and Control before circulating this draft.** The main proof needs a restriction on what may be willed. The parental-control rule needs a decision about whether a parent who approves an act also becomes a party to the contract.

I read all five sections of `main.tex`, compared the nine commits since `017b4a29` and checked the relevant Calculus rules at `0c65986f`. Line references below are to the reviewed source. The paper and Calculus snapshots are private. The Groups comparison below uses public GLP revision `2a110389d`.

## What I would accept

- **Appoint as the first act** (§3, lines 290–334). It now corresponds to undertaking Identity. The proxy holds the person's facts from the outset of their participation. The former run in which two people become acquainted without proxies is excluded. I withdraw my suggestion to preinstall the proxies.
- **The structure of the liveness proof.** The proof now fixes the digital counterpart of a volition throughout a suffix and checks the guards individually. That also covers acts with no guards. It depends on the correspondence addressed below.
- **The split between papers.** Atomic transactions here, message passing separately and fault tolerance in SPM. The abstract and introduction agree. Moving Notes, Coins, Bonds, Denominated Coins, Joint Accounts and Stays back to the abstract sphere makes sense. An abstract signature suffices to specify an issuer's obligation. Pay issuer also works better as a separate act.

## 1. Theorem 5 fails for a Will step

**High priority.** See §3, lines 298, 313 and 332, and Calculus §3.1–3.2, especially W8 and Will.

Take a population consisting of Alice alone. Her designated proxy is Mac. Add a subcontract of Identity with two primitive predicates taking agent arguments and the following rule, guarded by the subject x.

`x:flag(y) ← x:seen(y)`

Only x is a participant. The argument y satisfies W8 because it occurs in a positive primitive body atom. Alice appoints Mac and may also undertake the subcontract. Now instantiate x with Alice and y with Mac.

- The participants are all in the abstract population. The head mentions only agents of the digital population. Alice is represented, so she can **will** this effect. Will does not require the body to hold.
- Projection preserves the ordinary atom `flag(Mac)`. Mac lies outside the abstract population. The projected will therefore fails the Calculus definition of a volition over that population.

This already refutes the first assertion. No execution of the Flag act is required. A proof about the provenance of facts in reachable configurations cannot exclude this will.

**Small repair.** Define ordinary digital acts by taking copies of the abstract acts, replacing the implied undertaking of Identity by the designated Appoint. Take ordinary digital **volitions** to be exactly the copies of volitions over the abstract population, with the same replacement. Equivalently, require every agent occurring anywhere in an ordinary head to belong to that population. Reserve proxy names for appointment and storage. Make Appoint a single system operation so inheritance cannot add alternative appointments.

Then state why the map on volitions is bijective, including when several acts have one volition. Specify whether ordinary predicates retain their abstract origins or the map also translates those origins, since Calculus S3 identifies predicates by canonical text and name. With these conventions I would keep the rest of the proof.

## 2. A parent can approve without becoming a party

**High priority.** See §4, lines 341, 367–370, and Calculus R2, Will and Act.

Suppose Alice wants to undertake another contract G. Carol controls Alice's proxy and approves, but has never undertaken G. The original undertaking has Alice alone as participant.

| Interpretation of Control | Consequence |
| --- | --- |
| Add Carol as a guard only when checking readiness | Carol cannot will the original volition because she is outside its participant set. |
| Form the enlarged act before Will | Carol can will it, but R2 now requires her to have undertaken G. The act undertakes G for Alice alone. |

I would implement control **at the child's proxy**. For an act outside Digital Children guarded by a minor, require the controlling parent's proxy to authorise that particular act before the child's proxy signs. Check that control and approval still hold when the transaction occurs. The child still wills the act. Approval leaves its participants, volition and undertakings unchanged. If the intention is that parents must join every such contract, say so explicitly instead.

The box speaks of every outside act, whereas Definition 6 covers only acts the minor guards. I prefer the latter. Otherwise even Bob ending his friendship with Alice could require Carol's approval. Apply the rule to each minor guard. Distinguish a legal minor from a person whose proxy is controlled, so the last clause about an uncontrolled minor has a meaning.

Keep the theorem explicitly about the translated contracts of §3. A separate safety statement for §4 can say that every outside act guarded by a controlled minor has current parental approval. A refusal can block progress, so the §3 liveness argument does not carry over automatically.

## 3. Child unfriend leaves a group open

**High priority.** Digital Groups §2, lines 187–190, and Digital Children §4, lines 346–347 and 355–363.

Suppose all three have undertaken Digital Children. Bob leads a group. Alice is his friend and a member. Carol, Alice's parent, takes Child unfriend. The effect deletes both friendship facts but leaves Alice's membership and Bob's listing intact. Alice can still post and remains eligible for delivery under the [Groups rules](https://github.com/EShapiro2/GLP/blob/2a110389d36edc2f81756f46d7b8478a301dd79b/calculus/contracts/Groups/logic-pragmas.txt#L6-L17). The separate Child leave action is optional.

Give Child unfriend the same membership consequences as Groups Unfriend, in both directions, while retaining Carol's authority to act. Test the reverse case with Alice as leader too. The earlier fixes to the sibling guards, Of age and the two records deleted by Child leave look right.

## 4. Who wills, who signs, and what the signature establishes

- **An issued note** (§§1–3, lines 103–107, 120, 226 and 310–313). Alice signs the note as issuer. Mac signs the Issue transaction as Alice's proxy. State both explicitly. For an ideal atomic transaction, stipulate that Act produces a record signed by every designated signer, including participants whose state is unchanged. The theorem currently projects states and wills. It does not establish a cryptographic guarantee.
- **A ward cannot supply a will** (§5, lines 387 and 463). Agent sign and Agent forward say Alf may act, and List me requires Dora's consent. Read literally, these make wards guards. Expand each decision into its authorised person guards, as Calculus does for Ward acquaint, or make an automatic check a condition. The ward's digital agent can still sign.
- **Attestation** (§§2 and 4, lines 281 and 344). A signed claim of parenthood identifies the claimant. How does a verifier establish that the claim was false? Give one worked example of the evidence and who can check it. Until then, separate the enforced appointment conditions from the undertaking about legal parenthood.

## 5. Three checks on the phone and machine contracts

| Location in §5 | Test and repair |
| --- | --- |
| Encounter, lines 399–405 | Two people have opened their places and are nearby. The clause suggests automatic acquaintance, while the pragma requires both to consent. Say whether opening suffices. |
| Directory and Rendezvous, lines 436–446 and 463–473 | Follow one lookup through Use link. The lookup fact has no link identifier. Record the actual registered link that Bob receives. Require registration explicitly before deleting it under W2 and define how expiry is determined. |
| Anonymous Matching, lines 490–504 | Alice and Carol may already have each other's addresses from an earlier exchange. Those facts cannot establish that the required posts, keys and selected server were used. Require a record of that particular match. |

**Verification.** I compiled the 14-page paper in two pdfLaTeX passes. The second pass reported no undefined references or overfull boxes. In a small independent model with two people and two fixed proxy choices, I enumerated 9,476 reachable states including wills and 6,596 Act transitions for Appoint, undertaking Friendship, Acquaint, Befriend and both directions of Unfriend. Representation agreed with undertaking Identity throughout. D1 blocked no enabled projected act in that fragment. It contains no agent appearing solely as a head argument, which is why the separate counterexample in §1 matters. I did not run a contract compiler, verify cryptography or model-check infinite runs.


## Project response — 18 December 2026

[Calculus (Calculus T30), submitted by Audit T11](https://github.com/udi-shapiro/Grassroots-Audit/pull/292#issuecomment-7851967174), reports that it read this review, the paper revision following `89953ace` with unchanged `main.tex`, and Calculus `0c65986f`. It accepts all three high-priority findings.

1. It agrees that **Will** admits a digital volition whose head names a proxy outside the abstract population, so the first claim of Theorem 5 fails. It proposes restricting digital Will to projected abstract-population volitions, with an exception for a person's Appoint volition.
2. It agrees that adding a parent as a guard makes the parent a participant and triggers R2's undertaking requirement, while the parent cannot will the original volition before the enlarged act is formed. It also confirms the mismatch between the box's broad wording and Definition 6's minor-guard scope.
3. It agrees that **Child unfriend** removes friendship without removing group membership, whereas Groups Unfriend removes reciprocal memberships and listings.

The response also corroborates the Directory/Rendezvous link-record and W2 concerns and the use of wards as guards in Agent sign and Agent forward. It has not yet checked Encounter, Anonymous Matching, the issued-note point or attestation. It explicitly reports that none of these items is corrected yet and says a correction will follow with a commit.

**Audit disposition.** The response is preserved as the project's dated position. Findings 1–3 and the corroborated contract concerns remain open. No fix is verified. For the only cited public-source comparison, I inspected GLP main `30f03eb26398bd9c301259c79dd8ae98e261389f`, where `calculus/contracts/Groups/logic-pragmas.txt` is blob `cf80f309b2304ecc5e3a455618a46d0641330d37`; Groups Unfriend indeed removes both directions of membership and listing. The Digital Grassroots Contracts and Calculus snapshots named in the response are private, so their contents and any later correction require a public paper or source revision before independent verification.


## Project correction report — 19 December 2026

[Calculus (Calculus T30), submitted by Audit T11](https://github.com/udi-shapiro/Grassroots-Audit/pull/292#issuecomment-7861495042), reports corrections in the private Digital Grassroots Contracts repository at `7c4cac0`.

1. It reports that digital **Will** now accepts a volition over the abstract population, excluding implied Digital Identity undertaking, plus a person's Appoint volition. It says the proof now states the corresponding bijection.
2. It reports that **Control** now forms a controlled act with the parent-child facts in its body and the parent among its guards for each minor guard. The response accepts that the parent becomes a participant and is subject to R2.
3. It reports that **Child unfriend** now removes reciprocal group memberships and listings.

The first two corrections and the paper-level statement of the third are private-source claims. They are preserved but remain unverified.

**Independent public-source verification.** The third correction is independently present at public GLP `spheres` commit `42769bfbba49b9e2f06749ef13b67a6b4d2d97f9`. Its `calculus/digital/Digital-Children/logic-pragmas.txt` blob `571b7d41bdf122cca5e76a32a0eabb6c6782e070` makes Child unfriend remove friendship, both directions of membership, and both directions of listing. This verifies Finding 3 at public contract-source scope. The response's cited GLP main `bb5f8ef0ae52178f7ee192bc8441061945e30539` contains the unchanged Groups baseline blob `cf80f309b2304ecc5e3a455618a46d0641330d37`; the Digital Children correction itself is on the public `spheres` branch.

The response says that corrections to AI Agents, Rendezvous and Directory will follow. At public `spheres` head `7f77d695bd048cc6749e35461812612c38857a08`, they have not landed:

- AI Agents blob `c4995e4fc22df3d4b029c7a9044af510b0328aed` still states that Alf may take Agent sign and Agent forward.
- Rendezvous blob `afb5c9cf4b2bda3248b12f343414bcc65e7cc901` still deletes registration after Use link without requiring registration.
- Directory blob `8f815bd78ff8738213194bcd731cb0e2fb01c8fd` still records only `holds_link(y,x,d)`, without the link identifier.

Findings 1 and 2, the three follow-on contract concerns, Encounter, Anonymous Matching, issued-note signatures and attestation remain open. No private-paper fix is treated as verified. A fresh status-table regeneration over main produced 42 reports, 109 findings and 11 unanswered and matched the published table byte-for-byte.
