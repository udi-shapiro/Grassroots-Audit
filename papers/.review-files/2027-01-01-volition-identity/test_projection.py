"""Exercise the printed CVGI contract in the reference simulator at 5c182138c.
Pass output from cvgi.glp for friendship.term, encounters.term and pair.term.
Start with an empty World. Check every generated rule taken using Sigma.step.
"""
from cvgi_steps import contract
from cvgi_run import World, Sigma, candidates, attempt_of, ground, act_of

A, B = "alice", "bob"
E = "digital_encounters_7"
def atom(x):
    return ("c", x)

def tup(*args):
    return ("f", "t", tuple(map(atom, args)))

def load(file):
    c = contract(file + ".term", file + ".out")
    w = World(c, [A, B], [])
    w.sig = Sigma(c, w)
    print(file, len(c.imps), "generated implications")
    return c, w

def controls():
    c, w = load("friendship")
    for rule in ("digital_friendship_1", "digital_friendship_2"):
        a = w.sig.act(rule, tup(A, B))
        b = w.sig.act(rule, tup(B, A))
        guards = lambda act: {act[3][x][1] for x in act[4]["guards"]}
        print(rule, "equal keys", a[2] == b[2], "equal guards", guards(a) == guards(b))
        assert a[2] == b[2]
        assert (guards(a) == guards(b)) == rule.endswith("_1")
    c, w = load("pair")
    args = dict(Alice=A, Bob=B, Carol="carol")
    def act(rule, values):
        return w.sig.act(rule, tup(*(values[v] for v in c.acts[rule]["tvars"])))
    r = act("redeem", args)
    s = act("swap", dict(args, Carol=B, Dave="carol", Type="coin", Other="coin", Sum="1", Total="1"))
    print("Redeem/Swap", len(r[0]), "literals, equal heads and participants", r[:2] == s[:2],
          "keys", r[2][0], s[2][0])
    assert len(r[0]) == 5 and r[:2] == s[:2] and r[2] != s[2]

def encounter():
    c, w = load("encounters")
    sig = w.sig
    assert c.acts[E]["tvars"] == ["Alice", "Bob", "Spot"]
    taken = []
    def enabled(rule):
        for imp in c.imps:
            if imp["rule"] == rule:
                for head, parts, vol, env in w.instances(imp, "vgtpc"):
                    yield imp, head, vol, env

    def fire(rule, name=None, args=None, owner=None):
        for imp, head, vol, env in enabled(rule):
            if owner is not None and head[0][1] != owner:
                continue
            if rule in ("Propose", "Attempt") and act_of(imp, env) != (name, tup(*args)):
                continue
            if rule == "Decide":
                if imp["case"] != "commit":
                    continue
                key = attempt_of(imp)[2]
                if (key[1][1], ground(key[2], env)) != (name, tup(*args)):
                    continue
            before = sig.value()
            w.take(head, vol, bool(imp["guards"]))
            after = sig.value()
            err = sig.step(before, after, imp, env)
            assert err is None, (rule, name, args, err)
            if rule == "Decide" and name == E:
                # Negative control on the identical transition and label.
                # Change only the interpreted pre-state by withholding Bob's will.
                reduced = (before[0], before[1] - {(B, wkey)})
                reason = sig.step(reduced, after, imp, env)
                assert reason and "not willed for bob" in reason, reason
                print("Control rejected", reason)
            taken.append(rule)
            return
        raise AssertionError((rule, name, args, owner, len(taken)))

    def authorise(p, name, args):
        # Consider only the Willing candidates returned for the given act.
        # Add one enabled will for p. Do not preload other candidates.
        assert not w.W
        for q, v in inputs(name, args):
            if q != p:
                continue
            w.W.add((q, v))
            if any(True for _ in enabled("Willing")):
                fire("Willing", owner=p)
                assert not w.W
                return
            w.W.clear()
        raise AssertionError(("no Willing", p, name, args))

    def inputs(name, args):
        sc = dict(persons=[A, B], meets=[], acts=[(name, args)])
        return [(p, v) for p, v, rule in candidates(c, w, sc) if rule == "Willing"]

    def local(name, *args):
        authorise(args[0], name, args)
        for rule in ("Propose", "Attempt", "Decide"):
            fire(rule, name, args)

    # Protocol inception and meetings.
    sc = dict(persons=[A, B], meets=[(A, B)], acts=[])
    for rule in ("Undertake", "Meet"):
        for p, v, r in candidates(c, w, sc):
            if r == rule:
                w.W.add((p, v))
        fire(rule, owner=A)
        fire(rule, owner=B)
        assert not w.W
    for p in (A, B):
        for n in ("digital_identity_0", "digital_time_0", "digital_encounters_0"):
            local(n, p)
        local("digital_time_1", p, "1")
        local("digital_encounters_3", p, "east", "1")
        local("digital_encounters_5", p)

    east, west = (A, B, "east"), (A, B, "west")
    first, second = inputs(E, east), inputs(E, west)
    assert first and first == second
    ekey = sig.act(E, tup(*east))[2]
    wkey = sig.act(E, tup(*west))[2]
    assert ekey == wkey
    print("Encounter east/west", len(first), "identical candidate wills, equal keys")
    start = sig.value()[0]
    assert sig.ready(start, E, tup(*east)) is None
    assert sig.ready(start, E, tup(*west))
    for p in (A, B):
        authorise(p, E, east)
    assert sig.value()[1] == {(A, ekey), (B, ekey)}
    print(len(taken), "Both will Encounter from the east candidates")
    for p in (A, B):
        local("digital_time_2", p, "2", "1")
        local("digital_encounters_4", p, "west", "2", "east")
    moved, wishes = sig.value()
    assert sig.ready(moved, E, tup(*east))
    assert sig.ready(moved, E, tup(*west)) is None
    assert wishes == {(A, ekey), (B, ekey)}
    print(len(taken), "Both at west, no new Encounter will")
    for rule in ("Propose", "Attempt", "Communicate", "Vote", "Communicate", "Decide"):
        fire(rule, E, west)
    final, wishes = sig.value()
    assert not wishes
    for p, q in ((A, B), (B, A)):
        assert ("encountered", (atom(q),)) in final[p]
    print(len(taken), "West commit accepted by Sigma.step, both wills removed")
    print("Counts exclude the additions of protocol-level wills to World.W.")
    print("Generated rules in order:", " ".join(taken))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    controls()
    encounter()
