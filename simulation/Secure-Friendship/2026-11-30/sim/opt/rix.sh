#!/bin/bash
# rix.sh <platform.glp> <out.glp>: on top of spart.sh, (1) ready_cands reads which attempts were answered
# no or readied, and the count of commits, from lists made once per own_cond, not by a scan of all the
# records for each record; (2) the unready classes are kept without duplicates as they are found,
# not deduplicated afterwards (local experiment).
perl -0pe '
s/ready_cands1\(R\?, R\?, vs\(V\?, Sh\?\), St\?, \[\], Cs, St1\)\./ready_index(R?, Ix), ready_cands1(R?, Ix?, vs(V?, Sh?), St?, [], Cs, St1)./ or die 1;
s/procedure ready_cands1\(Recs\?, Recs\?, VS\?, St\?, Cands\?, Cands, St\)\./RIx ::= ri(Attempts, Attempts, Integer).\nprocedure ready_index(Recs?, RIx).\nready_index(R, ri(A?, D?, M?)) :- ground(R?) | rx_ans(R?, A), rx_rdd(R?, D), commits_of(R?, M).\n\nprocedure rx_ans(Recs?, Attempts).\nrx_ans([], []).\nrx_ans([answered(At, no) | Rs], [At? | A?]) :- rx_ans(Rs?, A).\nrx_ans([_ | Rs], A?) :- otherwise | rx_ans(Rs?, A).\n\nprocedure rx_rdd(Recs?, Attempts).\nrx_rdd([], []).\nrx_rdd([readied(At) | Rs], [At? | D?]) :- rx_rdd(Rs?, D).\nrx_rdd([_ | Rs], D?) :- otherwise | rx_rdd(Rs?, D).\n\nprocedure rx_dc(RIx?, Attempt?, YesNo).\nrx_dc(ri(A, _, _), At, B?) :- mem(At?, A?, B).\n\nprocedure rx_rd(RIx?, Attempt?, YesNo).\nrx_rd(ri(_, D, _), At, B?) :- mem(At?, D?, B).\n\nprocedure rx_m(RIx?, Integer).\nrx_m(ri(_, _, M), M?).\n\nprocedure ready_cands1(Recs?, RIx?, VS?, St?, Cands?, Cands, St)./ or die 2;
s/mem\(answered\(At\?, no\), R\?, Dc\), mem\(readied\(At\?\), R\?, Rd\), v_kn\(V\?, Kv\)/rx_dc(R?, At?, Dc), rx_rd(R?, At?, Rd), v_kn(V?, Kv)/ or die 3;
s/neg\(Own\?, Other\), mem\(readied\(At\?\), R\?, Rd\), neg\(Rd\?, Nr\), commits_of\(R\?, M\), since/neg(Own?, Other), rx_rd(R?, At?, Rd), neg(Rd?, Nr), rx_m(R?, M), since/ or die 4;
s/ur_list\(R\?, R\?, Id\?, Ur0\), dedup\(Ur0\?, Ur1\), ur_named/ur_list(R?, R?, Id?, Ur1), ur_named/ or die 5;
s/procedure ur_keep\(YesNo\?, Class\?, Stream\(Class\)\?, Stream\(Class\)\)\.\nur_keep\(yes, C, Ur, \[C\? \| Ur\?\]\)\.\nur_keep\(no, _, Ur, Ur\?\)\./procedure ur_keep(YesNo?, Class?, Stream(Class)?, Stream(Class)).\nur_keep(yes, C, Ur, Ur1?) :- ground(C?), ground(Ur?) | mem(C?, Ur?, In), ur_add(In?, C?, Ur?, Ur1).\nur_keep(no, _, Ur, Ur?).\n\nprocedure ur_add(YesNo?, Class?, Stream(Class)?, Stream(Class)).\nur_add(yes, _, Ur, Ur?).\nur_add(no, C, Ur, [C? | Ur?])./ or die 6;
' "$1" > "$2"
