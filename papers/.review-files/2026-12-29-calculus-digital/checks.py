"""Small independent rule models for the Calculus and Digital review, 29 Dec 2026.

Run with Python 3, without -O. These tests exercise the specified cases only.
They do not call the catalogue tooling or encode all well-formedness rules.
"""
from itertools import product


def shared_origin():
    # Assume the common base body. Only the added flags vary.
    additions = [frozenset(["left"]), frozenset(["right"])]
    merged = frozenset().union(*additions)
    transformed = {a.union(merged) for a in additions}
    assert transformed == {merged}
    for left, right in product([False, True], repeat=2):
        state = {k for k, v in zip(("left", "right"), (left, right)) if v}
        old = any(a <= state for a in additions)
        revised = any(a <= state for a in transformed)
        assert revised == (left and right)
        assert (old != revised) == (left != right)
    print("Shared citation: 4 flag assignments agree after the merge.")


def inherited_roles():
    # Tag has a nonreflexive head. Its quotient passes W1-W9 by inspection.
    # In the parent no pair is marked. The child's names line marks Alice/Bob.
    people = ("p", "q")
    pairs = set(product(people, repeat=2))
    knows = {("p", "q"), ("q", "p")}

    def legal(possibly_one):
        return {(x, y) for x, y in pairs if (x != y or possibly_one)
                and (x == y or (x, y) in knows) and y in people}

    parent = False
    from_full_text = legal(True)
    from_operations = legal(parent)  # no changes under the five listed operations
    assert from_full_text - from_operations == {("p", "p"), ("q", "q")}
    assert from_operations <= from_full_text
    print("Tag: 4 bindings from text, 2 from the unchanged parent.")


def local_truth():
    balance = {("q", 5)}
    assert ("q", 3) not in balance
    assert any(owner == "q" and n >= 3 for owner, n in balance)
    assert {owner for owner, n in balance if n >= 3} == {"q"}
    def knows(stored, x, y):
        return x == y or (x, y) in stored
    assert knows(set(), "p", "p") and not knows(set(), "p", "q")
    assert knows({("p", "q")}, "p", "q")
    print("Truth: a threshold preserves the key. Off-diagonal knowledge varies.")


def encounter():
    # Both places stay open, both persons stay put, and both clocks start at 0.
    # The clocks below have total successor. No further Will occurs.
    clocks = [0, 0]
    wills = set()
    ready = True
    for step in range(100):
        assert ready and not {"p", "q"} <= wills
        clocks[step % 2] += 1
    assert clocks == [50, 50]
    print("Encounter: 100 alternating ticks with a ready but unwilled act.")


def rendezvous():
    # One valid, unexpired link. The fixed parties satisfy knowledge,
    # server and undertaking conditions. Use and Give have distinct tests.
    registered, received, spent = False, set(), False
    def use(bob):
        if bob in received:
            return False
        received.add(bob)
        return True

    def give(bob):
        nonlocal registered, spent
        if not registered or bob not in received:
            return False
        received.remove(bob)
        registered, spent = False, True
        return True

    assert use("Bob") and not give("Bob")
    registered = True
    assert give("Bob") and spent
    assert use("Bob") and not give("Bob")
    print("Rendezvous: presentation before registration and after spending."
          " One address exchange.")


if __name__ == "__main__":
    shared_origin()
    inherited_roles()
    local_truth()
    encounter()
    rendezvous()
