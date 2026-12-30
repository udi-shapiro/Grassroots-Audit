"""Run with Python 3.10+ and the path to GLP/calculus at 98fb1b6d8."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

src = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    shutil.copytree(src / "tests/citeone/gr", root / "gr")
    shutil.copy(src / "tests/citeone/NAMES.txt", root)
    (root / "tools").mkdir()
    for mod in "names nameslines gcsas redundant syntax toglp".split():
        shutil.copy(src / "tools" / (mod + ".py"), root / "tools")

    def run(tool, *args):
        return subprocess.run([sys.executable, "tools/" + tool + ".py", *args],
                              cwd=root, text=True, capture_output=True, check=True).stdout

    def change(file, old, new):
        path = root / "gr" / (file + ".txt")
        content = path.read_text()
        assert content.count(old) == 1
        path.write_text(content.replace(old, new))

    # Two different acts declared locally, each the sole Book in its clause.
    change("Probe-Twin", "Orga. Book:", "Orga.\n2. ■ Book:")
    change("Probe-Both", "Logic pragmas.", "2. ■ Second: Probe Twin:2 Book.\nLogic pragmas.")
    for name in ("Probe-Hall", "Probe-Heir", "Probe-Named", "Probe-Unnamed"):
        (root / "gr" / (name + ".txt")).unlink()
    out = run("gcsas")
    print(out)
    assert out.count("commute yes") == 4 and "4 contracts, 0 with a fault" in out
    names = ("Probe Twin", "Probe Both")
    assert "2 contracts, 0 not syntactically grassroots" in run("syntax", *names)
    lines = (root / "sasx/Probe-Both.txt").read_text().splitlines()
    a, = [s for s in lines if s.startswith("Probe Twin:1+Probe Both:1 ■ Book:")]
    b, = [s for s in lines if s.startswith("Probe Twin:2+Probe Both:2 ■ Second:")]
    assert "booking(" in a and "guest(" in a and "on_hold(" not in a
    assert "on_hold(" in b and "guest(" not in b and "booking(" not in b
    print(a, b, sep="\n")
    run("toglp", *names)
    for contract, second in [("Probe-Twin", "book_2"), ("Probe-Both", "second")]:
        term = (root / "glp" / (contract + ".glp.txt")).read_text()
        assert term.count("sas(book,") == term.count("sas(" + second + ",") == 1
    # The submitted Lean key has one image, and within cannot take both values.
    origins = [("Probe Twin", 1, "Book"), ("Probe Twin", 2, "Book")]
    assert len({(t, n) for t, i, n in origins}) == 1 < len(set(origins))
    print("Two separate acts and citations, one contract/name pair.")

    # Fresh reruns with one altered display name. Greet isolates C3 from
    # the separate requirement that some introductory act be present.
    (root / "gr/Probe-Twin.txt").unlink()
    for name in ("Acquaint", "Meet"):
        for directory in ("sas", "sasx", "flat", "gx", "back", "glp"):
            if (root / directory).exists():
                shutil.rmtree(root / directory)
        (root / "gr/Probe-Both.txt").write_text(f"""Probe Both
Probe Both inherits from Acquaintance.
Alice and Bob are persons.
1. ■ {name}: Acquaintance:1 Acquaint, only if Alice does not know Bob.
2. ■ Greet: Alice and Bob may jointly come to know each other, provided Alice is a person and Bob is a person.
Logic pragmas.
""")
        assert "3 contracts, 0 with a fault" in run("gcsas")
        result = subprocess.run([sys.executable, "tools/syntax.py", "Probe Both"],
                                cwd=root, capture_output=True, text=True)
        print(name, result.stdout)
        if name == "Acquaint":
            assert result.returncode == 1 and "C3," in result.stdout
        else:
            assert result.returncode == 0 and "1 contracts, 0 not syntactically grassroots" in result.stdout
            run("toglp", "Probe Both")
            term = (root / "glp/Probe-Both.glp.txt").read_text()
            meet, = [s for s in term.splitlines() if "sas(meet," in s]
            assert "not(atom(knows," in meet
    change("Probe-Both", ", only if Alice does not know Bob", "")
    assert "3 contracts, 0 with a fault" in run("gcsas")
    assert "1 contracts, 0 not syntactically grassroots" in run("syntax", "Probe Both")
    print("Pure rename accepted.")

# Optional diagnostic after regenerating the 81 contracts in a scratch tree.
if (src / "sasx").is_dir():
    import os
    os.chdir(src)
    sys.path.insert(0, str(src / "tools"))
    import gcsas
    import syntax
    import toglp

    total = misses = multiple = introductory = 0
    for contract in syntax.NM.names_in("sasx"):
        for entry in toglp.schemas(contract, agents=True):
            if entry["kind"] != "act":
                continue
            total += 1
            key = gcsas.key(entry)
            owner = key[0].rsplit(":", 1)[0]
            syntax.origin_of(entry)
            cache = syntax.ORIGINS[owner]
            if key not in cache:
                misses += 1
                candidates = [a for k, a in cache.items() if k[0] == key[0]]
                multiple += len(candidates) > 1
                introductory += any(syntax.is_introductory(a) for a in [entry, *candidates])
    print("Total, misses, multiple, introductory:", total, misses, multiple, introductory)
