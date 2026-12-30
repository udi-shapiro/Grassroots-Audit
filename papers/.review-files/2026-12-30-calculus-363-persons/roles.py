"""Audit #363, reply 8227503750. Run with Python 3 and assertions enabled.
python3 roles.py GLP/calculus OUT ASSUMPTIONS PLAYS
OUT/{abstract,digital}/sasx are fresh expansions. ASSUMPTIONS is the comparison
script path. PLAYS is the public plays.py from 68e8e821e. Use trusted checkouts.
Copies only. No network or runtime. The mutation is supposed to be caught.
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

root, out, compare, plays = [Path(x).resolve() for x in sys.argv[1:]]
targets = {
    "Digital-Encounters": {"Open place": "Alice"},
    "Rendezvous": {"Open server": "Carol", "Sign link": "Alice", "Use link": "Bob",
                   "Permit": "Alice Bob", "Withdraw": "Bob"},
    "Directory": {"Open directory": "Carol", "Ask to verify": "Alice", "List me": "Alice",
                  "List me unshown": "Alice", "Lookup": "Bob", "Lookup by address": "Bob"},
    "Anonymous-Rendezvous": {"Make key": "Alice", "Learn key": "Alice"},
}
for name, roles in targets.items():
    lines = (out / "digital/sasx" / (name + ".txt")).read_text().splitlines()
    for act, people in roles.items():
        line, = [l for l in lines if "■ " + act + ": " in l]
        body = line.split(" <- ")[1].split(" guarded by ")[0]
        for x in people.split():
            assert "person(" + x + ")" in body.split(", "), (name, act, x)
print("15 direct person preconditions across 14 acts")


def run(args, cwd):
    p = subprocess.run([sys.executable, "-B", *args], cwd=cwd, capture_output=True, text=True)
    if p.returncode not in (0, 1) or "Traceback" in p.stderr:
        raise RuntimeError(p.stdout + p.stderr)
    return p.stdout


with TemporaryDirectory() as temp:
    w = Path(temp)
    for s in ("digital", "abstract"):
        shutil.copytree(out / s / "sasx", w / s / "sasx")
    d = w / "digital"
    shutil.copytree(out / "digital/gr", d / "gr")
    shutil.copytree(out / "digital/origins", d / "origins")
    shutil.copytree(root / "tools", d / "tools", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copyfile(root / "NAMES.txt", d / "NAMES.txt")
    shutil.copyfile(plays, d / "tools/plays.py")
    before = run([compare, root, w, "roles"], w)
    assert "21 plays, 0 faults" in run(["tools/plays.py"], d)
    old = "Sign link: link(Alice,Link,Dave) <- person(Alice), "
    new = "Sign link: link(Alice,Link,Dave) <- "
    copies = 0
    for f in (d / "sasx").glob("*.txt"):
        t = f.read_text()
        copies += t.count(old)
        if old in t:
            f.write_text(t.replace(old, new))
    assert copies
    after = run([compare, root, w, "roles"], w)
    played = run(["tools/plays.py"], d)
    assert "21 plays, 1 faults" in played and "FAULT: ready" in played
    print(copies, "expanded copies changed. The negative play caught the missing condition.")
    for name, log in (("original", before), ("mutant", after)):
        print(name, [s for s in log.splitlines() if s.startswith(("FAIL", "open: Rendezvous:2 Sign link"))])
        print(re.findall(r"^\d+ roles.*", log, flags=re.M))
    if not any("Sign link" in s and s.startswith("FAIL") for s in after.splitlines()):
        sys.exit("The role comparison did not flag Sign link as a failure.")
