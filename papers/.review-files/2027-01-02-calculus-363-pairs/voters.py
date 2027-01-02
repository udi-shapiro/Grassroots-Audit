"""python3 voters.py /path/to/GLP  (Python voter check only)"""
from pathlib import Path
from tempfile import TemporaryDirectory
import re, subprocess, sys
root=Path(sys.argv[1]).resolve()/'programs'
checker=root/'vglp/cva/compiler/cvgi_voters.py'
tests=root/'tests/vglp/cvgi'
def run(path):
    r=subprocess.run([sys.executable,str(checker),str(path),'--why'], text=True,capture_output=True,check=True)
    print(path.name,r.stdout.strip(),*[l for l in r.stderr.splitlines() if l.startswith('Bob votes in rendezvous_35')])
    return r.stdout
assert "recipient('reach_3','Bob')" in run(tests/'reach.term')
rv=tests/'rendezvous.term'
key="recipient('rendezvous_35','Bob')"
assert key not in run(rv)
# Sensitivity test only. Do not change delivery atoms or the input files.
with TemporaryDirectory() as tmp:
    for n in range(1,6):
        names=['judges_end','serial','permission_of','recipient','service'][:n]
        def sub(m):
            return m[0].replace("'address',","") if m[1] in names else m[0]
        path=Path(tmp)/('omit-'+'-'.join(names)+'.term')
        path.write_text(re.sub(r"computable\('([^']+)'.*?\]\)",sub,rv.read_text()))
        result=run(path)
    assert key in result
