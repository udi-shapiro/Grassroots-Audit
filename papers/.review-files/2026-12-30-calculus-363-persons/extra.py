"""python3 extra.py OLD/sasx CURRENT/sasx GO/sasx
Use 197209352, e1da192cf and the patched 3f08f7c35 digital expansions.
Flat ground body probes. Unrelated premises and computable facts are supplied.
No reachability, cryptographic, scheduling or application assumption is tested.
"""
from pathlib import Path
import sys
import re

old, now, go = map(Path, sys.argv[1:])


def body(where, contract, act):
    lines = (where / (contract + ".txt")).read_text().splitlines()
    line, = [l for l in lines if "■ " + act + ": " in l]
    tests = line.split(" <- ")[1].split(" guarded by ")[0].rstrip(".").split(", ")
    assert all(re.fullmatch(r"~?\w+\([\w,]+\)", x) and ",_" not in x for x in tests)
    return set(tests)


def ready(tests, facts):
    return all((x.lstrip("~") in facts) != x.startswith("~") for x in tests)


for act in ("Vote", "Join", "Leave"):
    a, b = [body(d, "Digital-Organisation", act) for d in (now, go)]
    assert b == a | {"person(Bob)"} and "person(Bob)" not in a
    facts = {x for x in a if not x.startswith("~")}
    assert ready(a, facts | {"ward(Bob)"}) and not ready(b, facts | {"ward(Bob)"})
    assert ready(b, facts | {"person(Bob)"})
    print(act, "only the Bob person test added")

for act in ("Ward end", "Ward unfriend"):
    a, b = [body(d, "Digital-Guardians", act) for d in (old, now)]
    facts = {x for x in b if not x.startswith("~")} | {"ward(Wendy)", "ward(Bob)"}
    assert ready(b, facts)
    facts.update({"guardian(Wendy,Bob)", "has_guardian(Bob,Wendy)"})
    assert ready(a, facts) and not ready(b, facts)
    print(act, "reverse guardian edge now blocks removal")

a, b = [body(d, "Digital-Guardians", "Unfriend") for d in (old, now)]
friends = {"friend(Bob,Wendy)", "friend(Wendy,Bob)"}
ward = friends | {"ward(Bob)", "guardian(Wendy,Bob)", "has_guardian(Bob,Wendy)"}
assert ready(a, ward) and not ready(b, ward) and ready(b, friends | {"person(Bob)"})
print("Unfriend now rejects a ward in Bob's role")

for contract, act, agent in [("Rendezvous", "Open server", "Dave"), ("Directory", "Open directory", "Dora")]:
    tests = body(now, contract, act)
    facts = {"person(Carol)", f"guardian(Carol,{agent})", f"has_guardian({agent},Carol)", f"ward({agent})"}
    assert ready(tests, facts)
    print(act, "body holds without an explicit service fact")
