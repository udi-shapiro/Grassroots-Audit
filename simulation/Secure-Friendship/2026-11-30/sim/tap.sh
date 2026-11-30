#!/bin/bash
# tap.sh <harness.glp>: run by run.sh as NET_TAP, in the run's own directory.
# 1. Logs every message delivered, entry(T, 0, net, recv(To, Cargo)).
# 2. Seats the agents through seat2/7 (fault2.glp.in), with several faults
#    from FAULTS: "<key>:state:<mean>" or "<key>:identity:<mean>[:<newkey>]",
#    separated by spaces; mean seconds, the time an Erlang of 8 stages.
H=$1; D=$(dirname "$H"); HERE="$(cd "$(dirname "$0")" && pwd)"
perl -0pi -e '
s/    network\(Keys\?, Seats\?\)\./    network(Keys?, Seats?, Mon?, Log?)./;
s/procedure network\(Stream\(Key\)\?, Stream\(Seat\(Output\)\)\?\)\.\nnetwork\(Ks, Ss\) :- ground\(Ks\?\) \|/procedure network(Stream(Key)?, Stream(Seat(Output))?, MutualRef?, MutualRef?).\nnetwork(Ks, Ss, Mon, Log) :- ground(Ks?) |/;
s/    tree\(1, N\?, SKs\?, Net\?, Ins, \[\]\),/    tree(1, N?, SKs?, Net?, Ins, [], Mon?, Log?),/;
s/    agents\(SSs\?, Ins\?, Merges\)\./    plan(Ts),\n    agents(SSs?, Ins?, Merges, Ts?)./;
s/procedure agents\(Stream\(Seat\(Output\)\)\?, Stream\(Stream\(Net\)\)\?, MwmInput\(Net\)\)\.\nagents\(\[seat\(K, Asks\?, Thr\?\)\|Ss\], \[In\|Ins\], \[merge\(Out\?\)\|Ms\?\]\) :-\n    seat_agent\(K\?, In\?, Out, Thr, Asks\),\n    agents\(Ss\?, Ins\?, Ms\)\.\nagents\(\[\], \[\], \[\]\)\./procedure agents(Stream(Seat(Output))?, Stream(Stream(Net))?, MwmInput(Net), Stream(Tk)?).\nagents([seat(K, Asks?, Thr?)|Ss], [In|Ins], [merge(Out?)|Ms?], Ts) :-\n    seat2(K?, In?, Out, Thr, Asks, Ts?, Ts1),\n    agents(Ss?, Ins?, Ms, Ts1?).\nagents([], [], [], _)./;
s/procedure tree\(Integer\?, Integer\?, Stream\(Key\)\?, Stream\(Net\)\?,\n               Stream\(Stream\(Net\)\), Stream\(Stream\(Net\)\)\?\)\./procedure tree(Integer?, Integer?, Stream(Key)?, Stream(Net)?,\n               Stream(Stream(Net)), Stream(Stream(Net))?, MutualRef?, MutualRef?)./;
s/tree\(Lo, Hi, Ks, Ms, \[In\?\|Rest\?\], Rest\) :-\n    Lo\? =:= Hi\?, ground\(Ks\?\) \|\n    nth_key\(Lo\?, Ks\?, K\),\n    leaf\(Ms\?, K\?, In\)\./tree(Lo, Hi, Ks, Ms, [In?|Rest?], Rest, Mon, Log) :-\n    Lo? =:= Hi?, ground(Ks?) |\n    nth_key(Lo?, Ks?, K),\n    leaf(Ms?, K?, In, Mon?, Log?)./;
s/tree\(Lo, Hi, Ks, Ms, Ins\?, Rest\) :-/tree(Lo, Hi, Ks, Ms, Ins?, Rest, Mon, Log) :-/;
s/    tree\(Lo\?, Mid\?, Ks\?, L\?, Ins, Ins1\?\),\n    tree\(Mid1\?, Hi\?, Ks\?, R\?, Ins1, Rest\?\)\./    tree(Lo?, Mid?, Ks?, L?, Ins, Ins1?, Mon?, Log?),\n    tree(Mid1?, Hi?, Ks?, R?, Ins1, Rest?, Mon?, Log?)./;
s/procedure leaf\(Stream\(Net\)\?, Key\?, Stream\(Net\)\)\.\nleaf\(\[msg\(To, C\)\|Ms\], K, \[msg\(To\?, C\?\)\|In\?\]\) :- To\? =\?= K\? \| leaf\(Ms\?, K\?, In\)\.\nleaf\(\[msg\(To, _\)\|Ms\], K, In\?\) :- To\? =\?\\= K\? \| leaf\(Ms\?, K\?, In\)\.\nleaf\(\[\], _, \[\]\)\./procedure leaf(Stream(Net)?, Key?, Stream(Net), MutualRef?, MutualRef?).\nleaf([msg(To, C)|Ms], K, [msg(To?, C?)|In?], Mon, Log) :- To? =?= K?, ground(C?), ground(K?) |\n    stream_append(time(T), Mon?, _),\n    stream_append(entry(T?, 0, net, recv(K?, C?)), Log?, _),\n    leaf(Ms?, K?, In, Mon?, Log?).\nleaf([msg(To, _)|Ms], K, In?, Mon, Log) :- To? =?\\= K? | leaf(Ms?, K?, In, Mon?, Log?).\nleaf([], _, [], _, _)./;
' "$H"
for p in "seat2(K?, In?, Out, Thr, Asks, Ts?, Ts1)" "plan(Ts)" "leaf(Ms?, K?, In, Mon?, Log?)." "stream_append(entry(T?, 0, net"; do
  grep -qF "$p" "$H" || { echo "tap.sh: not patched: $p" >&2; exit 2; }
done
if grep -q '^exported procedure agent(Peer?, Stream(Net)?, Stream(Net), Stream(Output), List(Atom)?,' "$D/platform.glp"; then
    ENV0='[], '; ENV1='[state_loss], '
else ENV0=''; ENV1=''; fi
sed -e "s/@ENV0@/$ENV0/; s/@ENV1@/$ENV1/" "$HERE/fault2.glp.in" >> "$H"
# plan/1 from FAULTS
{ echo; echo "procedure plan(Stream(Tk))."
  heads=""; body=""; i=0
  for f in ${FAULTS:-}; do
    i=$((i+1)); IFS=: read -r k kind mean nk <<< "$f"; rate=$(awk -v m="$mean" 'BEGIN { printf "%.8f", 8 / m }')
    case "$kind" in
      state) body="$body erlang(8, $rate, A$i),"; heads="$heads${heads:+, }tk($k, loses(restarts), A$i?)" ;;
      identity) if [ -n "$nk" ]; then body="$body erlang(8, $rate, A$i), copies2(A$i?, A${i}a, A${i}b),"; heads="$heads${heads:+, }tk($k, loses(none), A${i}a?), tk($nk, newid, A${i}b?)"
                else body="$body erlang(8, $rate, A$i),"; heads="$heads${heads:+, }tk($k, loses(none), A$i?)"; fi ;;
      *) echo "tap.sh: fault kind $kind" >&2; exit 2 ;;
    esac
  done
  if [ -z "$heads" ]; then echo "plan([])."; else echo "plan([$heads]) :- ${body%,}."; fi
} >> "$H"
