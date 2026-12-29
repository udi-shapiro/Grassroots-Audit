#!/bin/bash
# gate.sh <platform.glp> <out.glp>: on top of fast.sh, the parts of may_propose that do not depend on the
# opening (the agent unlocked, no prior start) are tested once per own_cond, and none of the openings
# is examined where they fail (local experiment).
perl -0pe '
s/op_cands\(Is, V, Cs\?\) :- ground\(V\?\) \| v_recs\(V\?, R\), v_id\(V\?, Id\), ur_list0\(R\?, Id\?, Ur\), op_cands1\(Is\?, V\?, Ur\?, Cs\)\./op_cands(Is, V, Cs?) :- ground(V?) | v_lockof(V?, L), unlocked(L?, B1), no_prior_start(V?, B2), and(B1?, B2?, G), op_cands_g(G?, Is?, V?, Cs).\n\nprocedure v_lockof(V?, Lock).\nv_lockof(v(_, _, L, _, _, _), L?).\n\nprocedure op_cands_g(YesNo?, OInfos?, V?, Cands).\nop_cands_g(no, _, _, []).\nop_cands_g(yes, Is, V, Cs?) :- ground(V?) | v_recs(V?, R), v_id(V?, Id), ur_list0(R?, Id?, Ur), op_cands1(Is?, V?, Ur?, Cs)./ or die 1;
s/may_propose\(I\?, V\?, B1\), part_cands00/may_propose_i(I?, V?, B1), part_cands00/ or die 2;
s/(\nprocedure part_cands00\()/\nprocedure may_propose_i(Info?, V?, YesNo).\nmay_propose_i(I, v(Id, _, _, R, _, Kn), B?) :- ground(I?), ground(R?) | no_question(I?, R?, R?, B2), info_q(I?, Q), first_unknown(Q?, Id?, Kn?, K), known_ok(K?, B3), and(B2?, B3?, B).\n$1/ or die 3;
' "$1" > "$2"
