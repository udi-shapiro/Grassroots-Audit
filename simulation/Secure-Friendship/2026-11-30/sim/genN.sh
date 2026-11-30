#!/bin/bash
# genN.sh <persons> '<state losses>' '<identity losses>' <hours> <seed>: prints the sGLP source of a
# simulation of Secure Friendship as GLP PR 144 and 145 have it (cascade/Secure-Friendship), the
# faults injected by the run (sfrec-sim/tap.sh, FAULTS), not by the persons.
#
#   <persons>  N persons, p01 ... pN, on a ring: each plans to befriend the two on each side and
#              names the next, the previous and the one after the next its identity custodians,
#              threshold 2;
#   <identity losses>  each loser p<k> has a new identity q<k>, whose agent starts at the loss.
#
# Each person reads its own view and acts on it: it establishes its identity, meets those it plans
# to befriend and its custodians, names its custodians and fixes its identity record, then, six
# times an hour on average: first a vouch asked of it and not yet given; else 14 in 20 the whole
# checkpoint, one act, to a random friend (opt/ship.sh carries her list in it and heals), as the
# Implementation pragma has the app do at random times;
# and 6 in 20 a befriending of a planned friend, or, when none is left, a checkpoint.  Stage A:
# no Restore friend (GSG heals through checkpoints only).  A state-lost person establishes again.
# Everyone approves whatever it is asked.
N=$1; CR=$2; LO=$3; HOURS=$4; SEED=$5
CS="${GLP:?set GLP to your GLP checkout}/programs/sglp/cssn/CSSN_sglp.glp"
KEEP=" cs_app cs_pick cs_length cs_nth cs_without cs_mem cs_first_missing cs_first_missing1 cs_pick_or_nothing cs_friends cs_has_identity cs_knows_atoms cs_say "
CENSUS=$(awk -v N=$N -v CR="$CR" -v LO="$LO" 'function k(i) { i = (i - 1 + N) % N + 1; return sprintf("p%02d", i) }
BEGIN { split(CR, c, " "); for (i in c) cr[c[i] + 0] = 1; nl = split(LO, l, " "); for (i = 1; i <= nl; i++) lo[l[i] + 0] = i
  out = ""
  for (i = 1; i <= N; i++) { f = (i in cr) ? "crash" : (i in lo) ? "lose" : "none"; sp = (i in lo) ? sprintf("[q%02d]", i) : "[]"
    out = out sprintf("%s      person(%s, person, [friends([%s, %s, %s, %s]), custodians([%s, %s, %s]), threshold(2), fault(%s), spare(%s), of([])])", (i > 1 ? ",\n" : ""), k(i), k(i + 1), k(i - 1), k(i + 2), k(i - 2), k(i + 1), k(i - 1), k(i + 2), f, sp) }
  for (j = 1; j <= nl; j++) { i = l[j] + 0
    out = out sprintf(",\n      person(q%02d, newid, [friends([]), custodians([%s, %s, %s]), threshold(2), fault(none), spare([]), of([%s])])", i, k(i + 1), k(i - 1), k(i + 2), k(i)) }
  print out }')
cat <<H
%% ---------------------------------------------------------------------------
%% The sGLP source of a simulation of Secure Friendship (GLP PR 144, 145), printed by
%% genN.sh $N '$CR' '$LO' $HOURS $SEED, over cascade/Secure-Friendship.  See genN.sh.
%% CSSN's helpers (programs/sglp/cssn/CSSN_sglp.glp) are copied as they stand, renamed cs_ to sf_.
%% ---------------------------------------------------------------------------

exported procedure source(SglpTerms).
source([
   type('SfAttr', [friends('List'('Key')), custodians('List'('Key')), threshold('Integer'), fault('Constant'), spare('List'('Key')), of('List'('Key'))]),
   type('Person', [person('Key', 'Constant', 'List'('SfAttr'))]),
   type('CsPick', [pick('Key'), nothing]),
   type('CsKeys1', [['Key' | 'List'('Key')]]),

   %% THE CENSUS.
   decl(sf_census(dual('Integer'), 'List'('Person'))),
   clause(sf_census(var('_'), [
$CENSUS]), [], []),

   %% CSSN's helpers, as they stand.
H
awk -v keep="$KEEP" '{ if (match($0, /^   (decl|clause)\(cs_[a-z0-9_]+\(/)) { n = substr($0, RSTART, RLENGTH); sub(/^   (decl|clause)\(/, "", n); sub(/\($/, "", n); if (index(keep, " " n " ")) print } }' $CS | sed "s/cs_/sf_/g"
cat <<'M'

   %% What a person holds and plans.
   decl(sf_last_view(dual('List'('Output')), 'List'('Atom'))),
   clause(sf_last_view([], []), [], []),
   clause(sf_last_view([view(var('_'), var('As'), var('_'), var('_'), var('_')) | var('_')], var('As?')), [], []),
   clause(sf_last_view([var('_') | var('L')], var('As?')), [otherwise], [sf_last_view(var('L?'), var('As'))]),
   %% A friend whose identity another vouches to be replaced (Bob holds a statement for her) is not
   %% picked for a checkpoint or a restore: her machine is gone.
   decl(sf_live_friends(dual('List'('Atom')), 'List'('Key'))),
   clause(sf_live_friends(var('A'), var('F?')), [ground(var('A?'))], [sf_friends(var('A?'), var('F0')), sf_replaced(var('A?'), var('R')), sf_minus(var('F0?'), var('R?'), var('F'))]),
   decl(sf_replaced(dual('List'('Atom')), 'List'('Key'))),
   clause(sf_replaced([], []), [], []),
   clause(sf_replaced([holds_statement(var('_'), var('_'), var('X')) | var('As')], [var('X?') | var('R?')]), [], [sf_replaced(var('As?'), var('R'))]),
   clause(sf_replaced([var('_') | var('As')], var('R?')), [otherwise], [sf_replaced(var('As?'), var('R'))]),
   decl(sf_minus(dual('List'('Key')), dual('List'('Key')), 'List'('Key'))),
   clause(sf_minus(var('F'), [], var('F?')), [], []),
   clause(sf_minus(var('F'), [var('X') | var('Xs')], var('O?')), [], [sf_without(var('F?'), var('X?'), var('F1')), sf_minus(var('F1?'), var('Xs?'), var('O'))]),
   decl(sf_fixed(dual('List'('Atom')), 'YesNo')),
   clause(sf_fixed([], no), [], []),
   clause(sf_fixed([fixed | var('_')], yes), [], []),
   clause(sf_fixed([var('_') | var('As')], var('R?')), [otherwise], [sf_fixed(var('As?'), var('R'))]),
   decl(sf_custs(dual('List'('Atom')), 'List'('Key'))),
   clause(sf_custs([], []), [], []),
   clause(sf_custs([custodian(var('Q')) | var('As')], [var('Q?') | var('Qs?')]), [], [sf_custs(var('As?'), var('Qs'))]),
   clause(sf_custs([var('_') | var('As')], var('Qs?')), [otherwise], [sf_custs(var('As?'), var('Qs'))]),
   decl(sf_vouchers(dual('List'('Atom')), 'List'('Key'))),
   clause(sf_vouchers([], []), [], []),
   clause(sf_vouchers([received_vouch(var('C'), var('_')) | var('As')], [var('C?') | var('Cs?')]), [], [sf_vouchers(var('As?'), var('Cs'))]),
   clause(sf_vouchers([var('_') | var('As')], var('Cs?')), [otherwise], [sf_vouchers(var('As?'), var('Cs'))]),
   decl(sf_plan(dual('List'('SfAttr')), 'List'('Key'))),
   clause(sf_plan(var('As'), var('Pl?')), [ground(var('As?'))], [sf_attr_friends(var('As?'), var('F')), sf_attr_custs(var('As?'), var('C')), sf_app(var('F?'), var('C?'), var('Pl'))]),
   decl(sf_attr_friends(dual('List'('SfAttr')), 'List'('Key'))),
   clause(sf_attr_friends([], []), [], []),
   clause(sf_attr_friends([friends(var('F')) | var('_')], var('F?')), [], []),
   clause(sf_attr_friends([var('_') | var('As')], var('F?')), [otherwise], [sf_attr_friends(var('As?'), var('F'))]),
   decl(sf_attr_custs(dual('List'('SfAttr')), 'List'('Key'))),
   clause(sf_attr_custs([], []), [], []),
   clause(sf_attr_custs([custodians(var('F')) | var('_')], var('F?')), [], []),
   clause(sf_attr_custs([var('_') | var('As')], var('F?')), [otherwise], [sf_attr_custs(var('As?'), var('F'))]),
   decl(sf_attr_threshold(dual('List'('SfAttr')), 'Integer')),
   clause(sf_attr_threshold([], 2), [], []),
   clause(sf_attr_threshold([threshold(var('K')) | var('_')], var('K?')), [], []),
   clause(sf_attr_threshold([var('_') | var('As')], var('K?')), [otherwise], [sf_attr_threshold(var('As?'), var('K'))]),
   decl(sf_attr_fault(dual('List'('SfAttr')), 'Constant')),
   clause(sf_attr_fault([], none), [], []),
   clause(sf_attr_fault([fault(var('F')) | var('_')], var('F?')), [], []),
   clause(sf_attr_fault([var('_') | var('As')], var('F?')), [otherwise], [sf_attr_fault(var('As?'), var('F'))]),
   decl(sf_attr_spare(dual('List'('SfAttr')), 'List'('Key'))),
   clause(sf_attr_spare([], []), [], []),
   clause(sf_attr_spare([spare(var('F')) | var('_')], var('F?')), [], []),
   clause(sf_attr_spare([var('_') | var('As')], var('F?')), [otherwise], [sf_attr_spare(var('As?'), var('F'))]),
   decl(sf_attr_of(dual('List'('SfAttr')), 'List'('Key'))),
   clause(sf_attr_of([], []), [], []),
   clause(sf_attr_of([of(var('F')) | var('_')], var('F?')), [], []),
   clause(sf_attr_of([var('_') | var('As')], var('F?')), [otherwise], [sf_attr_of(var('As?'), var('F'))]),
   decl(sf_request(dual('Slot'('Request')), dual('Request'))),
   clause(sf_request(slot(var('V?')), var('V')), [], []),

   %% Vouch requests, records of friends of friends, vouches received and friends learned.
   type('SfAsk', [ask('Key', 'Key')]),
   type('SfAskPick', [one('Key', 'Key'), noask]),
   decl(sf_asks(dual('List'('Atom')), 'List'('SfAsk'))),
   clause(sf_asks([], []), [], []),
   clause(sf_asks([asked(var('W'), var('X')) | var('As')], [ask(var('W?'), var('X?')) | var('Qs?')]), [], [sf_asks(var('As?'), var('Qs'))]),
   clause(sf_asks([var('_') | var('As')], var('Qs?')), [otherwise], [sf_asks(var('As?'), var('Qs'))]),
   decl(sf_voucheds(dual('List'('Atom')), 'List'('SfAsk'))),
   clause(sf_voucheds([], []), [], []),
   clause(sf_voucheds([vouched(var('W'), var('X')) | var('As')], [ask(var('W?'), var('X?')) | var('Qs?')]), [], [sf_voucheds(var('As?'), var('Qs'))]),
   clause(sf_voucheds([var('_') | var('As')], var('Qs?')), [otherwise], [sf_voucheds(var('As?'), var('Qs'))]),
   decl(sf_ask_mem(dual('Key'), dual('Key'), dual('List'('SfAsk')), 'YesNo')),
   clause(sf_ask_mem(var('_'), var('_'), [], no), [], []),
   clause(sf_ask_mem(var('W'), var('X'), [ask(var('W1'), var('X1')) | var('_')], yes), ['=?='(var('W?'), var('W1?')), '=?='(var('X?'), var('X1?'))], [true]),
   clause(sf_ask_mem(var('W'), var('X'), [var('_') | var('Vs')], var('R?')), [otherwise], [sf_ask_mem(var('W?'), var('X?'), var('Vs?'), var('R'))]),
   decl(sf_first_new(dual('List'('SfAsk')), dual('List'('SfAsk')), 'SfAskPick')),
   clause(sf_first_new([], var('_'), noask), [], []),
   clause(sf_first_new([ask(var('W'), var('X')) | var('As')], var('Vs'), var('P?')), [ground(var('W?')), ground(var('X?')), ground(var('Vs?'))], [sf_ask_mem(var('W?'), var('X?'), var('Vs?'), var('M')), sf_first_new2(var('M?'), var('W?'), var('X?'), var('As?'), var('Vs?'), var('P'))]),
   decl(sf_first_new2(dual('YesNo'), dual('Key'), dual('Key'), dual('List'('SfAsk')), dual('List'('SfAsk')), 'SfAskPick')),
   clause(sf_first_new2(yes, var('_'), var('_'), var('As'), var('Vs'), var('P?')), [], [sf_first_new(var('As?'), var('Vs?'), var('P'))]),
   clause(sf_first_new2(no, var('W'), var('X'), var('_'), var('_'), one(var('W?'), var('X?'))), [], []),
   %% sf_recs(Atoms?, Q?, Cs): the friends of Q the person records, records_friend(Q, C).
   decl(sf_recs(dual('List'('Atom')), dual('Key'), 'List'('Key'))),
   clause(sf_recs([], var('_'), []), [], []),
   clause(sf_recs([records_friend(var('Q1'), var('C')) | var('As')], var('Q'), [var('C?') | var('Cs?')]), ['=?='(var('Q1?'), var('Q?')), ground(var('Q?'))], [sf_recs(var('As?'), var('Q?'), var('Cs'))]),
   clause(sf_recs([var('_') | var('As')], var('Q'), var('Cs?')), [otherwise], [sf_recs(var('As?'), var('Q?'), var('Cs'))]),
   %% sf_learned(Atoms?, Ds): the friends of the lost identity a new identity has learned of.
   decl(sf_learned(dual('List'('Atom')), 'List'('Key'))),
   clause(sf_learned([], []), [], []),
   clause(sf_learned([learned_friend(var('_'), var('_'), var('D')) | var('As')], [var('D?') | var('Ds?')]), [], [sf_learned(var('As?'), var('Ds'))]),
   clause(sf_learned([var('_') | var('As')], var('Ds?')), [otherwise], [sf_learned(var('As?'), var('Ds'))]),

   %% THE PERSON.
   person(citizen),
   binds('Request', citizen_request),
   binds('Approval', citizen_approval),
   decl(citizen_request('Request', dual('Person'), dual('Integer'))),
   clause(citizen_request(var('R?'), person(var('Me'), var('_'), var('As')), var('S')), [], [seen(var('L')), sf_menu(var('Me?'), var('As?'), var('L?'), var('S?'), slot(var('R')))]),
   decl(citizen_approval(dual('Approval'), dual('Person'), dual('Integer'))),
   %% SPM's SGSG:1: Alice and Bob become friends only once each has sealed an identity record: a person
   %% approves a befriending only once its own identity record is fixed (the opener befriends only then).
   clause(citizen_approval(approval(var('Ak'), var('_'), var('A?')), var('_'), var('_')), [], [seen(var('L')), sf_last_view(var('L?'), var('Atoms')), sf_approve(var('Ak?'), var('Atoms?'), var('Y')), rated(sf_say(slot(var('A')), var('Y?')), rate(24, hour))]),
   decl(sf_approve(dual('Asking'), dual('List'('Atom')), 'YesNo')),
   clause(sf_approve(attempt(var('_'), var('_'), var('_'), befriend(var('_'), var('_')), var('_')), var('Atoms'), var('Y?')), [], [sf_fixed(var('Atoms?'), var('Y'))]),
   clause(sf_approve(var('_'), var('_'), yes), [otherwise], []),
   decl(sf_menu(dual('Key'), dual('List'('SfAttr')), dual('List'('Output')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_menu(var('Me'), var('As'), var('L'), var('S'), slot(var('W?'))), [], [sf_last_view(var('L?'), var('Atoms')), sf_menu1(var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_menu1(dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_menu1(var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('As?')), ground(var('Me?'))], [sf_has_identity(var('Atoms?'), var('Id')), sf_step1(var('Id?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_step1(dual('YesNo'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_step1(no, var('_'), var('Me'), var('_'), var('_'), slot(var('W?'))), [], [rated(sf_request(slot(var('W')), propose(establish(var('Me?')))), rate(24, hour))]),
      %% the one to meet is drawn at random among those planned and not yet met, so that one who never answers
   %% (a lost identity) does not keep the person from meeting the others.
   clause(sf_step1(yes, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('As?')), ground(var('S?'))], [sf_knows_atoms(var('Atoms?'), var('Kw')), sf_plan(var('As?'), var('Pl')), sf_minus(var('Pl?'), var('Kw?'), var('Ms')), sf_pick_or_nothing(var('Ms?'), var('S?'), var('Q')), random(var('S?'), 1000, var('_'), var('S1')), sf_step2(var('Q?'), var('Atoms?'), var('Me?'), var('As?'), var('S1?'), slot(var('W')))]),
   decl(sf_step2(dual('CsPick'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_step2(pick(var('Q')), var('_'), var('Me'), var('_'), var('_'), slot(var('W?'))), [], [rated(sf_request(slot(var('W')), propose(acquaint(var('Me?'), var('Q?')))), rate(24, hour))]),
   clause(sf_step2(nothing, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?'))], [sf_fixed(var('Atoms?'), var('Fx')), sf_step3(var('Fx?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_step3(dual('YesNo'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_step3(no, var('Atoms'), var('Me'), var('As'), var('_'), slot(var('W?'))), [ground(var('As?'))], [sf_custs(var('Atoms?'), var('Cu')), sf_attr_custs(var('As?'), var('Pc')), sf_first_missing(var('Pc?'), var('Cu?'), var('C')), sf_step3b(var('C?'), var('Me?'), slot(var('W')))]),
   clause(sf_step3(yes, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [], [random(var('S?'), 20, var('X'), var('S1')), rated(sf_steady(var('X?'), var('Atoms?'), var('Me?'), var('As?'), var('S1?'), slot(var('W'))), rate(6, hour))]),
   decl(sf_step3b(dual('CsPick'), dual('Key'), dual('Slot'('Request')))),
   clause(sf_step3b(pick(var('C')), var('Me'), slot(var('W?'))), [], [rated(sf_request(slot(var('W')), propose(name_custodian(var('Me?'), var('C?')))), rate(24, hour))]),
   clause(sf_step3b(nothing, var('Me'), slot(var('W?'))), [], [rated(sf_request(slot(var('W')), propose(identity_record(var('Me?'), 2, 4))), rate(24, hour))]),
   %% sf_steady(X?, ...): first a vouch asked of the person and not yet given; else, X in 1..20:
   %% 14 an item of the checkpoint to a random friend (GSG, Algorithm 4: Restore is its direct heal, then
   %% a friendship, a custodian or the threshold), 6 a befriending, else an item of a checkpoint.
   decl(sf_steady(dual('Integer'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_steady(var('X'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?'))], [sf_asks(var('Atoms?'), var('Ak')), sf_voucheds(var('Atoms?'), var('Vd')), sf_first_new(var('Ak?'), var('Vd?'), var('P')), sf_steady0(var('P?'), var('X?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   %% sf_steady0: a vouch asked first; else the checkpoint to a new friend, one sent no checkpoint yet (no
   %% sent_threshold note for it): that checkpoint is the record a new friend gets, in one act; else as before.
   decl(sf_steady0(dual('SfAskPick'), dual('Integer'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_steady0(one(var('W1'), var('X1')), var('X'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [], [sf_steady1(one(var('W1?'), var('X1?')), var('X?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   clause(sf_steady0(noask, var('X'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?'))], [sf_live_friends(var('Atoms?'), var('Fr0')), sf_fixed(var('Atoms?'), var('Fx')), sf_if_fixed(var('Fx?'), var('Fr0?'), var('Fr')), sf_sent_th(var('Atoms?'), var('Sd')), sf_first_missing(var('Fr?'), var('Sd?'), var('Q')), sf_steady2(var('Q?'), var('X?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_if_fixed(dual('YesNo'), dual('List'('Key')), 'List'('Key'))),
   clause(sf_if_fixed(yes, var('F'), var('F?')), [], []),
   clause(sf_if_fixed(no, var('_'), []), [], []),
   decl(sf_steady2(dual('CsPick'), dual('Integer'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_steady2(pick(var('Q')), var('_'), var('_'), var('Me'), var('_'), var('_'), slot(propose(checkpoint(var('Q?'), var('Me?'))))), [], []),
   clause(sf_steady2(nothing, var('X'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [], [sf_steady1(noask, var('X?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   %% sf_sent_th(Atoms?, Qs): those the person has sent its threshold, sent_threshold(Q, N).
   decl(sf_sent_th(dual('List'('Atom')), 'List'('Key'))),
   clause(sf_sent_th([], []), [], []),
   clause(sf_sent_th([sent_threshold(var('Q'), var('_')) | var('As')], [var('Q?') | var('Qs?')]), [], [sf_sent_th(var('As?'), var('Qs'))]),
   clause(sf_sent_th([var('_') | var('As')], var('Qs?')), [otherwise], [sf_sent_th(var('As?'), var('Qs'))]),
   decl(sf_steady1(dual('SfAskPick'), dual('Integer'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_steady1(one(var('W1'), var('X1')), var('_'), var('_'), var('Me'), var('_'), var('_'), slot(propose(vouch(var('Me?'), var('W1?'), var('X1?'))))), [], []),
   clause(sf_steady1(noask, var('X'), var('Atoms'), var('Me'), var('_'), var('S'), slot(var('W?'))), ['=<'(var('X?'), 13), ground(var('Atoms?')), ground(var('S?'))], [sf_live_friends(var('Atoms?'), var('Fr')), sf_ckgo(var('Fr?'), var('Atoms?'), var('Me?'), var('S?'), slot(var('W')))]),
   %% X 14: one time in two an end of friendship with a random friend (the person befriends again later, as
   %% planned, so epochs climb: 1, 2, 3, ...), else a checkpoint.
   clause(sf_steady1(noask, 14, var('Atoms'), var('Me'), var('_'), var('S'), slot(var('W?'))), [ground(var('Atoms?'))], [random(var('S?'), 2, var('Y'), var('S1')), sf_live_friends(var('Atoms?'), var('Fr')), sf_unf(var('Y?'), var('Fr?'), var('Atoms?'), var('Me?'), var('S1?'), slot(var('W')))]),
   clause(sf_steady1(noask, var('X'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), ['>'(var('X?'), 14), ground(var('Atoms?'))], [sf_friends(var('Atoms?'), var('Fr')), sf_attr_friends(var('As?'), var('Pf')), sf_first_missing(var('Pf?'), var('Fr?'), var('Q')), sf_bf(var('Q?'), var('Atoms?'), var('Me?'), var('S?'), slot(var('W')))]),
   decl(sf_unf(dual('Integer'), dual('List'('Key')), dual('List'('Atom')), dual('Key'), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_unf(1, var('Fr'), var('_'), var('Me'), var('S'), slot(var('W?'))), [], [sf_pick_or_nothing(var('Fr?'), var('S?'), var('Q')), sf_unf1(var('Q?'), var('Me?'), slot(var('W')))]),
   clause(sf_unf(2, var('Fr'), var('Atoms'), var('Me'), var('S'), slot(var('W?'))), [], [sf_ckgo(var('Fr?'), var('Atoms?'), var('Me?'), var('S?'), slot(var('W')))]),
   decl(sf_unf1(dual('CsPick'), dual('Key'), dual('Slot'('Request')))),
   clause(sf_unf1(pick(var('Q')), var('Me'), slot(propose(unfriend(var('Me?'), var('Q?'))))), [], []),
   clause(sf_unf1(nothing, var('Me'), slot(propose(establish(var('Me?'))))), [], []),
   %% sf_ckp(Q?, Y?, ...): to friend Q, Y of 1..6: 1, 5 and 6 Restore (the direct heal, in every checkpoint of
   %% GSG's Algorithm 4, so half the items), 2 a friendship, 3 a custodian, 4 the threshold.
   decl(sf_ckp(dual('CsPick'), dual('Integer'), dual('List'('Atom')), dual('Key'), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_ckp(nothing, var('_'), var('_'), var('Me'), var('_'), slot(propose(establish(var('Me?'))))), [], []),
   clause(sf_ckp(pick(var('Q')), 1, var('_'), var('Me'), var('_'), slot(propose(restore(var('Q?'), var('Me?'))))), [], []),
   clause(sf_ckp(pick(var('Q')), 2, var('Atoms'), var('Me'), var('S'), slot(var('W?'))), [ground(var('Q?')), ground(var('Atoms?'))], [sf_friends(var('Atoms?'), var('Fr')), sf_without(var('Fr?'), var('Q?'), var('Fr2')), sf_pick_or_nothing(var('Fr2?'), var('S?'), var('F')), sf_ckt(var('F?'), var('Q?'), var('Me?'), slot(var('W')))]),
   clause(sf_ckp(pick(var('Q')), 3, var('Atoms'), var('Me'), var('S'), slot(var('W?'))), [], [sf_custs(var('Atoms?'), var('Cu')), sf_pick_or_nothing(var('Cu?'), var('S?'), var('C')), sf_ckr(var('C?'), var('Q?'), var('Me?'), slot(var('W')))]),
   clause(sf_ckp(pick(var('Q')), 4, var('_'), var('Me'), var('_'), slot(propose(checkpoint_threshold(var('Q?'), var('Me?'), 2)))), [], []),
   clause(sf_ckp(pick(var('Q')), var('Y'), var('_'), var('Me'), var('_'), slot(propose(restore(var('Q?'), var('Me?'))))), ['>'(var('Y?'), 4)], []),
   decl(sf_ckt(dual('CsPick'), dual('Key'), dual('Key'), dual('Slot'('Request')))),
   clause(sf_ckt(pick(var('F')), var('Q'), var('Me'), slot(propose(checkpoint_tell(var('Q?'), var('Me?'), var('F?'))))), [], []),
   clause(sf_ckt(nothing, var('Q'), var('Me'), slot(propose(restore(var('Q?'), var('Me?'))))), [], []),
   decl(sf_ckr(dual('CsPick'), dual('Key'), dual('Key'), dual('Slot'('Request')))),
   clause(sf_ckr(pick(var('C')), var('Q'), var('Me'), slot(propose(checkpoint_record(var('Q?'), var('Me?'), var('C?'))))), [], []),
   clause(sf_ckr(nothing, var('Q'), var('Me'), slot(propose(restore(var('Q?'), var('Me?'))))), [], []),
   %% sf_ckgo(Fr?, ...): the whole checkpoint, one act, to a friend drawn at random (opt/ship.sh carries the list).
   decl(sf_ckgo(dual('List'('Key')), dual('List'('Atom')), dual('Key'), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_ckgo(var('Fr'), var('_'), var('Me'), var('S'), slot(var('W?'))), [], [random(var('S?'), 1000, var('_'), var('S1')), sf_pick_or_nothing(var('Fr?'), var('S1?'), var('Q')), sf_ckall(var('Q?'), var('Me?'), slot(var('W')))]),
   decl(sf_ckall(dual('CsPick'), dual('Key'), dual('Slot'('Request')))),
   clause(sf_ckall(pick(var('Q')), var('Me'), slot(propose(checkpoint(var('Q?'), var('Me?'))))), [], []),
   clause(sf_ckall(nothing, var('Me'), slot(propose(establish(var('Me?'))))), [], []),
   %% sf_bf(Q?, ...): befriend a planned friend not yet a friend; where there is none, an item of a checkpoint.
   decl(sf_bf(dual('CsPick'), dual('List'('Atom')), dual('Key'), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_bf(pick(var('Q')), var('_'), var('Me'), var('_'), slot(propose(befriend(var('Me?'), var('Q?'))))), [], []),
   clause(sf_bf(nothing, var('Atoms'), var('Me'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('S?'))], [sf_live_friends(var('Atoms?'), var('Fr')), sf_ckgo(var('Fr?'), var('Atoms?'), var('Me?'), var('S?'), slot(var('W')))]),

   %% THE NEW IDENTITY: its agent starts at the loss.  It establishes, meets the custodians of the
   %% lost identity, asks each to vouch (Replace), presents the vouches it holds to those it knows,
   %% meets the friends it learns of, and otherwise acts as a person.
   person(newid),
   binds('Request', newid_request),
   binds('Approval', newid_approval),
   decl(newid_request('Request', dual('Person'), dual('Integer'))),
   clause(newid_request(var('R?'), person(var('Me'), var('_'), var('As')), var('S')), [], [seen(var('L')), sf_nmenu(var('Me?'), var('As?'), var('L?'), var('S?'), slot(var('R')))]),
   decl(newid_approval(dual('Approval'), dual('Person'), dual('Integer'))),
   clause(newid_approval(approval(var('_'), var('_'), var('A?')), var('_'), var('_')), [], [rated(sf_say(slot(var('A')), yes), rate(24, hour))]),
   decl(sf_nmenu(dual('Key'), dual('List'('SfAttr')), dual('List'('Output')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nmenu(var('Me'), var('As'), var('L'), var('S'), slot(var('W?'))), [], [sf_last_view(var('L?'), var('Atoms')), sf_nmenu1(var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nmenu1(dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nmenu1(var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('As?')), ground(var('Me?'))], [sf_has_identity(var('Atoms?'), var('Id')), sf_nstep1(var('Id?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nstep1(dual('YesNo'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nstep1(no, var('_'), var('Me'), var('_'), var('_'), slot(var('W?'))), [], [rated(sf_request(slot(var('W')), propose(establish(var('Me?')))), rate(24, hour))]),
   clause(sf_nstep1(yes, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('As?'))], [sf_knows_atoms(var('Atoms?'), var('Kw')), sf_attr_custs(var('As?'), var('Pc')), sf_first_missing(var('Pc?'), var('Kw?'), var('Q')), sf_nstep2(var('Q?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nstep2(dual('CsPick'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nstep2(pick(var('Q')), var('_'), var('Me'), var('_'), var('_'), slot(var('W?'))), [], [rated(sf_request(slot(var('W')), propose(acquaint(var('Me?'), var('Q?')))), rate(24, hour))]),
   clause(sf_nstep2(nothing, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [], [random(var('S?'), 3, var('X'), var('S1')), rated(sf_nstep3(var('X?'), var('Atoms?'), var('Me?'), var('As?'), var('S1?'), slot(var('W'))), rate(12, hour))]),
   %% sf_nstep3(X?, ...), X of 1..3: 1 asking a custodian not yet vouching, 2 presenting a vouch, 3 meeting a
   %% friend learned of; else, or where there is none, as a person.
   decl(sf_nstep3(dual('Integer'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nstep3(1, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [], [sf_nstep3a(var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   clause(sf_nstep3(2, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?'))], [sf_vouchers(var('Atoms?'), var('Vs0')), sf_length(var('Vs0?'), var('N')), sf_nstep3g(var('N?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   clause(sf_nstep3(3, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?'))], [sf_learned(var('Atoms?'), var('Ds')), sf_knows_atoms(var('Atoms?'), var('Kw')), sf_first_missing(var('Ds?'), var('Kw?'), var('D')), sf_nmeet(var('D?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   clause(sf_nstep3(var('X'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), ['>'(var('X?'), 3)], [sf_step2(nothing, var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nstep3a(dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nstep3a(var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('As?')), ground(var('S?'))], [sf_vouchers(var('Atoms?'), var('Vs')), sf_attr_custs(var('As?'), var('Pc')), sf_minus(var('Pc?'), var('Vs?'), var('Ms')), sf_pick_or_nothing(var('Ms?'), var('S?'), var('C')), sf_attr_of(var('As?'), var('Of')), sf_nask(var('C?'), var('Of?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   %% Alice' shows her vouches only once she holds as many as the threshold, 2 (GSG, Algorithm 6: announce at |V| >= threshold); before, she asks custodians.
   decl(sf_nstep3g(dual('Integer'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nstep3g(var('N'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), ['>='(var('N?'), 2)], [sf_nstep3b(var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   clause(sf_nstep3g(var('N'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), ['<'(var('N?'), 2)], [sf_nstep3a(var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nstep3b(dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nstep3b(var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [ground(var('Atoms?')), ground(var('As?')), ground(var('S?'))], [sf_vouchers(var('Atoms?'), var('Vs')), sf_knows_atoms(var('Atoms?'), var('Kw')), sf_pick_or_nothing(var('Vs?'), var('S?'), var('C')), random(var('S?'), 1000, var('_'), var('S2')), sf_npick2(var('C?'), var('Kw?'), var('S2?'), var('B'), var('C2')), sf_attr_of(var('As?'), var('Of')), sf_npresent(var('B?'), var('C2?'), var('Of?'), var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nask(dual('CsPick'), dual('List'('Key')), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nask(pick(var('C')), [var('Of')], var('_'), var('Me'), var('_'), var('_'), slot(propose(replace(var('C?'), var('Me?'), var('Of?'))))), [], []),
   clause(sf_nask(var('_'), var('_'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [otherwise], [sf_step2(nothing, var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   %% the one to present to: one Alicia knows, other than the voucher.
   decl(sf_npick2(dual('CsPick'), dual('List'('Key')), dual('Integer'), 'CsPick', 'CsPick')),
   clause(sf_npick2(pick(var('C')), var('Kw'), var('S'), var('B?'), pick(var('C?'))), [ground(var('C?'))], [sf_without(var('Kw?'), var('C?'), var('K2')), sf_pick_or_nothing(var('K2?'), var('S?'), var('B'))]),
   clause(sf_npick2(nothing, var('_'), var('_'), nothing, nothing), [], []),
   decl(sf_npresent(dual('CsPick'), dual('CsPick'), dual('List'('Key')), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_npresent(pick(var('B')), pick(var('C')), [var('Of')], var('_'), var('Me'), var('_'), var('_'), slot(propose(present(var('B?'), var('Me?'), var('C?'), var('Of?'))))), [], []),
   clause(sf_npresent(var('_'), var('_'), var('_'), var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [otherwise], [sf_step2(nothing, var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),
   decl(sf_nmeet(dual('CsPick'), dual('List'('Atom')), dual('Key'), dual('List'('SfAttr')), dual('Integer'), dual('Slot'('Request')))),
   clause(sf_nmeet(pick(var('D')), var('_'), var('Me'), var('_'), var('_'), slot(propose(acquaint(var('Me?'), var('D?'))))), [], []),
   clause(sf_nmeet(nothing, var('Atoms'), var('Me'), var('As'), var('S'), slot(var('W?'))), [], [sf_step2(nothing, var('Atoms?'), var('Me?'), var('As?'), var('S?'), slot(var('W')))]),

M
echo "   %% THE RUN."
echo "   run(sf_census, [mix(conduct, person, [share(citizen, 1.0)]), mix(rebirth, newid, [share(newid, 1.0)])], $HOURS, hour, $SEED)])."
