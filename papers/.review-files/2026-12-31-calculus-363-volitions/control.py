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
    h, b = line.rstrip(".").split(" possibly ")[0].split(" guarded by ")[0].split(" <- ")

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
    base = {("person","Bob"), ("knows", "Bob", "Alice"), ("knows", "Bob", "Orga"), ("officer", "Alice", "Orga"),
            ("proposed", "Orga", "Motion"), ("taker", "Orga", "Alice", "Motion"),
            ("decided", "Orga", "Motion"), ("vote", "Orga", "Alice", "Motion"),
            ("vote", "Orga", "Carol", "Motion"), ("vote", "Orga", "Alice", "Other")}
    assert step(join, base | {("to_admit", "Orga", "Motion", "Carol")}) is None
    assert step(join, (base | {target}) - {("person","Bob")}) is None
    joined = step(join, base | {target})
    assert {("participant", "Bob", "Orga"), ("has_participant", "Orga", "Bob")} <= joined
    assert ("proposed", "Orga", "Motion") not in joined
    assert {x for x in joined if x[0] == "vote"} == {("vote", "Orga", "Alice", "Other")}
    assert step(join, joined) is None
    assert step(leave, joined - {("person","Bob")}) is None
    vote=rule(path, "Vote")
    ready={("participant","Bob","Orga"),("voter","Orga","Bob","Motion"),("organisation","Orga"),("proposed","Orga","Motion")}
    assert step(vote,ready) is None and step(vote, ready | {("person","Bob")})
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
    assert twice is None
    other = "unshown" if mode=="shown" else "shown"
    alt = rule(directory, "Supply" if other=="shown" else "Supply unshown")
    assert step(alt, once | {("lists_"+other,"D2","Alice","Mail","Name")}, Dora="D2") is None
    pending = step(lookup,once,Dora="D1")
    assert step(deliver,pending | {("expired","D1","Link")},Dora="D1") is None
    good = step(deliver,pending,Dora="D1")
    assert step(use,good)
    assert step(use,good | {("expired","Dave","Link")}) is None
    assert step(lookup,good,Dora="D1")
    assert step(supply,good,Dora="D2") is None
    # Assume a third person already has the signed term, e.g. by direct invitation.
    accepted = step(use,pending,Bob="Carol")
    spent = step(give,accepted,Bob="Carol")
    assert ("spent","Dave","Link","Alice") in spent
    stale = step(deliver,spent,Dora="D1")
    assert ("holds_link","Bob","Link","Alice","D1","Mail","Name") in stale
    assert step(use,stale) is None
    in_flight=step(deliver,accepted,Dora="D1")
    assert in_flight and step(use,in_flight) is None
    print(mode,"reservation and local expiry controls pass, already accepted and spent links still delivered")

for p in (abstract/"Agora.txt",digital/"Digital-Agora.txt"):
    for offer,deliver,own,normal,noun in [
            ("Offer","Deliver to poster","Withdraw own","Withdraw","Item"),
            ("Want","Deliver wanted to poster","Withdraw own wanted","Withdraw wanted","Wish")]:
        s=step(rule(p,"Open"),{("knows","Alice","Bob")})
        s=step(rule(p,"Join"),s)
        if noun=="Item":
            s=step(rule(p,"Make"),s,Alice="Bob")
        s=step(rule(p,offer),s,Carol="Bob")
        s=step(rule(p,deliver),s,Carol="Bob")
        assert ("keeper","Bob","Mart") not in s
        assert step(rule(p,normal),s,Alice="Bob",Carol="Bob") is None
        t=step(rule(p,own),s,Alice="Bob")
        assert ("item_post","Bob","Bob",noun,"Mart") not in t
        assert ("item_post","Alice","Bob",noun,"Mart") in t
        assert ("delivered_post","Alice","Bob",noun,"Mart","Bob") in t
        print(p.name,own,"nonkeeper deletes local copy while keeper still shows post")
