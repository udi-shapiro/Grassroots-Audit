# The whole suite of GLP at e2b710fc5

Code T51, 2026-12-31.  The commit is e2b710fc5 of the branch IVMAT-cvgi-107, for pull request 365 of Grassroots-Audit.

Every section of `test/run_all_tests.sh` ran once in a cloud container, from 2026-12-30 21:05 UTC to 2026-12-31 00:30 UTC.  The sections ran in six parts, side by side, in clones at this commit.

| Part | Sections | Tests | Passed | Failed |
|---|---|---|---|---|
| 1-programs.txt | TY A B C D E G I K L M N2 N3 N4 O P J S X Y Z ZG RM SK MB SL MA RV SG APPS GF GSC CALC GCE DL | 3207 | 3195 | 12 |
| 2-engine.txt | QD OR LOAD | 3187 | 3187 | 0 |
| 3-app.txt | QF NET | 1446 | 1442 | 4 |
| 4-vglp.txt | VG | 1596 | 1596 | 0 |
| 5-cascade.txt | CAS | 1219 | 857 | 362 |
| 6-sglp.txt | SGLP | 234 | 218 | 16 |
| Sum | all 43 | 10889 | 10495 | 394 |

## The failures

1. 374 are old printed files: the 362 of part 5, in 78 of the 96 records, and the 12 of part 1.  Commit 9741787af corrected the clauses that read a constant more than once.  Since then the original compiler prints other platforms.  The new files are printed on the branch `code/readers`, 1a003d4ae, where these tests pass.
   - The platforms of the 78 records were compared with the ones on `code/readers`.  In 77, `platform.vglp` and `interface.glp` are the same, and `platform.glp` differs only by the guard `ground(Id?)`, which `code/readers` adds.
   - Chess differs from its old record by the same correction.  On `code/readers` Chess has also a new program for its rules.
   - Children, Feeds, Knowledge, Liquid Cooperative and Secure Friendship fail in every file, since `cascade.sh` stops at the old platform of their plays.  Their platforms are the ones of `code/readers` too.
2. 4 are tests of networking that need IPv6, which the container does not have.
3. 16 are the four simulations of CSSN of 2026-10-25, four tests each.  They fail on main too, and need a new run.

The original compiler prints the records of Section CAS.  The checks of IVMAT's compiler are not in the suite.

## Three notes on the run

- Part 3 is the second run.  In the first, `flutter pub get` changed three `analysis_options.yaml`, so by the rule of the suite it was invalid.
- In part 5 the first 49 records ran one after the other.  The last 47 ran side by side in four clones, each by the text of Section CAS for one record.
- Three records of part 5 ran twice, Single-Person Company, Trading Company and Workers' Cooperative: Code T51 changed a file of the clone during their first run, so by the rule of the suite it was invalid.
