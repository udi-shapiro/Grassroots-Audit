"""C1 checks for Audit PR 363, reply 8225697882.

python3 probe_363.py CALCULUS ASSUMPTIONS CVGI
Give the GLP calculus directory, Lean's scripts/compare/assumptions.py
and the GO programs/vglp/cva/compiler/cvgi.py as local paths.
Use trusted checkouts. All outputs go to temporary directories.
Exit 1 if a regression expectation fails.
"""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

root, comparison, compiler = [Path(x).resolve() for x in sys.argv[1:]]
fixtures = root / "tests/heads"
failed = []


def probe(label, kind, plural, target, single=False, damaged=False):
    with tempfile.TemporaryDirectory() as td:
        w = Path(td)
        env = dict(os.environ, CALCULUS_NAMES=str(fixtures / "NAMES.txt"),
                   PYTHONDONTWRITEBYTECODE="1")
        shutil.copytree(root / "tools", w / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(root / "NAMES.txt", w / "NAMES.txt")
        gr = w / "gr"
        gr.mkdir()
        for name in ("Identity.txt", "Acquaintance.txt"):
            shutil.copyfile(fixtures / "gr" / name, gr / name)
        sub = kind not in ("ward", "number")
        extra = f"A *{kind}* is a ward.\n" if sub else ""
        parent = f"First a {kind}, Second a {kind}" if single else f"First and Second {plural}"
        two = target.endswith("s")
        (gr / "Probe-Shelf.txt").write_text(f"""Probe Shelf
Probe Shelf is a subcontract of Acquaintance.
{extra}Alice is a person, {parent}.
1. ■ Pair: Alice may store First beside Second, provided Alice lists First and Alice lists Second.
Logic pragmas.
Vocabulary: x keeps y beside z = kept(x,y,z); x lists y = listed(x,y).
After x stores y beside z: x keeps y beside z.
""", encoding="utf8")
        (gr / "Probe-Box.txt").write_text(f"""Probe Box
Probe Box is a subcontract of Probe Shelf.
Alice is a person, {'Low and High ' if two else 'Low a '}{target}.
1. ■ File: Alice may file Low {'beside High' if two else 'twice'}, provided Alice lists Low{' and Alice lists High' if two else ''}.
Logic pragmas.
Vocabulary: x has finished = finished(x).
After x files y {'beside z' if two else 'twice'}: x keeps y beside {'z' if two else 'y'} and x has finished.
""", encoding="utf8")

        def run(*args, allow=False):
            r = subprocess.run([sys.executable, "-B", *args], cwd=w, env=env,
                               capture_output=True, text=True, timeout=60)
            if r.returncode not in ((0, 1) if allow else (0,)) or "Traceback" in r.stderr:
                raise RuntimeError(r.stdout + r.stderr)
            return r

        run("tools/gcsas.py")
        (w / "source/digital").mkdir(parents=True)
        (w / "out/digital/sasx").mkdir(parents=True)
        for src in gr.glob("*.txt"):
            d = w / "source/abstract" / src.stem
            d.mkdir(parents=True)
            shutil.copyfile(src, d / "logic-pragmas.txt")
        shutil.copytree(w / "sasx", w / "out/abstract/sasx")
        if damaged:
            f = w / "out/abstract/sasx/Probe-Box.txt"
            assert f.read_text().count("<-") == 1
            f.write_text(f.read_text().replace("<-", "->"))
        glp = run("tools/syntax.py", "Probe-Shelf", "Probe-Box", allow=True)
        py = run("-I", comparison, "source", "out", allow=True)
        for name, r in (("syntax", glp), ("comparison", py)):
            expected_accept = target == plural
            if r.returncode and "C1" not in r.stdout and not (name == "comparison" and damaged and "unread" in r.stdout):
                raise RuntimeError(r.stdout + r.stderr)
            if (r.returncode == 0) != expected_accept:
                failed.append((label, name))
        tag = "-"
        if kind in ("branch", "pet") and two:
            out = run(compiler, "--term", w, "Probe-Box").stdout
            tag = out.split("primitive('kept',[],[", 1)[1].split("]", 1)[0]
            if tag != "'Agent','Agent'":
                failed.append((label, "GO types"))
        print(f"{label:28} {glp.returncode} {py.returncode} {tag}")


print("Case                         GLP comparison GO types (0 accepts, 1 rejects)")
probe("plural to numbers", "branch", "branches", "numbers")
probe("singular to numbers", "branch", "branches", "numbers", single=True)
probe("same type control", "branch", "branches", "branches")
probe("foxes to numbers", "fox", "foxes", "numbers")
probe("pets to numbers", "pet", "pets", "numbers")
probe("forbidden merge", "branch", "branches", "branch")
probe("numbers to wards", "number", "numbers", "wards")
probe("ward merge", "ward", "wards", "ward")
probe("ward merge with bad arrow", "ward", "wards", "ward", damaged=True)
print("Differences from strict checks:", failed)
sys.exit(bool(failed))

