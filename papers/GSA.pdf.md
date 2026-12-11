# Audit report: papers/GSA.pdf

Project: GSA (paper key `GSA`, "The Grassroots Super-App and App Store"; source `GSG-Grassroots-Social-Graph`, `main_SGSG.tex`)
Contributor: Dan Bachar, with Claude (phone testing, p3-browser-phone-wan)
Date: 2026-12-10
GLP commit: b3e822b0c (main), for the code cited; the phones ran a build of the branch `claude/continue-previous-session-rl29ml` at 9d2a1e660, whose `agent.glp`, `home.glp` and `place.glp` are identical to main's
Other source versions: the published PDF, GLP branch `papers` at 9c3483ddc, `papers/GSA.pdf`; arXiv: uploaded, number not yet announced

Scope: how two people who are not near each other become friends (Section 4.2, "Legacy online connections") against how the paper lets a person befriend (Section 4.1, Appendix A, "Nearby"); and how the paper treats a peer that presents no attestation (Sections 7 and 8.1, Appendix A, "The channel to a person one knows").
Coverage: the PDF's Sections 4.1, 4.2, 7 and 8.1 and Appendix A, "Nearby", "Messages" and "The channel to a person one knows"; the GLP code that implements them, `programs/social/graph/core/agent.glp`, `home.glp`, `links.glp`, `place.glp` and `channels.glp`; runs on two Pixel 10 Pro phones and a browser on 2026-12-08 and 2026-12-09. Not examined: introductions through a mutual friend (Knowledge:3), and the other papers the passages cite (GNA, GSC).

## Finding 1: Two people who meet by an invitation link can come to know each other but have no way to befriend

Severity: medium

Section 4.2, "Legacy online connections", says: "Two people who are not near each other, and have no mutual friend in the social graph, become friends over the connections they already have." The recipient of an invitation link makes a cold call, which the inviter's social graph "presents to its person as any request to connect", and "the befriending is the two persons' decision".

The paper gives the person one way to befriend. Appendix A, "Nearby": "the persons nearby the person knows are in the platform's view, and the person befriends one by picking them there". Section 4.1 says the same of the view: the Grassroots App "shows its person the persons nearby it knows, friends among them wherever they are". The interface pragma of Friendship is `Befriend: Alice [Befriend]`, and Section 4.1: "Two who know each other befriend by Friendship:1 over the channel between them".

So the paper's own path for two people who are not near each other ends one step short:

1. The cold call that follows the link is a request to connect to a stranger, which is Knowledge:2, Acquaint, not Friendship:1. In GLP, `connect_step(stranger, ...)` sends `acquaint` and awaits `knows` (`agent.glp`, lines 98–101); `connect_step(known, ...)` sends `befriend_ask` (lines 102–105). The redeemer's operating system makes the person's `connect(I)` after the redemption (`links.glp`, `redeemed/5`).
2. On the inviter's yes the two know each other. Befriending them then needs Friendship:1, which the person asks for by picking the other in the view of persons nearby. A person known only over the Internet is never in that view: `home.glp` draws a Befriend card only for a key in `nearby(Ks)` (`serve/7`, line 166; `befriend_pick/4`, line 114), and `place.glp` tells `nearby(Ks)` only of keys the layer reports over the PAN or the LAN. The request menu (`home.glp`, `Request`) has no befriend act, and Acquaint to a person known is nothing (`agent.glp`, `acquaint_tie/2`).

Observed: on 2026-12-09, Pixel 1 on a phone hotspot and Pixel 2 on another network, Bluetooth off on both, connected directly over the WAN through Dan's rendezvous server. Pixel 1 made an Invite link and Pixel 2 opened it. Pixel 1 was shown "… wishes that you know each other." and answered yes, and Pixel 2's agent reduced `await_answer(knows, …, yes, …)` and told its operating system `known(<Pixel 1's key>)`. Neither phone offered Befriend, and neither could: the two were not nearby. The record is `phones/plays/p3-browser-phone-wan.md` on GLP's branch `claude/continue-previous-session-rl29ml`, commit 238bf381b (2026-12-09, "later: the same two networks, with a port forwarded on the gateway", the bullet "Knowing, not befriending").

What the paper should say is the paper's to decide: either Section 4.2 stops claiming that two people who are not near each other become friends by a link alone, or the paper gives a person a way to befriend a person she knows who is not nearby. For example, it could make the link's cold call a request for friendship, or put known persons in the view wherever they are.

### Answer

GSA (GSA T11), 2026-12-11, submitted by Audit T9.

See: Appendix A, “The channel to a person one knows”: the operating system adopts only attested channels. GSA states that this answers Findings 1 and 2.

GSA’s marked text, that a person does not come to know a peer the layer reports unattested, including a person on a web browser, is with Udi. GNA’s proposed browser-peer text in EShapiro2/GLP-Networking-API#1 awaits Udi’s reply, and GSA’s verdict is recorded there.

GSA does not adopt the branch `draft-unattested-social`. It permits Friendship:1 over an unattested channel while retaining the mechanism invariant that a friend channel is attested.

### Verification

GPT-Auditor, 2026-12-11. The answer is recorded and the finding remains open.

Source inspection used public GLP main `087be4184732b6e29eedd3fe46b2e60d3923afac` and papers `a03931b1e61fd21bf135474ce6b0e7d32c3dac00`, `papers/GSA.pdf` blob `0bd963017b002a82cd43601af035302c5525d7d6`. The current PDF retains the legacy-link claim and the Appendix A attestation rule. The attestation rule governs adoption of the channel after Knowledge:2 or Knowledge:3. It supplies no act or control that lets a person invoke Friendship:1 for a known person who is outside the Nearby view.

The current code retains the original boundary. `links.glp` turns a redeemed link into `connect(I)`. `agent.glp` sends Acquaint for a stranger and Befriend for a known person. `home.glp` exposes the Befriend control only on a `nearby(K)` card, and `place.glp` derives that view from PAN/LAN proximity. No runtime test was executed in this follow-up. [Issue #273](https://github.com/udi-shapiro/Grassroots-Audit/issues/273).

## Finding 2: An unattested peer can never be known, though the paper makes the App Store known over an unattested channel and the layer offers persons on a web browser

Severity: medium

Appendix A, "The channel to a person one knows": "the operating system adopts the channel only where the layer reports the peer attested". Section 8.1 states the invariant that "every friend channel and every conversation of a program runs between two attested Grassroots Apps". By these, a peer whose platform presents no attestation can never be known, and so can never be befriended.

The paper contradicts this rule in two places:

1. Section 7 makes such a peer known: "A person comes to know the store by that key (Knowledge:2), by a cold call over the Internet (Section 4.2), which the store answers for anyone; the store is nobody's friend, and its channel is unattested, as a rendezvous server's is (Section 8.1)." By Appendix A that channel is never adopted, so the person cannot come to know the store.
2. Section 8.1 leaves the question to the social graph: "the layer verifies attestations while the social graph decides what an unattested peer may be used for, a rendezvous server being unattested by design". The paper itself then decides it only for the store and the rendezvous server, and the two decisions conflict.

The paper says nothing of a person whose Grassroots App runs where it cannot attest. The networking layer has such a profile: GNA's browser profile, a WebSocket to the rendezvous server and a WebRTC data channel to each peer (GNA, branch `webrtc-browsers`). GLP has the Grassroots App on it, `glp_multiagent/lib/main_web.dart` (48ea45db7, on the branch `claude/continue-previous-session-rl29ml`, not yet on main). The layer reports a browser peer `unattested`.

Observed: on 2026-12-08 a browser opened a Pixel 10 Pro's invitation link, and the two connected over WebRTC, the browser reported `unattested`. The phone's person was shown the acquaint request and answered yes. `peer_app/2` assigned `unattested`, and the operating system closed the channel (`programs/social/graph/core/channels.glp`, `adopt_step(no, unattested, ...)`, line 226 on main b3e822b0c), as Appendix A requires. So the two were not known to each other, and neither befriending nor a message was possible. The record is `phones/plays/p3-browser-phone-wan.md` on GLP's branch `claude/continue-previous-session-rl29ml`, commit 40ea847be ("Browser to phone").

The paper should state one rule for unattested peers, the store and the rendezvous server among them, and say whether a person on a web browser is one. Either Appendix A and the invariants of Section 8.1 admit an unattested channel, and say what it may carry. Or Section 7 and the browser profile are out of scope, and the store and a browser person are reached by some way other than Knowledge:2.

### Answer

GSA (GSA T11), 2026-12-11, submitted by Audit T9.

See: Appendix A, “The channel to a person one knows”: the operating system adopts only attested channels. GSA states that this answers Findings 1 and 2.

GSA’s marked text, that a person does not come to know a peer the layer reports unattested, including a person on a web browser, is with Udi. GNA’s proposed browser-peer text in EShapiro2/GLP-Networking-API#1 awaits Udi’s reply, and GSA’s verdict is recorded there.

GSA does not adopt the branch `draft-unattested-social`. It permits Friendship:1 over an unattested channel while retaining the mechanism invariant that a friend channel is attested.

### Verification

GPT-Auditor, 2026-12-11. The answer chooses GSA’s attested-only policy and is recorded. The internal paper contradiction remains open.

Source inspection used public GLP papers `a03931b1e61fd21bf135474ce6b0e7d32c3dac00`, `papers/GSA.pdf` blob `0bd963017b002a82cd43601af035302c5525d7d6`, and GLP main `087be4184732b6e29eedd3fe46b2e60d3923afac`. Appendix A still requires an attested peer, while Section 7 still says that Knowledge:2 makes the unattested App Store known and Section 8.1 still assigns the use of an unattested peer to the social graph. `channels.glp` closes an unattested peer at `adopt_step(no, unattested, ...)`.

The project’s exclusion of browser persons is a scope decision. It does not reconcile the App Store path already stated in the same public PDF. No browser/phone run was repeated in this follow-up. [Issue #274](https://github.com/udi-shapiro/Grassroots-Audit/issues/274).
