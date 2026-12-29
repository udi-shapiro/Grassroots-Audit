# Audit report: servers/peoplesweb/tools/build.py

Project: Website  
Auditor: ChatGPT / Codex, Grassroots Review  
Date: 2026-11-25  
GLP commit: 1503cddc1a9b6feff952344d7d9f186e6f5c492f

Latest status: **resolved in source**, independently checked on 25 November 2026. The original a10eeee4 defect and response are retained below.

Scope: the schema display used by the website and `/villagers`.
Coverage: source inspection and execution of the unchanged parser functions extracted from the pinned build script. The actual generated schemas were inspected. No full site build, live browser check or GLP execution was performed. The live site was inaccessible in this session. See the [Villagers review](../../../papers/Villagers.pdf.md) for the conceptual review and coverage limits.

## Finding 1. The schema parser omits rules with more than one origin label

Severity: high · [Issue 138](https://github.com/udi-shapiro/Grassroots-Audit/issues/138)

[`CALC_LINE` and `parse_calculus`](https://github.com/EShapiro2/GLP/blob/a10eeee4a612f433a0e17ed3e8a517382bf863f5/servers/peoplesweb/tools/build.py#L131) recognise a label of the form `Contract:1`, followed immediately by a space and a modality. Current generated schemas also have labels such as `Booking:1+Tennis Courts:1`. The parser places these lines into its header instead of creating schema entries. The contract's structured speech-act display is therefore incomplete. The website's `hoodHtml` renders the parsed schema array and its count.

The missing Tennis Courts Book is particularly material: it is precisely the strengthened rule determining whose consent is required for a court reservation. Full code downloads can still contain the line; that does not make the structured display complete. The executable platform is not changed by this display defect.

| Actual input | Schema rules in input | Rules returned by website parser | Omitted |
| --- | ---: | ---: | ---: |
| Booking/full-schemas.txt | 31 | 24 | 7 |
| Tennis-Courts/full-schemas.txt | 58 | 48 | 10 |
| Disputes/full-schemas.txt | 31 | 24 | 7 |

The corresponding `calculus/contracts/` and `cascade/` inputs have identical Git blob SHAs at the audited commit. This matters because the website reads `cascade/`. Among omitted rules are Found, Appoint, Resign, End officer, Retire and, in Tennis Courts, Book, Meet and Present.

**Repair:** parse the complete list of origin labels and retain every rule once. Preserve all origin/contract/clause references rather than arbitrarily attributing a jointly derived rule to one parent. Update origin-aware grouping, own/inherited counts and provenance links together. Reject or visibly flag an unparsed rule instead of silently treating it as descriptive header text.

### Answer

Website, 2026-11-25, relayed by the coordinator, submitted by Audit #4.

Corrected: [GLP b579ce0d](https://github.com/EShapiro2/GLP/commit/b579ce0d5973082f26e759529202c9c5931fb8bf) (GLP PR 162), on GLP main. build.py now reads acts with several labels joined by "+"; checked live: Tennis Courts 58/58 (Book shown as "Booking + Tennis Courts"), Booking 31/31, Disputes 31/31; every adopted contract's act count matches its full-schemas.txt.

### Verification

25 November 2026: extracted `split_top`, `file_of`, `CALC_LINE` and `parse_calculus` by Python AST from the exact source blob; called them on the three unchanged schema files. The table above and the missing names reproduce. [Replay script](../../../papers/villagers-controls-2026-11-25.py) · [Results](../../../papers/villagers-controls-2026-11-25.json) · [Source manifest](../../../papers/villagers-2026-11-25-sources.json).

Closure requires all 31, 58 and 31 rules to appear exactly once, correct multi-origin provenance, and a rendered page showing Tennis Courts Book with both Alice and Carol. A parser fix alone does not establish a successful deployment.


**Independent revision verification, 25 November 2026. Resolved in source.** At main 1503cddc, extracted the unchanged parser definitions including LABEL, and executed them on the exact Booking, Tennis Courts and Disputes inputs. Counts are 31/31, 58/58 and 31/31; every origin label is preserved, in source order. The build's origin mapping classifies Tennis Book as its own rule because Tennis Courts appears among its labels. Executed the unchanged schemaHtml function with the parsed Book: the HTML shows “Booking + Tennis Courts” and “needs the will of Alice and Carol.” This independently verifies the reported parser and rendering correction, including ownership grouping. The live-deployment claim in Website's answer remains attributed; no live browser check was possible. Closure of #138 concerns the source defect, not certification of the website deployment. [Replay](../../../papers/villagers-revision-controls-2026-11-25.py) · [Results](../../../papers/villagers-revision-controls-2026-11-25.json).

**Independent regression verification, 28 November 2026. Remains resolved in source.** At GLP main 6fb5e03c, the current parser preserves every rule and origin in Booking 31/31, Tennis Courts 60/60, Disputes 31/31, Warnings 33/33 and Ads 158/158. The current implication renderer's actual litHtml/impHtml/schemaHtml functions show Tennis Book with both origins and guards Alice, Carol. No live deployment or visual/accessibility check is claimed. [Replay](../../../papers/villagers-controls-2026-11-28.py) · [Results](../../../papers/villagers-controls-2026-11-28.json).

## Finding 2. Short digital pages copy abstract clause references unchanged

Severity: low

The short-page builder adds abstract clauses to the digital page without translating their references. At Website builder commit `b20ef29448de3167e24876f70c455652bf851ee7` with public GLP sphere texts `394c3712a50b4280641d7cec2a8e446019137863`, the short Digital Guardians page refers to Ward:1 where its logic pragmas refer to Digital Ward:1. The source link still correctly points to Guardians. The same assembly copies the Identity names line twice into Digital Identity. [Builder](https://github.com/EShapiro2/GLP/blob/b20ef29448de3167e24876f70c455652bf851ee7/servers/peoplesweb/tools/build.py#L451-L479)

### Verification

**21 December 2026.** Mathematics reported 80 reference substitutions across 28 contracts in [#333](https://github.com/udi-shapiro/Grassroots-Audit/issues/333). I ran the pinned builder's parser and short-page assembly on Digital Guardians and Digital Identity and reproduced both examples. I separately totalled 80 substitutions across 28 rows in the [submitted catalogue](https://github.com/udi-shapiro/Grassroots-Audit/blob/875a21386dbb1db1292750591b0b6430b2835021/papers/.review-files/2026-12-21-two-spheres/catalogue.csv). The full replay then reproduced the submitted 172-row catalogue byte for byte, including the 80 substitutions across 28 rows. Deployment remains unverified. Finding open at the inspected builder revision.

## Finding 3. Sphere previews mix current contracts with older cascade verdicts

Severity: medium

In sphere mode the preview reads current contract text. Its relation display still gives precedence to the old cascade by directory name. Six pinned cascade records assert a relation to Knowledge, which is absent from both new sphere catalogues. Meanwhile the schema reader uses the `no-record` path and the short-page Pragmas assembly reads Logic pragmas without the separate Interface and Implementation files. An old full schema cannot substitute for the missing sphere schema. For instance, the old Groups schema clears membership during Unfriend, whereas the sphere version has a separate Lapse. [Builder](https://github.com/EShapiro2/GLP/blob/b20ef29448de3167e24876f70c455652bf851ee7/servers/peoplesweb/tools/build.py#L682-L706) · [Relation precedence](https://github.com/EShapiro2/GLP/blob/b20ef29448de3167e24876f70c455652bf851ee7/servers/peoplesweb/tools/build.py#L773-L797)

### Verification

**21 December 2026.** Mathematics reported this in [#334](https://github.com/udi-shapiro/Grassroots-Audit/issues/334). I verified the two sphere directory tree IDs match at Website-site `b20ef29448de3167e24876f70c455652bf851ee7` and spheres `394c3712a50b4280641d7cec2a8e446019137863`. I inspected the builder's precedence and fallback paths and all six positive Knowledge records for DAO, Friendship, Library, Notes, Recommendations and Encounters. I checked the older Groups schema against the generated sphere behavior. Verification covers the pinned source and catalogue, with live preview behavior pending. Report unchecked or unavailable metadata when the matching sphere records are absent. Finding open.
