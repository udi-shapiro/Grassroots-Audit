"""Run with python3 -I identity.py /path/to/GLP. Uses only temporary files."""
import subprocess, tempfile, sys, shutil
from pathlib import Path

root = Path(sys.argv[1]).resolve()
base = root / 'calculus'
suite = base / 'tests/namedact'
compiler = root / 'programs/vglp/cva/compiler/cvgi.py'
name = 'Probe Close'
b = 'Alice has a booking of Slot with Bob'
k = 'Bob knows Alice'
cases = [
    ('pairs', b + ' and ' + k, '', False),
    ('order', k + ' and ' + b, '', False),
    ('duplicate', b + ' and ' + k + ' and ' + k, '', False),
    ('body', b + ' and ' + k + ' and Alice knows Bob', '', True),
    ('guards', b + ' and ' + k, ', with the consent of Bob', True),
]
def run(program, *args):
    return subprocess.run([sys.executable, str(program), *args], cwd=t,
                          text=True, capture_output=True)
for label, body, consent, ok in cases:
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t/'gr').mkdir()
        (t/'rev').mkdir()
        shutil.copytree(base/'tools', t/'tools')
        (t/'NAMES.txt').write_text((base/'NAMES.txt').read_text()+(suite/'NAMES.txt').read_text())
        for f in ['Acquaintance', 'Identity', 'Probe-Close']:
            src = suite/'gr'/(f+'.txt')
            lines = src.read_text().splitlines()
            if f == 'Probe-Close':
                i = next(i for i,l in enumerate(lines) if l.startswith('3. '))
                lines[i] = lines[i].split(', provided')[0]+consent+', provided '+body+'.'
            (t/'gr'/src.name).write_text('\n'.join(lines)+'\n')
            (t/"rev"/src.name).write_text("\n".join(lines).split("Logic pragmas.")[0])
        result=run('tools/origins.py')
        assert not result.returncode, result.stdout+result.stderr
        checks=[run('tools/syntax.py','Probe-Close')]
        checks.extend(run(compiler,str(t),name,*flags) for flags in (['--term'],['--terms'],[]))
        print(label,[r.returncode for r in checks])
        for i,r in enumerate(checks):
            if ok:
                assert r.returncode==0, r.stdout[:300]+r.stderr[:300]
            else:
                assert r.returncode!=0 and 'C3, it is one implication' in r.stdout+r.stderr, r.stdout[:300]+r.stderr[:300]
                if i: assert not r.stdout
        if ok:
            rows=[s for s in checks[-1].stdout.splitlines() if s.startswith('Implication ') and (' Undo ' in s or ' Cancel ' in s)]
            assert len(rows)==2,rows
            print(rows)
            code = """import cvgi,sys
space,data=cvgi.load(sys.argv[1])
m=cvgi.Mapping(space,data,['Probe Close'])
a,b=[d for d in m.acts if d['name'] in ('Cancel','Undo')]
assert a['C']!=b['C'] and a['i']!=b['i'] and not m.same_volition(a,b)
print(a['C'],b['C'])
"""
            subprocess.run([sys.executable, '-c', code, str(t)], cwd=compiler.parent,check=True)
