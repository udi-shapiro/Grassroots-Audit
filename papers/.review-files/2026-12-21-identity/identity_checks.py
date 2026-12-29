"""Small checks for Maths #42, 21 Dec 2026. Run python3 identity_checks.py.

Direct finite models of the printed rules. No compiler or TeX parser.
The positive fragment uses two people, their designated proxies, Identity,
Acquaintance, Friendship and Digital Proxy. Introduce needs a third person.
We quotient symmetric Acquaint and Befriend by their identical effects and
guards. Unfriend has two different guards for one volition. Counts below
are of distinct enabled volitions and their successors, not act labels.
"""
from collections import deque
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

people = ("a", "b")
proxy = {x: "m" + x for x in people}
paired = {m: x for x, m in proxy.items()}
mu = {"DI": "I", "DA": "A", "DF": "F", "DA.knows": "A.knows",
      "DF.friend": "F.friend"}


def project(state):
    out = set()
    for owner, pred, value in state:
        if pred in ("proxy", "proxy_of"):
            continue
        if owner in paired and (pred, value) == ("u", "DP"):
            continue
        person = paired.get(owner, owner)
        out.add((person, "u", mu[value]) if pred == "u"
                else (person, mu[pred], value))
    return frozenset(out)


def represented(state, x):
    return (x, "proxy", proxy[x]) in state


# Codes Ix, Ax, Fx and K, B, U denote matched pairs of volitions.
# Ix has participants {x,mx} in Digital and {x} after projection.
events = {kind + p: (p,) for p in people for kind in "IAF"}
events.update({e: people for e in "KBU"})


def successors(state, wills, digital):
    out = {}
    name = "D" if digital else ""
    place = proxy if digital else {x: x for x in people}
    def u(p, k):
        return (place[p], "u", name + k)
    def fire(e, adds=(), deletes=()):
        ps = events[e]
        approvals = [(x, e) in wills for x in ps]
        if not (any(approvals) if e == "U" else all(approvals)):
            return
        if digital and any(represented(state, x) == (e == "I" + x) for x in ps):
            return
        if set(adds) & state or not set(deletes) <= state:
            return
        out[e] = ((state - set(deletes)) | set(adds),
                  frozenset(w for w in wills if w[1] != e))
    for p in people:
        if digital:
            m = proxy[p]
            fire("I" + p, {(p, "proxy", m), (m, "proxy_of", p),
                           u(p, "I"), (m, "u", "DP")})
        else:
            fire("I" + p, {u(p, "I")})
        if u(p, "I") in state:
            fire("A" + p, {u(p, "A")})
            if u(p, "A") in state:
                fire("F" + p, {u(p, "F")})
    def pair(pred):
        return {(place[p], name + pred, q) for p, q in (people, people[::-1])}
    knows, friends = pair("A.knows"), pair("F.friend")
    if all(u(p, "A") in state for p in people):
        fire("K", knows)
    if all(u(p, "F") in state for p in people):
        if knows <= state:
            fire("B", friends)
        fire("U", deletes=friends)
    return out


def finite_check():
    start = (frozenset(), frozenset())
    seen, queue = {start}, deque([start])
    taken = 0
    while queue:
        state, wills = queue.popleft()
        alpha = project(state)
        for x in people:
            assert represented(state, x) == ((x, "u", "I") in alpha)
            assert represented(state, x) == ((proxy[x], "u", "DP") in state)
        dig = successors(state, wills, True)
        abstract = successors(alpha, wills, False)
        assert dig.keys() == abstract.keys()
        nxt = []
        for e, (new, rest) in dig.items():
            assert (project(new), rest) == abstract[e]
            nxt.append((new, rest))
            taken += 1
        # Will has no readiness test. Unwill needs only the existing will.
        for e, ps in events.items():
            for p in ps:
                if (p, e) in wills or represented(state, p) or e == "I" + p:
                    nxt.append((state, wills ^ {(p, e)}))
        for pair in nxt:
            if pair not in seen:
                seen.add(pair)
                queue.append(pair)
    print("Two-person fragment:", len(seen), "states,", taken, "enabled volition steps")


def ward_counterexample():
    # P contains person a and nonperson w. Proxy ma is outside P.
    # Start after Will(Appoint), Act(Appoint).
    state, wills = successors(frozenset(), {("a", "Ia")}, True)["Ia"]
    assert represented(state, "a") and not wills
    contracts = {"DI": "I", "DA": "A", "DW": "W"}
    domain = set(contracts) | {"DP"}
    # Instantiate Ward:3 with each contract value. Every volition is over P.
    def intent(k):
        return (frozenset({"a", "w"}), ("w", "u", k))
    choices = {intent(k) for k in domain}
    assert len(choices) == 4
    assert {v[1][2] for v in choices if v[1][2] not in contracts} == {"DP"}
    # Any assignment of DP to an existing target identifies two distinct wills.
    for image in contracts.values():
        extension = dict(contracts, DP=image)
        projected = {intent(extension[v[1][2]]) for v in choices}
        assert len(projected) == 3
    restricted = {intent(k) for k in domain if k != "DP"}
    assert {intent(contracts[v[1][2]]) for v in restricted} == {
        intent(k) for k in contracts.values()}
    print("Ward:3: 4 legal digital Will choices before restriction, 3 abstract images")


def union_counterexample():
    # G owns Use and Other. H cites Use only if left. J inherits G,
    # cites only Other, hence also has an unmodified Use. U inherits H,J.
    assert {"Use"}.isdisjoint({"Other"})
    for left, used in product((False, True), repeat=2):
        h = left and not used
        j = not used
        combined = left and not used
        assert ((h or j) != combined) == (not left and not used)
    print("Disjoint citations: the paths disagree exactly when left and used are both absent.")


def reach_counterexample():
    # Fixed permission n. The same agent has at most one time value in a
    # fixed interpretation of functional now. Both time values are tested.
    def enabled(t, true_times, existing):
        effects = {("received", "n", t), ("ab", t), ("ba", t)}
        return t in true_times and not effects & existing
    assert enabled(1, {1}, set())
    after = {("received", "n", 1), ("ab", 1), ("ba", 1)}
    assert not any(enabled(t, {1}, after) for t in (1, 2))
    assert enabled(2, {2}, after)  # needs a changed observation
    print("Reach: a fresh time works only with an updated observation.")


if __name__ == "__main__":
    finite_check()
    ward_counterexample()
    union_counterexample()
    reach_counterexample()
