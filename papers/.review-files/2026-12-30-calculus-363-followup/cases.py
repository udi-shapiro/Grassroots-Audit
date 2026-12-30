"""Audit #363 follow-up. Run with python3 cases.py GLP/calculus [path/to/assumptions.py].
Uses a trusted local checkout. Writes only temporary files. Exit 1 for any
unexpected checker verdict. The optional script consumes the generated inputs.
"""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

root = Path(sys.argv[1]).resolve()
failures = []


def check(label, parent, child, should_pass):
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        gr = work / "gr"
        gr.mkdir()
        shutil.copytree(root / "tools", work / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(root / "NAMES.txt", work / "NAMES.txt")
        for name in ["Identity", "Acquaintance"]:
            shutil.copyfile(root / "abstract" / name / "logic-pragmas.txt", gr / (name + ".txt"))
        (gr / "Probe-Shelf.txt").write_text(parent, encoding="utf8")
        names = ["Probe-Shelf"]
        if child:
            names.append("Probe-Box")
            (gr / "Probe-Box.txt").write_text(child, encoding="utf8")
        env = dict(os.environ, CALCULUS_NAMES=str(root / "tests/heads/NAMES.txt"))

        def run(*args):
            return subprocess.run([sys.executable, *args], cwd=work, env=env,
                                  capture_output=True, text=True)

        build = run("tools/gcsas.py")
        if build.returncode:
            raise RuntimeError(build.stdout + build.stderr)
        for path in sorted((work / "sasx").glob("Probe-*.txt")):
            for line in path.read_text().splitlines():
                if "<-" in line:
                    print(line)
        result = run("tools/syntax.py", *names)
        results = [("syntax", result)]
        if len(sys.argv) > 2:
            (work / "source/digital").mkdir(parents=True)
            (work / "out/digital/sasx").mkdir(parents=True)
            for f in gr.glob("*.txt"):
                dest = work / "source/abstract" / f.stem
                dest.mkdir(parents=True)
                shutil.copyfile(f, dest / "logic-pragmas.txt")
            shutil.copytree(work / "sasx", work / "out/abstract/sasx")
            results.append(("comparison", run("-I", str(Path(sys.argv[2]).resolve()), "source", "out")))
        for tool, r in results:
            if r.returncode not in (0, 1) or "Traceback" in r.stderr:
                raise RuntimeError(r.stdout + r.stderr)
            print(label, tool, r.returncode, "expected", int(not should_pass))
            if (r.returncode == 0) != should_pass:
                failures.append((label, tool))


for plural, singular in [("persons", "person"), ("wards", "ward"), ("numbers", "number")]:
    check(plural, f"""Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
Alice is a person, First and Second {plural}.
1. ■ Pair: Alice may store First beside Second, provided Alice lists First and Alice lists Second.
Logic pragmas.
Vocabulary: x keeps y beside z = kept(x,y,z); x lists y = listed(x,y).
After x stores y beside z: x keeps y beside z.
""", f"""Probe Box
Probe Box is a subcontract of Probe Shelf.
Alice is a person, First a {singular}.
1. ■ Single: Alice may store First twice, provided Alice lists First.
Logic pragmas.
Vocabulary: x has finished = finished(x).
After x stores y twice: x keeps y beside y and x has finished.
""", plural == "numbers")

for args in ["x,y", "y,x"]:
    check("owner " + args, f"""Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
Alice and Bob are persons.
1. ■ Register: Alice and Bob may jointly register, provided Alice and Bob know each other.
Logic pragmas.
Vocabulary: x tracks y = track({args}).
After x and y register: x tracks y.
""", "", args == "x,y")

for move in [False, True]:
    check("moved effect " + str(move), """Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
Alice is a person.
1. ■ Pair: Alice may start, provided Alice is a person.
Logic pragmas.
Vocabulary: x has started = started(x); x is on record = recorded(x).
After x starts: x has started and x is on record.
""", f"""Probe Box
Probe Box is a subcontract of Probe Shelf.
Alice is a person.
1. ■ Single: Alice may begin, provided Alice is a person{' and Alice is on record' if move else ''}.
Logic pragmas.
Vocabulary: x has finished = finished(x).
After x begins: x has started{' and x is on record' if not move else ''} and x has finished.
""", not move)
print("Unexpected results", failures)
sys.exit(bool(failures))

