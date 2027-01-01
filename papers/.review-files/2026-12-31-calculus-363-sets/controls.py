"""Run python3 controls.py ABSTRACT/sasx DIGITAL/sasx after gcsas.py.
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
    empty=step(lookup,initial,Dora="D1")
    assert empty and step(deliver,empty,Dora="D1") is None
    early=step(rule(directory,"Expire supplied"),pending,Dora="D1")
    assert early and step(deliver,early,Dora="D1") is None
    assert step(rule(directory,"Expire"),initial)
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
    for act in ["Offer","Want"]:
        for poster in ["Bob","Alice"]:
            s=step(rule(p,"Open"),{("knows","Alice","Bob")})
            if poster=="Bob":s=step(rule(p,"Join"),s)
            if act=="Offer":s=step(rule(p,"Make"),s,Alice=poster)
            s=step(rule(p,act),s,Carol=poster,Wish="Item")
            assert ("item_post","Alice",poster,"Item","Mart") in s
            if poster=="Bob":
                s=step(rule(p,"Deliver to poster"),s,Carol=poster)
                assert step(rule(p,"Withdraw"),s,Alice=poster,Carol=poster) is None
            s=step(rule(p,"Withdraw"),s,Carol=poster)
            if poster=="Bob":s=step(rule(p,"Withdraw delivered"),s,Carol=poster)
            assert not any(x[0] in ("item_post","delivered_post") for x in s)
            assert ("posted_item",poster,"Item","Mart") in s
            print(p.name,act,poster,"cleared, marker retained")

for path in (abstract/"Liquid-DAO.txt",digital/"Digital-Liquid-DAO.txt"):
    state=step(rule(path,"Found"),{("person","Alice")})
    # Include the reflexive fact in the test oracle only.
    state.add(("knows","Alice","Alice"))
    own=step(rule(path,"Delegate own"),state,Dave="Alice")
    steward=step(rule(path,"Delegate to the steward"),state,Carol="Alice")
    assert own==steward and ("delegation","Alice","Alice","Alice","Delos") in own
    print(path.name,"both special bodies hold and produce self-delegation")
