"""PR 429, §8 (E). Run with Python 3 and a public GLP checkout at
d3145eb1ef001942dcf29978f4a90f788a336369 as the single argument.
Hand-coded projection for one DAO and proposal. No generated agents.
"""
from pathlib import Path
import hashlib
import sys

root = Path(sys.argv[1])
for path, expected in {
    "calculus/abstract/DAO/contract.txt": "cd84c419db7282bac0969641747ec069f72cbcf3",
    "calculus/digital/Digital-DAO/logic-pragmas.txt": "aee5dc0ba30f9d4e2e98fe7e6d722907c20c76b6",
    "calculus/digital/Digital-DAO/contract.txt": "6d3f93477b9c5dd4188ef4d0680d66d06f3556dc",
    "calculus/digital/Digital-Acquaintance/logic-pragmas.txt": "b49f99adb7279df0a174d32f0f6bb6874d295fe4",
    "cascade/DAO/full-schemas.txt": "75197ffb02cb758f97691b56795a2cc17a09af61"
}.items():
    raw = (root / path).read_bytes()
    assert hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == expected, path

# Digital DAO clauses 1–6. Four distinct persons with the required
# undertakings, meetings and consents. Alice is the steward throughout.
alice, bob, carol, dave = "ABCD"
known = {bob, carol, dave}  # Digital Acquaintance 1 with Alice
members = {alice}  # Found
holders = set()
votes = set()

def join(person):
    assert person in known and person not in members
    members.add(person)

def vote(person):
    assert person in members and person in holders and person not in votes
    votes.add(person)

def majority(m, v):
    return 2 * len(v) > len(m)

join(bob)
join(carol)
holders.add(alice)  # Propose own, fresh, undecided
for person in (bob, carol):
    assert person in members and person not in holders
    holders.add(person)  # Deliver proposal
vote(alice)
vote(bob)
assert alice in holders and majority(members, votes)
# Will Pass. There is no decision on the proposal in either order.
initial = members.copy(), votes.copy()

def replay(order):
    members.clear()
    votes.clear()
    members.update(initial[0])
    votes.update(initial[1])
    will = True
    trace = []
    for update in order:
        if update == "vote":
            vote(carol)
        else:
            assert update == "join"
            join(dave)
        condition = majority(members, votes)
        will = will and condition  # §8 (1), neither action is Pass
        trace.append((len(votes), len(members), condition, will))
    print(order, trace)
    return members.copy(), votes.copy(), will

forward = replay(("vote", "join"))
reverse = replay(("join", "vote"))
assert forward[:2] == reverse[:2] and forward[2] and not reverse[2]

# Arithmetic controls for one additional supporter and one new member.
# Membership and votes counted before either update, one abstainer needed.
bad = []
for n in range(1, 21):
    for yes in range(n):
        if 2*yes > n and 2*(yes+1) > n+1:
            if (2*(yes+1) > n) != (2*yes > n+1):
                bad.append((n, yes))
assert bad == [(n, (n+1)//2) for n in range(3, 21, 2)]
print("E failures (members, support)", bad)
