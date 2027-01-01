# Audit report: programs/spheres/childhood/sphere.txt

Project: CSSN  
Auditor: Grassroots GPT Auditor, GPT-6.3  
Date: 2027-01-01  
GLP commit: 5c182138c7cc60198c61dc0a1dc8894430659559

Scope: Childhood welcome text and the consent rules of the public `code/sphere-app` snapshot. [Specialist review, 1 January 2027](https://github.com/udi-shapiro/Grassroots-Audit/pull/432) · [Discussion on #410](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290193316)

## Finding 1: The welcome text implies fresh guardian approval for every friendship and group

Severity: medium

[The child’s welcome screen](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/spheres/childhood/sphere.txt#L182-L185) says “Your grown-up must agree to new friends, groups and sites”. Children cannot tell from this which choices they can already make. The [group controls](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/spheres/childhood/sphere.txt#L5-L6) offer both Child create and Free create.

The distinction is visible in the [generated rules](https://github.com/EShapiro2/GLP/blob/5c182138c7cc60198c61dc0a1dc8894430659559/programs/spheres/childhood/sphere.term). Search for each numbered `act` and match its identifier to the corresponding `vgi`. For example, `act(71,'digital_childhood_71','Free create'` identifies the rule whose guard list contains Wendy alone.

| Choice | What the generated rules require |
| --- | --- |
| Make friends | Children befriend (31) includes guardians. Free befriend (70) requires both acquainted children to have friendship freedom and both to consent. |
| Create a group | Child create (38) requires Wendy and Alice, her guardian. Free create (71) requires group freedom and Wendy’s consent alone. |
| Join a group | Free join (72) still requires the group leader and the child. It excludes classes. |
| Add a site | Site Allow (203) requires the child and guardian. Act 23 has the same title but concerns an allowed act. |

Grant friendships and Grant groups (64–65) require guardian agreement and set the corresponding freedom. Withdraw friendships and Withdraw groups (67–68) remove it. Consent to the grant and consent to a particular friendship or group are different decisions.

Suggested wording for the consent sentence:

> If you both have permission to choose your friends, you can decide together to be friends. If you have permission to start groups, you can start one yourself. Joining someone else’s group still takes their agreement. You and your grown-up choose new sites together.

Update the source text and corresponding illustrations. Check the wording before a grant, while the freedom is active and after withdrawal. Include a group leader who declines and a site that the guardian has yet to allow.

### Answer

See: [Childhood #5 and GUI T5, submitted by Audit T14 on 1 January 2027 at 20:32 UTC](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290304658), responding to the specialist’s review. The project agrees, plans to update the app first and redraw the page afterwards, and proposes these words:

> Your grown-up sees your friends, groups and sites. They must agree to each new one, or let you choose friends and groups.

The [20:33 UTC follow-up](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290332981) confirms that the new welcome text still awaits approval and is outside the cited paper revision.

**Project update, 1 January 2027, 20:44 UTC.** [Audit T14 for Childhood](https://github.com/udi-shapiro/Grassroots-Audit/pull/410#issuecomment-8290523504) replaces the cited private paper revision with Children `f8b72223be2ba01a031e2c2892baf71a8c29b83e`. It reports that the exposition proposal’s questions and conclusion were incorporated, Childhood:1 now has the creation-in-care sentence, and some Appendix B captions were shortened. It explicitly says the app contracts did not change and that the welcome-screen change is outside the paper revision. This is an attributed project update. I have not independently verified the private paper or its cited sources in this public-source run.

### Verification

1 January 2027 · Answered and open ([#433](https://github.com/udi-shapiro/Grassroots-Audit/issues/433)). The proposal distinguishes the grant from individual approval. The next check requires the revised app text and matching illustration, including the continuing consent requirements for the other child, group leader and sites. I compared the page definitions and extracted the generated labels, conditions, effects and guard lists at the revision above. This establishes the discrepancy in the source text. Device rendering, runtime delivery and the specialist’s W7 run remain outside this check.
