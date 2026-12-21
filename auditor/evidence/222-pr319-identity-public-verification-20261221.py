from pathlib import Path
from itertools import product

schemas = Path("catalogue/sasx")

def act(file, name):
    marker = f" ■ {name}:"
    return next(row for row in (schemas / f"{file}.txt").read_text().splitlines() if marker in row).split(marker, 1)[1]

for name in ("Supply", "Supply unshown"):
    head, body = act("Directory", name).split(" <- ")
    assert "supplied(Dora,Link,Alice,Mail,Name)" in head
    assert "link(Alice,Link,Dave)" in body
    assert "registered(Dave,Link,Alice)" in body
for name in ("Lookup", "Lookup by address"):
    head, body = act("Directory", name).split(" <- ")
    assert "~supplied(Dora,Link,Alice,Mail,Name)" in head
    assert "supplied(Dora,Link,Alice,Mail,Name)" in body
ai = act("AI-Agents", "Make guardian")
assert "attestation_record(Bob,Wendy,Proof)" in ai and ai.endswith("guarded by Carol, Bob.")
assert "encountered(" in act("Encounters", "Encounter").split(" <- ")[0]
assert "encountered(" not in act("Encounters", "Acquaint").split(" <- ")[0]
assert "~open_place(Alice)" in act("Encounters", "Close place").split(" <- ")[0]
create = act("Digital-Children", "Create")
assert all(f in create.split(" <- ")[0] for f in ("proxy(Alice,Mac)", "friend(Alice,Carol)"))
print("Generated controls passed: both Supply and Lookup variants, AI guard evidence, distinct Encounter and Acquaint heads, Close place, Digital Children Create.")

mismatches = []
for left, used in product((False, True), repeat=2):
    rule_from_H = left and not used
    rule_from_J = not used
    full_text = left and not used
    if (rule_from_H or rule_from_J) != full_text:
        mismatches.append((left, used))
assert mismatches == [(False, False)]
print("Mixed disjoint citations: raw union enables Use only in the extra state with left=false, used=false.")

reach = act("Rendezvous", "Reach")
assert "now(Alice,T)" in reach.split(" <- ")[1]
assert all(x in reach.split(" <- ")[0] for x in ("permission_received(Dave,Perm,Alice,T)", "address(Alice,Bob,T)", "address(Bob,Alice,T)"))
use = act("Rendezvous", "Use link")
assert "address(Alice,Bob,Link)" in use.split(" <- ")[0]
def effects(t):
    return {("receipt", "perm", t), ("address", "a", "b", t), ("address", "b", "a", t)}
def reach_times(clock, before):
    return [t for t in (11, 12) if t == clock and not effects(t) & before]
assert reach_times(11, set()) == [11]
assert reach_times(11, effects(11)) == []
assert reach_times(12, effects(11)) == [12]
print("Reach: a different observation enables a second time; fixed functional truth does not.")
