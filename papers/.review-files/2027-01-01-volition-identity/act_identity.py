"""Regression for the 1 January 2027 Unfriend clarification in #426.

Run with Python 3 and the mapper tools on PYTHONPATH:
  python3 act_identity.py Friendship.term Friendship.out

The input is the actual Digital Friendship map from the GLP REPL.
See review.md for the pinned roles and conflict check. No fixture contracts.
The assertions check the generated keys and guard alternatives. A separate
observer checks the effect of a commit on outstanding wills.
"""
import sys
from cvgi_steps import contract
from cvgi_run import World, Sigma

if not __debug__:
    raise SystemExit("Run with assertions enabled")
con = contract(sys.argv[1], sys.argv[2])
pair = frozenset(('alice','bob'))
sigma = Sigma(con, World(con, sorted(pair), []))


def ground(n, a, b):
    name = 'digital_friendship_' + str(n)
    assert con.acts[name]['tvars'] == ['Alice','Bob']
    head, people, key, env, src = sigma.act(name, ('f','t',(('c',a),('c',b))))
    assert people == pair
    assert len(head) == 2
    assert all(p == 'friend' and neg == (n == 2) for neg,_,p,_ in head)
    assert {env[x][1] for x in con.acts[name]['voters']} == pair
    return key, frozenset(env[x][1] for x in src['guards'])


keys = []
for n, rule in [(1,'Befriend'),(2,'Unfriend')]:
    key, a = ground(n,'alice','bob')
    other, b = ground(n,'bob','alice')
    assert key == other
    keys.append(key)
    guards = {a,b}
    assert guards == ({pair} if n == 1 else {frozenset([p]) for p in pair})
    # Hold the respective friendship preconditions fixed at their legal values.
    for willing in [set(),{'alice'},{'bob'},pair]:
        authorised = any(group <= willing for group in guards)
        assert authorised == (willing == pair if n == 1 else bool(willing))
    print(rule, 'one key, both voters, four authorisation cases passed')
assert keys[0] != keys[1]
