"""C1 follow-up to Audit #374. Run against trusted local checkouts with
python3 types_check.py GLP/calculus Lean-Grassroots/scripts/compare/assumptions.py
Exit 1 for any unexpected check. All writes are to fresh temporary directories.
"""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

root, compare = (Path(s).resolve() for s in sys.argv[1:])
fixtures = root / "tests/heads"
misses = []


def check(label, parent, child, expected, rack=False):
    with tempfile.TemporaryDirectory() as tmp:
        w = Path(tmp)
        gr = w / "gr"
        gr.mkdir()
        shutil.copytree(root / "tools", w / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(root / "NAMES.txt", w / "NAMES.txt")
        env = dict(os.environ, CALCULUS_NAMES=str(fixtures / "NAMES.txt"))

        def run(*args):
            r = subprocess.run([sys.executable, "-I", *args] if args[0] == str(compare)
                               else [sys.executable, *args], cwd=w, env=env, capture_output=True, text=True)
            if r.returncode not in (0, 1) or "Traceback" in r.stderr:
                raise RuntimeError(r.stdout + r.stderr)
            return r

        for name in ("Identity", "Acquaintance"):
            shutil.copyfile(fixtures / "gr" / (name + ".txt"), gr / (name + ".txt"))
        names = ("Probe-Rack", "Probe-Tray") if rack else ("Probe-Shelf", "Probe-Box")
        for name, data in zip(names, (parent, child)):
            (gr / (name + ".txt")).write_text(data, encoding="utf8")
        build = run("tools/gcsas.py")
        if build.returncode:
            raise RuntimeError(build.stdout + build.stderr)
        (w / "source/digital").mkdir(parents=True)
        (w / "out/digital/sasx").mkdir(parents=True)
        for f in gr.glob("*.txt"):
            dest = w / "source/abstract" / f.stem
            dest.mkdir(parents=True)
            shutil.copyfile(f, dest / "logic-pragmas.txt")
        shutil.copytree(w / "sasx", w / "out/abstract/sasx")
        if label == "wards to numbers":
            print(run("tools/typecheck_places.py").stdout.strip())
            written = run("tools/toglp.py", *names)
            if written.returncode:
                raise RuntimeError(written.stdout + written.stderr)
            for n in names:
                term = (w / "glp" / (n + ".glp.txt")).read_text(encoding="utf8")
                print(n, term.split("atom(kept, ")[1].split("]")[0] + "]")
        for name, r in (("syntax", run("tools/syntax.py", *names)),
                        ("comparison", run(str(compare), "source", "out"))):
            if r.returncode and "C1" not in r.stdout:
                raise RuntimeError(r.stdout + r.stderr)
            print(label, name, r.returncode, "expected", expected)
            if r.returncode != expected:
                misses.append((label, name))


rack, tray = [(fixtures / "gr" / (n + ".txt")).read_text(encoding="utf8")
              for n in ("Probe-Rack", "Probe-Tray")]
check("GLP fixture", rack, tray, 1, rack=True)
for label, extra, kinds, target, expected in [
    ("ward", "", "wards", "ward", 1),
    ("ward after definition", "A *pet* is a ward that lives with a person.\n", "wards", "ward", 1),
    ("service", "", "services", "service", 1),
    ("number", "", "numbers", "number", 0),
    ("different wards", "", "wards", "wards", 0),
    ("wards to numbers", "", "wards", "numbers", 1),
]:
    two = target.endswith("s")
    check(label, f"""Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
{extra}Alice is a person, First and Second {kinds}.
1. ■ Pair: Alice may store First beside Second, provided Alice lists First and Alice lists Second.
Logic pragmas.
Vocabulary: x keeps y beside z = kept(x,y,z); x lists y = listed(x,y).
After x stores y beside z: x keeps y beside z.
""", f"""Probe Box
Probe Box is a subcontract of Probe Shelf.
Alice is a person, {'Low and High ' if two else 'Low a '}{target}.
1. ■ File: Alice may file Low {'beside High' if two else 'twice'}, provided Alice lists Low{' and Alice lists High' if two else ''}.
Logic pragmas.
Vocabulary: x has finished = finished(x).
After x files y {'beside z' if two else 'twice'}: x keeps y beside {'z' if two else 'y'} and x has finished.
""", expected)
print("Unexpected results", misses)
sys.exit(bool(misses))
