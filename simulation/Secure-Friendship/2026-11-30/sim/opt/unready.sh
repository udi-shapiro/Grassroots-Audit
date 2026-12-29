#!/bin/bash
# unready.sh <platform.glp> <out.glp>: computes, once per own_cond, the classes the agent's records
# keep unready (unable without ready, own unmet not since met), instead of scanning all records for
# each part of each opening; and may_propose once per opening, not once per part (local experiment).
perl -0pe '
s/procedure op_cands\(Infos\?, V\?, Cands\)\.\nop_cands\(\[\], _, \[\]\)\.\nop_cands\(\[I \| Is\], V, Cs\?\) :- ground\(I\?\), ground\(V\?\) \| v_id\(V\?, Id\), info_parts\(I\?, Pts\), opening_parts\(Pts\?, Id\?, Ps\), part_cands\(Ps\?, I\?, V\?, Cs1\), op_cands\(Is\?, V\?, Cs2\), app\(Cs1\?, Cs2\?, Cs\)\.\n\nprocedure part_cands\(Classes\?, Info\?, V\?, Cands\)\.\npart_cands\(\[\], _, _, \[\]\)\.\npart_cands\(\[P \| Ps\], I, V, Cs\?\) :- ground\(P\?\), ground\(I\?\), ground\(V\?\) \| may_propose\(I\?, V\?, B1\), v_id\(V\?, Id\), v_ms\(V\?, S\), part_dom\(P\?, Id\?, S\?, B2\), and\(B1\?, B2\?, B12\), v_recs\(V\?, R\), recs_unready\(R\?, I\?, P\?, Id\?, U\), neg\(U\?, Nu\), and\(B12\?, Nu\?, B\), part_cands\(Ps\?, I\?, V\?, Cs1\), keep_pcand\(B\?, I\?, P\?, none, Cs1\?, Cs\)\./procedure op_cands(Infos?, V?, Cands).
op_cands(Is, V, Cs?) :- ground(V?) | v_recs(V?, R), v_id(V?, Id), ur_list0(R?, Id?, Ur), op_cands1(Is?, V?, Ur?, Cs).

procedure op_cands1(Infos?, V?, Stream(Class)?, Cands).
op_cands1([], _, _, []).
op_cands1([I | Is], V, Ur, Cs?) :- ground(I?), ground(V?), ground(Ur?) | v_id(V?, Id), info_parts(I?, Pts), opening_parts(Pts?, Id?, Ps), part_cands0(Ps?, I?, V?, Ur?, Cs1), op_cands1(Is?, V?, Ur?, Cs2), app(Cs1?, Cs2?, Cs).

procedure part_cands0(Classes?, Info?, V?, Stream(Class)?, Cands).
part_cands0([], _, _, _, []).
part_cands0([P | Ps], I, V, Ur, Cs?) :- ground(I?), ground(V?) | may_propose(I?, V?, B1), part_cands([P? | Ps?], I?, V?, Ur?, B1?, Cs).

procedure part_cands(Classes?, Info?, V?, Stream(Class)?, YesNo?, Cands).
part_cands([], _, _, _, _, []).
part_cands([P | Ps], I, V, Ur, B1, Cs?) :- ground(P?), ground(I?), ground(V?), ground(Ur?), ground(B1?) | v_id(V?, Id), v_ms(V?, S), part_dom(P?, Id?, S?, B2), and(B1?, B2?, B12), unready_in(Ur?, I?, P?, U), neg(U?, Nu), and(B12?, Nu?, B), part_cands(Ps?, I?, V?, Ur?, B1?, Cs1), keep_pcand(B?, I?, P?, none, Cs1?, Cs).

procedure ur_list0(Recs?, Peer?, Stream(Class)).
ur_list0(R, Id, Ur?) :- ground(R?) | ur_list(R?, R?, Id?, Ur0), dedup(Ur0?, Ur).

procedure ur_list(Recs?, Recs?, Peer?, Stream(Class)).
ur_list([], _, _, []).
ur_list([unable(B, Q) | Rs], R, Id, Ur?) :- ground(B?), ground(Q?), ground(R?) | attempt_class(B?, C), mem(ready(B?, Q?), R?, Rd), neg(Rd?, K), ur_list(Rs?, R?, Id?, Ur1), ur_keep(K?, C?, Ur1?, Ur).
ur_list([unmet(B, N) | Rs], R, Id, Ur?) :- ground(B?), integer(N?), ground(R?), ground(Id?) | attempt_class(B?, C), attempt_id(B?, J), same(J?, Id?, Own), any_ready(R?, B?, Rd), commits_of(R?, M), since(M?, N?, Sn), or(Rd?, Sn?, Ok), neg(Ok?, Nk), and(Own?, Nk?, K), ur_list(Rs?, R?, Id?, Ur1), ur_keep(K?, C?, Ur1?, Ur).
ur_list([_ | Rs], R, Id, Ur?) :- otherwise | ur_list(Rs?, R?, Id?, Ur).

procedure ur_keep(YesNo?, Class?, Stream(Class)?, Stream(Class)).
ur_keep(yes, C, Ur, [C? | Ur?]).
ur_keep(no, _, Ur, Ur?).

procedure unready_in(Stream(Class)?, Info?, Class?, YesNo).
unready_in([], _, _, no).
unready_in([C | Cs], I, P, U?) :- ground(C?), ground(I?), ground(P?) | part_of_same(I?, C?, P?, Sm), unready_in1(Sm?, Cs?, I?, P?, U).

procedure unready_in1(YesNo?, Stream(Class)?, Info?, Class?, YesNo).
unready_in1(yes, _, _, _, yes).
unready_in1(no, Cs, I, P, U?) :- unready_in(Cs?, I?, P?, U)./ or die "opc";
' "$1" > "$2"
