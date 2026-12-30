"""Run with python3 probe.py GLP/calculus at 6c75734ac. Only temporary outputs.
Also accepts a generated abstract tree with gr/, tools/ and NAMES.txt.
Exit 1 for an incorrect rendering or a missed place on the new checker.
"""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def run(source):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "gr").mkdir()
        shutil.copytree(source / "tools", root / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(source / "NAMES.txt", root / "NAMES.txt")
        for name in ("Identity", "Acquaintance"):
            path = source / "abstract" / name / "logic-pragmas.txt"
            if not path.exists():
                path = source / "gr" / (name + ".txt")
            shutil.copyfile(path, root / "gr" / (name + ".txt"))
        sys.path.insert(0, str(root / "tools"))
        import gcsas as g
        generic = "x holds a bond due e = holding(x,bond(e))"
        specific = "x holds the fixed bond = holding(x,bond(5))"
        expected = "Alice holds the fixed bond"
        outputs = []
        for first, second in [(generic, specific), (specific, generic)]:
            fixture = f"""Specificity
Specificity is a subcontract of Acquaintance.
Alice is a person.
1. ■ Record: Alice may record the fixed bond.
Logic pragmas.
Vocabulary: {first}; {second}.
After x records the fixed bond: x holds the fixed bond.
"""
            (root / "gr/Specificity.txt").write_text(fixture, encoding="utf-8")
            for args in (["tools/gcsas.py"], ["tools/syntax.py", "Specificity"]):
                subprocess.run([sys.executable, *args], cwd=root, check=True)
            lex = g.World(g.NAMES_.names_in(str(root / "gr"))).lexicon("Specificity")
            inv, _ = g.inv_basic(lex)
            (lit,) = g.lits_of(expected, lex)
            assert lit == (False, "holding", ("Alice", "bond(5)"))
            rendered = g.phrase_of(lit, inv)
            assert g.lits_of(rendered, lex) == [lit]
            control = "Alice holds a bond due 6"
            assert g.phrase_of(g.lits_of(control, lex)[0], inv) == control
            print("First", first, "=>", rendered, flush=True)
            outputs.append(rendered)
        import syntax
        missing = False
        if hasattr(syntax, "atom_faults"):
            projection = """Projection
Projection is a subcontract of Acquaintance.
Alice, Bob and Carol are persons.
1. ■ Register: Alice may register, provided Alice is a person.
Logic pragmas.
Vocabulary: x tracks y = track(x); x is active = active(x).
After x registers: x is active.
"""
            (root / "gr/Projection.txt").write_text(projection, encoding="utf-8")
            lex = g.read_gr("Projection").own
            assert g.lits_of("Alice tracks Bob", lex) == g.lits_of("Alice tracks Carol", lex)
            missing = not syntax.atom_faults(lex.basic)
            if missing:
                subprocess.run([sys.executable, "tools/gcsas.py", "Projection"], cwd=root, check=True)
                subprocess.run([sys.executable, "tools/syntax.py", "Projection"], cwd=root, check=True)
            print("Unused place missed", missing)
        return int(missing or outputs != [expected, expected])


if __name__ == "__main__":
    sys.exit(run(Path(sys.argv[1]).resolve()))
