"""Run python3 link.py NEW.term [OLD.term]. Adapted from Audit #374.
A finite sequential body/update check, assuming valid credentials, undertakings,
volition and agent assignments. No scheduling, transport or Dart emulation.
"""
from ast import Call, Constant, List, Name, parse
from itertools import product
from pathlib import Path
import sys

program = Path(sys.argv[1]).read_text()


def read(node):
    if isinstance(node, Constant):
        return node.value
    if isinstance(node, Name):
        assert node.id == "any"
        return "*"
    if isinstance(node, List):
        return tuple(map(read, node.elts))
    assert isinstance(node, Call) and node.func.id in ("vgi", "at", "var", "pos", "neg")
    if node.func.id == "var":
        return read(node.args[0])
    return (node.func.id,) + tuple(map(read, node.args))


def rule(i):
    start = program.index("vgi('rendezvous_%d'" % i)
    return read(parse(program[start:program.index(",vgi(", start)], mode="eval").body)


rules = {i: rule(i) for i in (30, 31)}


def step(i, state, presenter, omit_exclusion=False):
    _, _, head, body, guards, _, same = rules[i]
    env = dict(Dave="D", Alice="A", Link="L", Bob=presenter)
    assert not same and guards == (("Bob",) if i == 30 else ())
    if i == 31 and presenter == "A":
        return None  # no permission to merge the two participants

    def ground(literal):
        sign, (_, agent, pred, args) = literal
        return sign, (pred, env[agent], *(env.get(x, x) for x in args))

    for literal in body:
        sign, x = ground(literal)
        if omit_exclusion and i == 30 and sign == "neg" and x == ("registered", "D", "L", presenter):
            continue
        found = any(len(y) == len(x) and all(u == v or u == "*" for u, v in zip(x, y)) for y in state)
        if (sign == "pos") != found:
            return None
    result = state.copy()
    for literal in head:
        sign, x = ground(literal)
        (result.add if sign == "pos" else result.remove)(x)
    return result


registration = ("registered", "D", "L", "A")
server = ("rendezvous_server", "D")
expiry = ("expired", "D", "L")
for bits, p in product(product([0, 1], repeat=6), "AB"):
    reg, pending, expired, knows, serving, person = bits
    facts = [registration, ("link_received", "D", "L", "C"), expiry, ("knows", p, "D"), server, ("person", p)]
    state = {x for x, present in zip(facts, bits) if present}
    accepted = step(30, state, p)
    assert (accepted is not None) == bool(reg and not pending and not expired and knows and serving and person and p != "A")
    if accepted is not None:
        accepted.update({("knows", "C", "D"), ("person", "C")})
        assert step(30, accepted, "C") is None
        accepted.add(expiry)
        exchanged = step(31, accepted, p)
        assert {("spent", "D", "L", "A"), ("address", "A", "B", "L"), ("address", "B", "A", "L")} <= exchanged
        assert not any(f[0] in ("registered", "link_received") for f in exchanged)
        exchanged.remove(expiry)
        assert step(30, exchanged, "C") is None
        assert step(30, exchanged, "B") is None

initial = {("person", "A"), ("person", "B"), registration, server, ("knows", "A", "D"), ("knows", "B", "D")}
assert step(30, initial, "A") is None
stuck = step(30, initial, "A", omit_exclusion=True)
assert ("link_received", "D", "L", "A") in stuck
assert step(30, stuck, "B") is None and step(31, stuck, "A") is None
print("128 combinations, serial contention, expiry between steps, cleanup, replay and negative control passed")

if len(sys.argv) == 3:
    ward = {registration, server, ("ward", "B"), ("knows", "B", "D"), ("person", "A")}
    assert step(30, ward, "B") is None
    program = Path(sys.argv[2]).read_text()
    rules = {i: rule(i) for i in (30, 31)}
    after = step(30, ward, "B")
    assert ("link_received", "D", "L", "B") in after
    assert ("address", "A", "B", "L") in step(31, after, "B")
    print("old fixture accepts the ward and emits an address, corrected term rejects")
