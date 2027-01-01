"""Compare two interpretations of a will on tiny ground acts.

python3 act_identity.py
python3 act_identity.py /path/to/GLP/programs/vglp/cva/compiler

The optional check calls the Python reference mapper and simulator on
synthetic records in their 5c182138c format. No contract files are needed.
Only use a trusted checkout. This is a focused comparison, not a runtime test.
"""
import sys
from types import SimpleNamespace as NS


def friendship(rule, x, y):
    pair = frozenset((x, y))
    head = frozenset((rule == "Unfriend", a, "friend", b)
                     for a, b in ((x, y), (y, x)))
    guards = pair if rule == "Befriend" else frozenset([x])
    # Only the equality-relevant variation is modelled.
    return ("Friendship", rule, pair, head, frozenset(), guards, frozenset())


def named(g):
    return g[1:4]


def remaining(wills, key):
    return {(p, i) for p, i in wills if i != key}


def compare():
    a, b = "alice", "bob"
    f, r = (friendship("Befriend", x, y) for x, y in ((a, b), (b, a)))
    u, v = (friendship("Unfriend", x, y) for x, y in ((a, b), (b, a)))
    assert f == r and named(f) == named(r)
    assert u != v and named(u) == named(v)
    # Same schematic rule, different body-only values. This is a key test.
    g = ("Test", "Mark", (a,), ("marked",), ("ticket", 1), (a,), ())
    h = g[:4] + (("ticket", 2),) + g[5:]
    assert g != h and named(g) == named(h)
    assert named(g) != named((g[0], "OtherRule") + g[2:])
    assert not remaining({(a, named(u)), (b, named(v))}, named(u))
    assert remaining({(a, u), (b, v)}, u) == {(b, v)}
    print("After Alice's Unfriend: remaining wills, named = 0, exact = 1 (Bob)")
    print("Befriend symmetry, distinct rules and body-only difference checked")


def reference(path):
    sys.path.insert(0, path)
    import cvgi
    from cvgi_run import Sigma
    for name, neg, guards in [("Befriend", False, ["X", "Y"]),
                              ("Unfriend", True, ["X"])]:
        roles = ["X", "Y"]
        head = [(neg, "friend", ("X", "Y")), (neg, "friend", ("Y", "X"))]
        case = dict(C=name, fixed={}, ags=roles, tvars=roles,
                    agentnames=roles, H=head, Q=guards)
        substitutions = cvgi.Mapping.same_volition(None, case, case)
        assert len(substitutions) == 2, substitutions
        assert ({}, {"X": "Y", "Y": "X"}) in substitutions
        literals = [(None, sign, pred, tuple(("v", x) for x in args))
                    for sign, pred, args in head]
        contract = NS(source={name: dict(head=literals, agents=roles, guards=guards)},
                      acts={name: dict(tvars=roles)}, of_volition={name: name},
                      reflexive=lambda pred: False)
        def key(a, b):
            t = ("f", "pair", (("c", a), ("c", b)))
            return Sigma.act(NS(con=contract), name, t)[2]
        assert key("alice", "bob") == key("bob", "alice")
        print(name, "mapper matches both orders, simulator keys equal")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    compare()
    if len(sys.argv) == 2:
        reference(sys.argv[1])
