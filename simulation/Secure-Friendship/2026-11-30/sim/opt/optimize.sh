#!/bin/bash
# optimize.sh <platform.glp> <out.glp>: the printed canonical platform of Secure Friendship (GLP PR 144/145,
# cascade/Secure-Friendship/platform.glp) with the ten local optimisations applied, in order.  Each
# leaves what an agent decides unchanged and only stops it recomputing what it already knows:
#   memo.sh     a class's info is looked up by the class itself before the linear cache search
#   memo2.sh    the opening (every act the agent could open) is kept while its atoms are unchanged
#   unready.sh  the classes its records keep unready are listed once per own step, not per part
#   lazy.sh     a part's domain is tested only where the opening may be proposed, its readiness only
#               where the domain holds; the hat of the atoms is made once
#   ready.sh    the same for ready_cands: one hat, the class looked up only where the domain holds
#   pdom.sh     each part's domain is kept with the opening, for the atoms it was tested over
#   fast.sh     unready classes kept with their names; ready_cands' domains kept with the opening
#   gate.sh     unlocked and no-prior-start tested once per own step, not once per opening
#   spart.sh    same_part's binding, marked people and spec made once per class and per part
#   rix.sh      ready_cands reads answered/readied/commits from lists made once; no dedup pass
set -e
H="$(cd "$(dirname "$0")" && pwd)"; T=$(mktemp -d)
cp "$1" $T/p0.glp; i=0
for s in memo memo2 unready lazy ready pdom fast gate spart rix; do
  bash "$H/$s.sh" $T/p$i.glp $T/p$((i+1)).glp; i=$((i+1))
done
cp $T/p$i.glp "$2"; rm -rf $T
