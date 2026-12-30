"""Reproduce the two C1 cases in Audit PR 363. Supply a GLP calculus directory.
The four assertions describe the observed behaviour at GLP 949a02b33.
All generated files are temporary. Only run with a trusted GLP checkout.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import shutil
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
parent = """Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
Alice and Bob are persons, First and Second numbers; in clause 1 Alice and Bob are possibly one person.
1. ■ Pair: Alice and Bob may jointly record First and Second, provided Alice names Bob.
2. ■ Start: Alice may name herself.
Logic pragmas.
Vocabulary: x has score n = score(x,n); x names y = names(x,y).
Functional: x has score n.
After x names herself: x names x.
After x and y record n and m, which requires that x does not have score any and y does not have score any: x has score n and y has score m.
"""
child = """Probe Box
Probe Box is a subcontract of Probe Shelf.
Alice is a person.
1. ■ Single: Alice may record five, provided Alice names Alice.
Logic pragmas.
Vocabulary: x has finished = finished(x).
After x records five, which requires that x does not have score any: x has score 5 and x has finished.
"""
arg_parent = """Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
Alice, Bob and Carol are persons.
1. ■ Pair: Alice may store Bob beside Carol, provided Alice knows Bob and Alice knows Carol.
Logic pragmas.
Vocabulary: x keeps y beside z = kept(x,y,z).
After x stores y beside z: x keeps y beside z.
"""
arg_child = """Probe Box
Probe Box is a subcontract of Probe Shelf.
Alice and Bob are persons.
1. ■ Single: Alice may store Bob twice, provided Alice knows Bob.
Logic pragmas.
Vocabulary: x has finished = finished(x).
After x stores y twice: x keeps y beside y and x has finished.
"""


def check(label, shelf, box, expected):
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        gr = work / "gr"
        gr.mkdir()
        shutil.copytree(root / "tools", work / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(root / "NAMES.txt", work / "NAMES.txt")
        for name in ["Identity", "Acquaintance"]:
            shutil.copyfile(root / "abstract" / name / "logic-pragmas.txt", gr / (name + ".txt"))
        (gr / "Probe-Shelf.txt").write_text(shelf, encoding="utf8")
        names = ["Probe-Shelf"]
        if box:
            (gr / "Probe-Box.txt").write_text(box, encoding="utf8")
            names.append("Probe-Box")
        env = dict(os.environ, CALCULUS_NAMES=str(root / "tests/heads/NAMES.txt"))
        def run(*args):
            return subprocess.run([sys.executable, *args], cwd=work, env=env,
                                  capture_output=True, text=True)
        built = run("tools/gcsas.py")
        assert built.returncode == 0, built.stdout + built.stderr
        result = run("tools/syntax.py", *names)
        print(label, result.stdout, sep="\n")
        assert result.returncode == int(bool(expected)), result.stderr
        if expected:
            assert expected in result.stdout


check("Allowed merge", parent, child, "")
check("Permission removed", parent.replace("; in clause 1 Alice and Bob are possibly one person", ""), child, "C1")
merged = (parent.replace("Alice and Bob are persons", "Alice is a person")
          .replace("; in clause 1 Alice and Bob are possibly one person", "")
          .replace("Alice and Bob may jointly", "Alice may")
          .replace("Alice names Bob", "Alice names Alice")
          .replace("x and y record", "x records")
          .replace(" and y does not have score any", "")
          .replace("y has score m", "x has score m"))
check("Parent with agent variables identified", merged, None, "W3")
# After a checker repair the last expectation should become "C1".
check("Distinct persons in argument positions", arg_parent, arg_child, "")
