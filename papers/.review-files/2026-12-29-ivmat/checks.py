"""Small independent witnesses for the IVMAT manuscript review.

Run with Python 3 without -O. No dependencies or private manuscript files are needed.
These are projections of the rules named in review.md, not the full protocol.
"""
from collections import deque
from itertools import permutations
from typing import NamedTuple


class Attempt(NamedTuple):
    # One live attempt of an act guarded by p. Its other voter q also
    # guards another act with the very same participants and head.
    phase: str
    p_willing: bool
    q_willing: bool
    p_effect: bool
    q_effect: bool


def sigma(a):
    """Return the two effects and two abstract wills, in that order."""
    live = a.phase in ("await", "yes")
    due = a.phase == "committed"
    return (a.p_effect, a.q_effect or due,
            a.p_willing or live, a.q_willing and not due)


def successors(a):
    # Explore changes of will while an attempt is outstanding and a
    # commit is in transit. q is a voter and does not guard THIS act.
    if a.phase == "closed":
        return
    for key in ("p_willing", "q_willing"):
        willing = getattr(a, key)
        yield key, a._replace(**{key: not willing})
    if a.phase == "await":
        yield "yes", a._replace(phase="yes")
    if a.phase in ("await", "yes") and not a.p_willing:
        yield "abort", a._replace(phase="aborted")
    if a.phase == "yes" and a.p_willing:
        yield "commit", a._replace(phase="committed", p_willing=False,
                                    p_effect=True)
    if a.phase == "committed":
        yield "close", a._replace(phase="closed", q_willing=False,
                                   q_effect=True)
    if a.phase == "aborted":
        yield "close", a._replace(phase="closed")


def shared_volition():
    # Start just after Attempt. Allow both flags to vary freely, even
    # where a concrete contract could restrict a new willingness.
    # The two source acts can be the two
    # directions of unilateral deletion of a mutual friendship.
    start = Attempt("await", True, True, False, False)
    queue, seen = deque([start]), {start}
    edges = 0
    while queue:
        s = queue.popleft()
        before = sigma(s)
        for name, t in successors(s):
            edges += 1
            after = sigma(t)
            if name == "commit":
                assert before[2] and after == (True, True, False, False)
            elif name == "abort":
                assert before[2] and after == (False, False, False, before[3])
            elif name in ("yes", "close"):
                assert before == after
            else:
                which = 2 if name == "p_willing" else 3
                assert all(b == a for j, (b, a) in enumerate(zip(before, after))
                           if j != which)
            if t not in seen:
                seen.add(t)
                queue.append(t)
    yes = dict(successors(start))["yes"]
    withdrawn = dict(successors(yes))["p_willing"]
    assert "commit" not in dict(successors(withdrawn))
    renewed = dict(successors(withdrawn))["p_willing"]
    assert "commit" in dict(successors(renewed))
    assert sigma(yes) == sigma(withdrawn) == sigma(renewed)
    committed = dict(successors(renewed))["commit"]
    # Negative control. Keeping the other voter's will at Close would
    # reintroduce the pair when the pending transaction disappears.
    broken = committed._replace(phase="closed", q_effect=True)
    assert sigma(broken) != sigma(committed)
    print(f"Shared volition: {len(seen)} states, {edges} edges, bad Close detected")


def alternating_guards():
    # Two distinct acts g_p and g_q with the same head and different
    # singleton guards. In each round the next guard wills before the
    # other withdraws. The latter remains bound until the abort.
    wills, bound, cycle = {"p"}, set(), []
    for p, q in (("p", "q"), ("q", "p")):
        bound.add(p)
        cycle.append(wills | bound)
        wills.add(q)
        cycle.append(wills | bound)
        wills.remove(p)
        cycle.append(wills | bound)
        bound.remove(p)  # abort
        cycle.append(wills | bound)
    assert wills == {"p"} and not bound
    assert all(cycle) and not set.intersection(*cycle)
    print("Alternating guards: some act always enabled, no fixed act always enabled")


def extensions(events, dependencies):
    for order in permutations(events):
        if all(order.index(i) < order.index(j) for i, j in dependencies):
            yield order


def negative_vote():
    # q sends no and may retract after a local change. The proposer
    # uses that no. It can receive the retraction before the vote.
    events = ("no arrived", "retraction arrived", "abort")
    orders = list(extensions(events, [("no arrived", "abort")]))
    for order in orders:
        refusal = retraction = False
        for event in order:
            refusal |= event == "abort"
            retraction |= event == "retraction arrived"
            if refusal and retraction:
                refusal = retraction = False
        assert not (refusal or retraction)
    print(f"Refusal: all {len(orders)} orders allow cleanup when that no decides")


def voter_roles():
    # The opening witnesses the recipient's positive prerequisites.
    # A separate local act at the payee tests absence of credit(red).
    # All other delivery tests pass. The tag is a two-element type.
    tags = {"red", "blue"}
    forbidden = {("credit", "red")}

    def check(groups):
        both = set()
        while True:
            deliveries = {("credit", t) for t in tags - both}
            failures = {t for pred, t in deliveries & forbidden}
            if not failures:
                return both
            for g in groups:
                if g & failures:
                    both.update(g)

    assert check([{"red"}, {"blue"}]) == {"red"}
    assert check([tags]) == tags
    print("Payment: red needs both, blue can use payer alone, uniform rule uses both")


def hello_race():
    # q already sent a greeting to x. Its receipt prompts a question.
    # x can also issue an independent meet request. Deliver the first
    # reply before the late approval and let q take its meeting.
    order = ("prompt", "request", "deliver", "meet at q", "approve")

    def run(recheck):
        sent, received, met, pending = 0, False, False, False
        for event in order:
            if event == "prompt":
                pending = True
            if event == "request" and not sent:
                sent += 1
            if event == "deliver":
                assert sent
                received = True
            if event == "meet at q":
                assert received
                met = True
            if event == "approve":
                assert pending and met
                if not recheck or not sent:
                    sent += 1
        return sent

    assert run(False) == 2 and run(True) == 1
    print("Meet: stale approval sends a second hello, recheck sends only one")


def early_hello():
    # Conditional on how the undefined pre-undertaking input is handled.
    # x sends first. q reads before undertaking, undertakes, then sends
    # its own greeting. Both indications in the induced will set hold.
    def run(remember):
        sent, read_requests, received, undertook = set(), set(), set(), {"x"}
        for event, agent in [("request", "x"), ("deliver", "q"),
                             ("undertake", "q"), ("request", "q"),
                             ("deliver", "x")]:
            if event == "request":
                assert agent in undertook
                read_requests.add(agent)
                sent.add(agent)
            elif event == "deliver":
                sender = "q" if agent == "x" else "x"
                assert sender in sent
                if remember or agent in undertook:
                    received.add(agent)
            else:
                undertook.add(agent)
        enabled = (undertook == {"x", "q"} and "x" in sent
                   and "q" in read_requests)
        offered = "q" in sent and "q" in received
        return enabled, offered

    assert run(False) == (True, False)
    assert run(True) == (True, True)
    print("Early hello: only the discard interpretation loses the enabled Meet")


def replay():
    # Two voter operations depend on their order. Deliveries are disjoint
    # additions and can move anywhere while the voter order stays fixed.
    def apply(order):
        s = set()
        for op in order:
            if op == "remove":
                s.discard("hold")
            elif op == "add":
                s.add("hold")
            else:
                s.add(op)
        return s

    events = ("add", "remove", "credit1", "credit2")
    orders = list(extensions(events, [("add", "remove")]))
    assert all(apply(o) == {"credit1", "credit2"} for o in orders)
    assert apply(events) != apply(events[::-1])
    print(f"Replay: {len(orders)} orders agree, reversing the voters can change state")


if __name__ == "__main__":
    shared_volition()
    alternating_guards()
    negative_vote()
    voter_roles()
    hello_race()
    early_hello()
    replay()
