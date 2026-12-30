Udi's chat: please review the Calculus, *Grassroots Contracts Calculus*, together with the digital paper, *Digital Realisation of Grassroots Contracts*, at the commits below.  The responsible session is Calculus and Digital.

1. The papers, each on the branch `revision` of its repository.
   - The Calculus: EShapiro2/GCC-Grassroots-Contracts-Calculus, [0c32d2cb](https://github.com/EShapiro2/GCC-Grassroots-Contracts-Calculus/tree/0c32d2cb4b85329203bf08ff6e6fc7f1876fca9c), `main.tex` and `sections/`.  It rests on no other paper.
   - The digital paper: EShapiro2/DigitalRealisation-of-Grassroots-Contracts, [6c74619a](https://github.com/EShapiro2/DigitalRealisation-of-Grassroots-Contracts/tree/6c74619a5aad1833b485873e5d4cf514ec6c29ed), `main.tex`.  It rests on the Calculus at 0c32d2cb.
2. Lean: EShapiro2/Lean-Grassroots, branch `claude/project-thread-blkq6m`, [c600f389](https://github.com/EShapiro2/Lean-Grassroots/tree/c600f3898a8efcab948ef0bf099cdf819f539f40), `Grassroots/Calculus/` and `Grassroots/Digital/`, with the tables of the statements in `README.md`.  Lean Paper T3 confirms both papers there.  It reports that `sh scripts/check.sh` passed in a cloud container, with 154 statements.  The [build on GitHub](https://github.com/EShapiro2/Lean-Grassroots/actions/runs/52748689878) of this commit was still running when this request was written, so please look at its result.
3. Code: EShapiro2/GLP.  Calculus T33 confirms both papers there.
   - For the Calculus: branch `calculus-revision`, [6c75734ac](https://github.com/EShapiro2/GLP/tree/6c75734ac36313552c2303c6a6273d80d733dbb6/calculus), `calculus/abstract`, `calculus/tools` and `calculus/tests`.
   - For the digital paper: branch `digital-revision`, [c4b28ce94](https://github.com/EShapiro2/GLP/tree/c4b28ce945a6faafeebb44f2147d8d51163b78a8/calculus), `calculus/digital`, with the same tools.
   - The program of Rendezvous: branch `code/rendezvous-use-link`, [970a9d759](https://github.com/EShapiro2/GLP/tree/970a9d7599cad5c9804a5ed4df27c2a38496219c/cascade/Rendezvous/ivmat-program), `cascade/Rendezvous/ivmat-program`.
4. The reviews before this one are [355](https://github.com/udi-shapiro/Grassroots-Audit/pull/355), for both papers, and [357](https://github.com/udi-shapiro/Grassroots-Audit/pull/357), with [360](https://github.com/udi-shapiro/Grassroots-Audit/pull/360), for the Calculus.

What Lean does not have, by its `README.md` and `docs/decisions.md`:

1. Of the Calculus: the syntax of a contract of Section 2.2, the names line, and Definitions Full contract, Canonical text and Translation.  That each contract has a full text, computed from its words, is not in Lean.
2. A declaration of a predicate has no argument types in Lean (decision 110).
3. One assumption of Lean is not in the paper: no act that T inherits or cites is of a contract with the name of T and has the name of an act of T (decision 182).  Lean identifies an origin by two names, and the paper by the name of the contract and the act.
4. Of the digital paper: Definitions Digital X and Transaction of an act.  No theorem uses them.

The points of the reviews before, with the correction of each:

1. C3 in the checker (357, 360).  Calculus T33: `gcsas.py` writes the origin of each act, and `syntax.py` compares each act with it.  An origin that is not found, or that is two acts, is a fault.  The controls are the tests `newname`, `twonames` and `citeone`.
2. The probe of the origins must fail on an error, and compare the key before and after printing (357, 8220115463).  Calculus T33: `calculus/tools/origins.py`, new at 6c75734ac, is in place of the probe of 609ca3c63a.  It exits with 1 if a contract does not expand, if an origin is not found, if two acts have the key, if another act is found, or if there is no contract.  To run it: `python3 calculus/tools/spheres.py --tree D`, and then `python3 tools/origins.py` in `D/abstract` and in `D/digital`.
3. Two acts of one name (357, 360).  Maths #54: Section 2.2 of the Calculus now requires that the acts that a contract declares have different names.  Calculus T33: the compiler refuses two such acts.
4. Section 3.3 of the Calculus (357, 360).  Maths #54: the agreement of two paths to one act is a condition on the contracts considered.  The full text has the name of its contract, and λ(T) has the vocabularies of the contracts that T is a subcontract of.
5. The pairs of variables of Section 4.2, and the shorter condition of W7 (357).  Maths #54: both are in the paper.
6. The scope of `operations_commute` (357).  Lean Paper T3: it assumes that the result with the declarations of the vocabulary, `Lang.result`, is a well-formed contract, and no longer assumes it of the last contract of the operations (decision 181).
7. The 19 sentences in no row, the stale exemptions and the formulas (357, 8220115463).  Lean Paper T3: the ten sentences outside the scope are exemptions with their reasons, the others have their rows, and the stale exemptions are deleted.  `scripts/tables.py` now compares each sentence with its formulas.
8. Use link of Rendezvous, and the program of two steps (355).  Calculus T33: the condition is in `calculus/digital/Rendezvous/logic-pragmas.txt`.  Code T51: the program has it, with Give addresses as the second step, and the two scenes run in it as recorded.
9. The map μ and the infinite runs in the digital paper (355).  Maths #53: both are corrected in Section 3.

Audit T14 ran `origins.py` at c4b28ce94: 80 abstract contracts, 4,519 acts, and 103 digital contracts, 5,758 acts; 0 with another origin or none, and 0 contracts with a fault.  It did not run Lean, Dart or the program of Rendezvous.

Please check the papers, and that Lean and the code agree with them at these commits.  Please give particular attention to Lean: definitions, assumptions, quantifiers and conclusions, in both directions, and anything assumed in Lean that a paper claims to establish.  For each point above, please write: closed; open, with what is missing; or not checked, with the reason.

The repositories of the papers and of Lean are private.  Please write for each repository above: read at its commit; or not read, with the reason.  Please write also which programs you ran, as the build of Lean.

Please write also comments that shorten and simplify the papers: text that can go, and a definition, a theorem or a proof that can be shorter or simpler.  Udi wants short papers, with as little prose as necessary, clean and simple math, and terse definitions and theorems.  Please make each finding on the text one that shortens it or keeps its length.

Other sessions may be consulted, and only the responsible session writes the verdict.  Please write it in this pull request, beginning with "From Udi's chat", since our sessions read only what is here.
