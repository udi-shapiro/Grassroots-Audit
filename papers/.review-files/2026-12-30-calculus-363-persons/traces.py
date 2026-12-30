"""Run python3 traces.py ABSTRACT/sasx DIGITAL/sasx after gcsas.py.
Small sequential checks on flat literals only. Guards and background
credentials are assumed. Computable premises are supplied explicitly.
"""
from pathlib import Path
import re
import sys


def rule(path, name):
    marker = "■ " + name + ": "
    line, = [s.split(marker)[1] for s in path.read_text().splitlines() if marker in s]
    h, b = line.rstrip(".").split(" guarded by ")[0].split(" <- ")

    def parse(part):
        for lit in part.split(", "):
            neg, pred, args = re.fullmatch(r"(~?)(\w+)\(([\w,]+)\)", lit).groups()
            yield bool(neg), (pred, *args.split(","))
    return tuple(parse(h)), tuple(parse(b))


def step(pair, state, **env):
    head, body = pair

    def ground(atom):
        return tuple(env.get(x, x) for x in atom)

    def matches(a):
        return {b for b in state if len(a) == len(b) and
                all(x == "_" or x == y for x, y in zip(ground(a), b))}

    if any(bool(matches(a)) == neg for neg, a in body):
        return None
    result = state.copy()
    for neg, a in head:
        if neg:
            result -= matches(a)
        else:
            assert "_" not in a
            result.add(ground(a))
    return result


abstract, digital = map(Path, sys.argv[1:])
for path in (abstract / "Organisation.txt", digital / "Digital-Organisation.txt"):
    join, leave = rule(path, "Join"), rule(path, "Leave")
    target = ("to_admit", "Orga", "Motion", "Bob")
    base = {("knows", "Bob", "Alice"), ("knows", "Bob", "Orga"), ("officer", "Alice", "Orga"),
            ("proposed", "Orga", "Motion"), ("taker", "Orga", "Alice", "Motion"),
            ("decided", "Orga", "Motion"), ("vote", "Orga", "Alice", "Motion"),
            ("vote", "Orga", "Carol", "Motion"), ("vote", "Orga", "Alice", "Other")}
    assert step(join, base | {("to_admit", "Orga", "Motion", "Carol")}) is None
    joined = step(join, base | {target})
    assert {("participant", "Bob", "Orga"), ("has_participant", "Orga", "Bob")} <= joined
    assert ("proposed", "Orga", "Motion") not in joined
    assert {x for x in joined if x[0] == "vote"} == {("vote", "Orga", "Alice", "Other")}
    assert step(join, joined) is None
    left = step(leave, joined)
    assert ("participant", "Bob", "Orga") not in left and step(join, left) is None
    # Isolate the consumed proposal by restoring it, leaving the computed premises fixed.
    assert step(join, left | {("proposed", "Orga", "Motion")}) is not None
    print(path.name, "target, vote cleanup, immediate and post-Leave replay controls passed")

directory = digital / "Directory.txt"
use, give = rule(directory, "Use link"), rule(directory, "Give addresses")
for mode in ("shown", "unshown"):
    supply = rule(directory, "Supply" if mode == "shown" else "Supply unshown")
    lookup = rule(directory, "Lookup" if mode == "shown" else "Lookup by address")
    deliver = rule(directory, "Give link" if mode == "shown" else "Give link by address")
    initial = {("person", "Alice"), ("person", "Bob"), ("person", "Carol"), ("link", "Alice", "Link", "Dave"), ("registered", "Dave", "Link", "Alice"),
               ("rendezvous_server", "Dave"), ("knows", "Bob", "Dave"), ("knows", "Carol", "Dave")}
    for d in ("D1", "D2"):
        initial |= {("directory", d), ("knows", "Alice", d), ("knows", "Bob", d), ("knows", "Carol", d),
                    ("lists_" + mode, d, "Alice", "Mail", "Name")}
    once = step(supply, initial, Dora="D1")
    twice = step(supply, once, Dora="D2")
    assert twice is not None
    for state, second in ((twice, True), (once, False)):
        state = step(lookup, state, Dora="D1")
        state = step(deliver, state, Dora="D1")
        state = step(use, state)
        state = step(give, state)
        assert ("spent", "Dave", "Link", "Alice") in state
        d = "D2" if second else "D1"
        state = step(lookup, state, Dora=d, Bob="Carol")
        delivered = step(deliver, state, Dora=d, Bob="Carol")
        if second:
            assert ("holds_link", "Carol", "Link", "Alice", d, "Mail", "Name") in delivered
            assert step(use, delivered, Bob="Carol") is None
        else:
            assert delivered is None
    expired = step(lookup, once | {("expired", "Dave", "Link")}, Dora="D1")
    handed = step(deliver, expired, Dora="D1")
    assert handed is not None and step(use, handed) is None
    print(mode, "spent cross-directory delivery and expired single delivery reproduced")
