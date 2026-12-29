"""Regression cases for the Calculus and Digital follow-up. Python 3.10+.

python3 checks.py
python3 checks.py --calculus /path/to/GLP/calculus --lean /path/to/Lean-Grassroots

The optional compiler replay runs code from a trusted GLP checkout in a temporary
copy. The Lean check reads source only. See the report for the exact revisions.
"""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def links():
    # One link, one issuer A, a distinct server, eligible presenters A, B and C.
    # All parties have undertaken Rendezvous. The server clock is initialized.
    # The state holds (registered, receipt, spent). Expiry is tested at Use.
    def use(state, presenter, expired=False, fix=False):
        registered, receipt, _ = state
        if not registered or receipt or expired or (fix and presenter == 'A'):
            return None
        return (True, presenter, False)

    def give(state):
        registered, receipt, _ = state
        # Alice and Bob in Give addresses have no permitted coincidence.
        if registered and receipt and receipt != 'A':
            return (False, None, True)
        return None

    reg = (True, None, False)
    spent = (False, None, True)
    assert use((False, None, False), 'B') is None
    assert use(reg, 'B', expired=True) is None
    pending = use(reg, 'B')
    assert use(pending, 'C') is None
    assert give(pending) == spent  # ticks cannot disable Give
    assert use(spent, 'B') is None
    stuck = use(reg, 'A')
    assert stuck and give(stuck) is None
    assert all(use(stuck, p) is None for p in 'ABC')
    assert use(reg, 'A', fix=True) is None
    assert all(give(use(reg, p, fix=True)) == spent for p in 'BC')
    print('Rendezvous: ordinary cases pass. Self-presentation blocks release.'
          ' The added test excludes it.')


def compiler(calculus):
    paths = ["abstract/Identity","abstract/Acquaintance","abstract/Time","abstract/Place","abstract/Encounters","digital/Digital-Identity","digital/Digital-Acquaintance","digital/Digital-Time","digital/Digital-Place","digital/Digital-Encounters","digital/Digital-Ward","digital/Digital-Friendship","digital/Digital-Guardians","digital/Services","digital/Rendezvous"]
    tools = 'names nameslines gcsas redundant syntax toglp'.split()
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        gr = root / 'gr'
        gr.mkdir()
        (root / 'tools').mkdir()
        for tool in tools:
            shutil.copy(calculus / 'tools' / (tool + '.py'), root / 'tools')
        shutil.copy(calculus / 'NAMES.txt', root)
        for name in paths:
            shutil.copy(calculus / name / 'logic-pragmas.txt', gr / (Path(name).name + '.txt'))

        def run(tool, *args, expected=0):
            result = subprocess.run([sys.executable, 'tools/' + tool + '.py', *args],
                                    cwd=root, text=True, capture_output=True)
            assert result.returncode == expected, result.stdout + result.stderr
            return result.stdout

        def line(name, act):
            data = (root / 'sasx' / (name + '.txt')).read_text()
            result, = [s for s in data.splitlines() if ' ■ ' + act + ': ' in s]
            return result

        out = run('gcsas')
        assert out.count('commute yes') == 15 and '15 contracts, 0 with a fault' in out
        assert '34 cases, 0 that differ' in run('syntax', '--test')
        out = run('syntax', expected=1)
        assert out.count('no introductory implication') == 6
        assert '15 contracts, 6 not syntactically grassroots' in out
        assert line('Encounters', 'Acquaint').startswith('Acquaintance:1 ')
        assert line('Digital-Encounters', 'Acquaint').startswith('Digital Acquaintance:1 ')
        assert line('Rendezvous', 'Acquaint').startswith('Digital Acquaintance:1 ')
        use = line('Rendezvous', 'Use link')
        give = line('Rendezvous', 'Give addresses')
        assert all(s in use for s in ['registered(Dave,Link,_)', '~expired(Dave,Link)',
                                       '~link_received(Dave,Link,_)'])
        assert 'Alice' not in use and '~registered(Dave,Link,Bob)' not in use
        assert 'expired(' not in give and 'possibly' not in give
        assert 'registered(Dave,Link,Alice), link_received(Dave,Link,Bob)' in give
        print('15 contracts and 34 syntax tests checked. Inherited Acquaint labels confirmed.')

        p = gr / 'Rendezvous.txt'
        before = p.read_text()
        condition = 'Dave has Link registered for any and'
        assert before.count(condition) == 1
        p.write_text(before.replace(condition, 'Dave has Link registered for any, '
                                    'Dave does not have Link registered for Bob and'))
        run('gcsas', 'Rendezvous')
        run('syntax', 'Rendezvous')
        assert '~registered(Dave,Link,Bob)' in line('Rendezvous', 'Use link')
        print('Compiler and syntax checker accept the proposed Use link condition.')

        def names(allow):
            return 'Alice and Bob are persons' + (', Alice is possibly Bob' if allow else '') + '.'

        for parent, child in [(False, True), (True, False)]:
            (gr / 'PairBase.txt').write_text(f"""PairBase
PairBase is a subcontract of Acquaintance.
{names(parent)}
1. ■ Tag: Alice may tag Bob, provided Alice is a person, Bob is a person and Alice knows Bob.
Logic pragmas.
Vocabulary: x has tagged y = tagged(x,y).
After x tags y: x has tagged y.
""")
            (gr / 'PairChild.txt').write_text(f"""PairChild
PairChild inherits from PairBase.
{names(child)}
Logic pragmas.
""")
            run('gcsas', 'PairChild')
            run('syntax', 'PairChild')
            assert line('PairBase', 'Tag') == line('PairChild', 'Tag')
            assert ('possibly Alice=Bob' in line('PairChild', 'Tag')) == parent
        print('Tag: both directions preserve the pairs at the origin.')


def lean_sources(root):
    sources = (root / 'Grassroots.lean').read_text()
    modules = re.findall(r'^import (Grassroots\.(?:Calculus|Digital)\.\w+)', sources, re.M)
    assert len(modules) == 29
    files = {m: (root / (m.replace('.', '/') + '.lean')).read_text() for m in modules}
    for module, body in files.items():
        assert not re.search(r'\b(sorry|admit)\b|^\s*(axiom|unsafe)\b', body, re.M), module
    syntax = files['Grassroots.Calculus.Syntax']
    assert 'n.originContract = G.name' in syntax
    assert 'a.originContract, a.originAct.name' in files['Grassroots.Calculus.Realising']
    axioms = (root / 'scripts/Axioms.lean').read_text()
    for theorem in ['digital_realisation', 'atomic_transactions', 'changes_of_no_guard',
                    'grassroots_item2', 'grassroots_contracts', 'runs_and_activities']:
        assert any(re.search(r'theorem (?:\w+\.)*' + theorem + r'\b', body)
                   for body in files.values()), theorem
        assert any(s.startswith('#print axioms ') and s.endswith(theorem)
                   for s in axioms.splitlines()), theorem
    print('29 Lean source files scanned. No kernel or axiom run performed.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O so assertions are enabled.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--calculus', type=Path)
    parser.add_argument('--lean', type=Path)
    args = parser.parse_args()
    links()
    if args.calculus:
        compiler(args.calculus)
    if args.lean:
        lean_sources(args.lean)
