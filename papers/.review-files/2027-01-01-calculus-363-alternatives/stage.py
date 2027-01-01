import sys,shutil
from pathlib import Path as P
root=P('C/calculus')
sys.path.insert(0,str(root/'tools'))
import spheres as s
for d in ['abstract','digital']:
 o=P('out',d)
 for z in ['gr','rev']: (o/z).mkdir(exist_ok=True,parents=True)
 shutil.copytree(root/'tools',o/'tools',dirs_exist_ok=True)
 shutil.copy(root/'NAMES.txt',o)
 for line in (root/'SPHERES.txt').read_text().splitlines():
  if f' | {d} | ' not in line:continue
  name=line.split(' | ')[0]
  n=s.NM.file_of(name)
  shutil.copy(root/d/n/'logic-pragmas.txt',o/'gr'/(n+'.txt'))
  (o/'rev'/(n+'.txt')).write_text(s.digital_contract(name) if d=='digital' else (root/d/n/'contract.txt').read_text())
