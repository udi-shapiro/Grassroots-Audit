import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve().parent))
import cvgi
s,d=cvgi.load(sys.argv[2])
m=cvgi.Mapping(s,d,['Probe Desk'])
for a in m.acts:
 if a['name']=='Cancel':
  print(a['N'],a['C'],a['H'],a['Q'])
for a in m.cases:
 if a['name']=='Cancel':
  print(a['N'],a['skip'],a['C'])
