#!/bin/bash
# ship.sh <platform.glp> <out.glp>: a checkpoint carries the sender's whole list in one act (ship.glp beside
# this script): the opener of checkpoint(Bob, Alice) puts her friends, custodians and threshold into the
# commit it sends, and the receiver adopts what is missing, with the direct heal after a state loss.
set -e
H="$(cd "$(dirname "$0")" && pwd)"
perl -0pe '
s/(commit_app\(I, At, Id, app\(S, K, _, R\), Ss\?, app\(S1\?, K\?, unlocked, R1\?\)\) :- ground\(I\?\), ground\(At\?\), ground\(Id\?\), ground\(R\?\)) \| (attempt_class\(At\?, P\), chose_of\(R\?, At\?, W\), apply_part\(P\?, Id\?, S\?, W\?, S1\), chose_of\(R\?, At\?, W2\), info_q\(I\?, Q\), )tell\(Q\?, Id\?, outcome\(At\?, commit\(W2\?\)\), Ss\)/$1, ground(S?) | $2attempt_class(At?, P5), ship_out(P5?, Id?, S?, W2?, W3), tell(Q?, Id?, outcome(At?, commit(W3?)), Ss)/ or die "commit_app";
s/(outcome_app\(I, At, commit\(W\), Id, _, _, app\(S, K, L, R\), \[\], app\(S1\?, K\?, L1\?, R1\?\)\) :- ground\(I\?\), ground\(At\?\), ground\(R\?\) \| attempt_class\(At\?, P\), )apply_part\(P\?, Id\?, S\?, W\?, S1\)/$1ship_split(W?, W1, Gs), apply_part(P?, Id?, S?, W1?, S0), attempt_class(At?, P5), ship_in(P5?, Id?, Gs?, S0?, S1)/ or die "outcome_app";
' "$1" > "$2"
cat "$H/ship.glp" >> "$2"
# the sender's notes: commit_app's own new state S1 gets ship_notes
perl -0pi -e 's/(commit_app\(I, At, Id, app\(S, K, _, R\), Ss\?, app\()S1\?(, K\?, unlocked, R1\?\)\) :- ground\(I\?\), ground\(At\?\), ground\(Id\?\), ground\(R\?\), ground\(S\?\) \| attempt_class\(At\?, P\), chose_of\(R\?, At\?, W\), apply_part\(P\?, Id\?, S\?, W\?, S1\),)/$1S9?$2 attempt_class(At?, P9), ship_notes(P9?, Id?, S?, S1?, S9),/ or die "notes"' "$2"
# both lists at once: the other party's list in its vote yes (ship_vote), adopted by the opener at the
# commit (ship_back); the other party notes what its vote gave at the outcome (ship_notes)
perl -0pi -e '
s/(vote_yes_app\(At, Id, app\(S, K, _, R\), \[to\(I\?, vote\(At\?, V\?\)\)\], app\(S\?, K\?, held\(At\?\), \[voted\(At\?, yes\) \| R\?\]\)\) :- ground\(At\?\), ground\(S\?\), ground\(Id\?\) \| attempt_id\(At\?, I\), attempt_class\(At\?, C\), readings_of\(C\?, Id\?, S\?, Ws\), attempt_class\(At\?, C2\), held_of_me\(C2\?, Id\?, S\?, Gs\), )yes_vote\(Gs\?, Ws\?, V\)/$1attempt_class(At?, C8), ship_vote(C8?, Id?, S?, Gs?, Gs8), yes_vote(Gs8?, Ws?, V)/ or die "vote";
s/(commit_app\(I, At, Id, app\(S, K, _, R\), Ss\?, app\()S9\?(, K\?, unlocked, R1\?\)\) :- [^\n]*?ship_notes\(P9\?, Id\?, S\?, S1\?, S9\),)/$1S10?$2 attempt_class(At?, P10), ship_back(P10?, At?, Id?, R?, S9?, S10),/ or die "back";
s/(ship_split\(W\?, W1, Gs\), apply_part\(P\?, Id\?, S\?, W1\?, S0\), attempt_class\(At\?, P5\), )ship_in\(P5\?, Id\?, Gs\?, S0\?, S1\)/$1ship_in(P5?, Id?, Gs?, S0?, S7), attempt_class(At?, P6), ship_notes(P6?, Id?, S?, S7?, S1)/ or die "vnotes";
s/(outcome_app\(I, At, commit\(W\), Id, _, _, app\(S, K, L, R\), \[\], app\(S1\?, K\?, L1\?, R1\?\)\) :- ground\(I\?\), ground\(At\?\), ground\(R\?\)) \|/$1, ground(S?) |/ or die "guard";
' "$2"
# epochs and the rename: at the opener the epoch is set (or Alice renamed to Alicia) before the other's
# list is adopted, and shipped in the commit; at the other party, ship_recv sets it before the list.
perl -0pi -e '
s/(commit_app\(I, At, Id, app\(S, K, _, R\), Ss\?, app\()S10\?/$1S12?/ or die "ep_head";
s/ship_back\(P10\?, At\?, Id\?, R\?, S9\?, S10\)/attempt_class(At?, P11), ship_epval(P11?, At?, Id?, S?, R?, V1), attempt_class(At?, P12), ship_epo(P12?, V1?, Id?, S9?, S11), ship_back(P10?, At?, Id?, R?, S11?, S12)/ or die "ep_back";
s/ship_out\(P5\?, Id\?, S\?, W2\?, W3\)/ship_out(P5?, Id?, S?, W2?, W3a), attempt_class(At?, P14), ship_epval(P14?, At?, Id?, S?, R?, V2), ship_epw(V2?, W3a?, W3)/ or die "ep_out";
s/ship_in\(P5\?, Id\?, Gs\?, S0\?, S7\)/ship_recv(P5?, Id?, Gs?, S0?, S7)/ or die "ep_recv";
' "$2"
# epochs shown: epoch(X, E) and rec_epoch(Y, X, E) are atoms of the views (sim.sh adds them to the
# interface's Atom type too)
perl -0pi -e '
s/^(Atom ::= identity ; [^\n]*)\.$/$1 ; epoch(Peer, Integer) ; rec_epoch(Peer, Peer, Integer)./m or die "atom";
s/(\natom_of\(_, unshown\) :- otherwise \| true\.)/\natom_of(g(epoch, [p(V1), n(V2)]), shown(epoch(V1?, V2?))).\natom_of(g(rec_epoch, [p(V1), p(V2), n(V3)]), shown(rec_epoch(V1?, V2?, V3?))).$1/ or die "atom_of";
' "$2"
