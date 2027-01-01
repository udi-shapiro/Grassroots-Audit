"""Synthetic identity controls for the same Friendship fixture."""
from pathlib import Path
import sys
import tempfile
from cvgi_run import Contract, Sigma, World

assert __debug__
data = Path(sys.argv[1]).read_text()
original = "digital_friendship_2"
source, declaration = [next(line for line in data.splitlines()
                            if line.startswith(prefix + original + ":"))
                       for prefix in ("Source ", "Implication ")]
for num in (3, 4):
    name = f"digital_friendship_{num}"
    line = source.replace(original, name)
    if num == 3:
        line = line.replace(" <- ", " <- knows(Alice,Bob), ")
    data += "\n" + line + "\n" + declaration.replace(original, name) + "\n"
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "control.cvgi"
    path.write_text(data)
    con = Contract(path)
    sigma = Sigma(con, World(con, ["alice", "bob"], []))
    t = ("f", "t", (("c", "alice"), ("c", "bob")))
    base, changed, alias = [sigma.act(f"digital_friendship_{n}", t)[:3] for n in (2, 3, 4)]
    assert base[:2] == changed[:2] and base[2] != changed[2]
    assert base == alias
    print("Equal head and participants: added body condition separates keys, alias shares key")
