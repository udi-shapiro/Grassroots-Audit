"""IVMAT specialist, 1 January 2027. Refs #425, #429 and #430.
Use Python 3.9.6 with PYTHONHASHSEED=0 and GLP programs/vglp/cva/compiler
at 9aed10e7c08ca3b04951eca72a27e86ecc5368fc. Inputs from a prepared Digital tree.
The Identity, Acquaintance, Friendship and DAO logic pragmas matched GLP
d3145eb1ef001942dcf29978f4a90f788a336369 byte for byte. The Dart host used
for generation was the local export in #424 (967ac246ddbaf7469aceb1d2b1ca7be44efddcdd,
Dart 3.11.0). The REPL refused certification because of send_to_user;
the local goals nevertheless loaded and succeeded. No deployment.

For N in Acquaintance Friendship DAO
  python3 cvgi.py digital "Digital $N" --term > "$N.term"
  python3 cvgi_voters.py "$N.term" --why
  For the first line SET of "$N.term", load the above cvgi.glp in the
  GLP REPL, set :limit 2000000000, run voters(SET). followed by cvgi(SET).
  Capture the output as "$N.out". Only Introduce:Carol was a recipient.
  python3 cvgi.py digital "Digital $N" --recipient Introduce:Carol > "$N.cvgi"
  python3 cvgi_compare.py "$N.cvgi" "$N.out"
  python3 cvgi_check.py "$N.cvgi"

The direct conflict predicate is the project's Python checker applied to
the GLP-generated map. No assumption that #429 has been implemented.
The unmodified --term runner could not resolve the name 'acquaint'.
For scenarios use the textual labels from the matching Python mapping.
To repeat #425 on Friendship.out, in the check.py at audit commit
a49bdd6c5f68d23fe6b0b3a1f1ccb2216e6f5596, use the following input adapter
instead of constructing con from sys.argv[1] and resolve the scenario
with labels.named in place of con.named. Leave the observer unchanged.
    from cvgi_steps import contract
    labels = sim.Contract('Friendship.cvgi')
    con = contract('Friendship.term','Friendship.out')
"""
from cvgi_steps import contract
from cvgi_run import World, Sigma, Contract, SCENARIOS, run

friend = contract('Friendship.term', 'Friendship.out')
for n in ('digital_acquaintance_2', 'digital_friendship_1', 'digital_friendship_2'):
    guards = set(friend.source[n]['guards'])
    voters = set(friend.acts[n]['voters'])
    recs = set(friend.acts[n]['recs'])
    print(n, "guards", sorted(guards), "voters", sorted(voters), "recipients", sorted(recs))
    assert guards == ({'Alice'} if n=='digital_friendship_2' else {'Alice','Bob'})
    assert voters == {'Alice','Bob'}
    assert recs == ({'Carol'} if n=='digital_acquaintance_2' else set())
con = contract('DAO.term', 'DAO.out')
w = World(con, ['alice','bob','carol','dave'], [])
w.sig = Sigma(con, w)
def act(n, *args):
    return ('digital_dao_'+str(n), ('f','t',tuple(('c',a) for a in args)))
join = act(2,'dave','alice','delos')
for i,j in ((6,12),(8,13)):
    vote = act(i,'carol','alice','prop','delos')
    decision = act(j,'alice','prop','delos')
    for x,y,expected in ((vote,join,False),(vote,decision,True),(join,decision,True)):
        a,b = w.conflict('alice',x,y),w.conflict('alice',y,x)
        assert a == b == expected
        print(x[0],y[0],a,b)
    # DAO clauses 1-6, prefix in #430. Swap all ballots for against to test Reject.
    plus = {g[0]: {(p,args) for neg,u,p,args in w.sig.act(*g)[0] if u=='alice' and not neg}
            for g in [vote,join]}
    print(plus)
    assert len(plus[join[0]])==len(plus[vote[0]])==1
    assert {p for p,_ in plus[join[0]]} == {'listed'}
    sense='vote_for' if i==6 else 'vote_against'
    assert {p for p,_ in plus[vote[0]]} == {sense}
    # Evaluate majority and proposed rule (1) separately, not a full DAO protocol run.
    for first,second in ((vote,join),(join,vote)):
        counts={'listed':3, sense:2}
        willing=True
        trace=[]
        for delta in (first,second):
            for p,_ in plus[delta[0]]: counts[p]+=1
            willing = willing and 2*counts[sense] > counts['listed']
            trace.append((counts[sense],counts['listed'],willing))
        assert trace[-1] == (3,4,first==vote)
        print(sense,trace)

# Use names from the matching Python map for the stock scenarios.
# Execute GLP-generated rules, with no changes to source or transitions.
labels=Contract('Friendship.cvgi')
assert labels.acts.keys()==friend.acts.keys()
txt=next(l for l in friend.imps if l['rule']=='Undertake')['head'][0][3][1][1]
for scenario in ('friends','three'):
    sc=SCENARIOS[scenario]
    sc=dict(sc,acts=[(labels.named(a,[]),t) for a,t in sc['acts']])
    for seed in range(1,11):
        counts,fails,state=run(friend,sc,seed,500,txt,{})
        assert not fails, (scenario,seed,fails[:1])
    print(scenario, '10 runs passed')
