"""python3 mapping.py PATH/TO/cvgi.py out/digital"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve().parent))
import cvgi
space,data=cvgi.load(sys.argv[2])
m=cvgi.Mapping(space,data,['Digital Liquid DAO'])
for k in m.cases:
    if k['name'] in ('Delegate','Delegate own','Delegate to the steward','Count for','Count own for'):
        print(k['name'],k['fixed'],k['ags'],k['skip'],k['C'])
m=cvgi.Mapping(space,data,['Digital Friendship'])
d=next(x for x in data if x['name']=='Befriend' and x['contract']=='Digital Friendship')
for key in ('H','B','Q'):
    for how,ls in [('reverse',d[key][::-1]),('repeat',d[key]*2),('drop',d[key][1:])]:
        t=cvgi.Mapping(space,data+[dict(d,name='Alias',**{key:ls})],['Digital Friendship'])
        a,b=[k for k in t.acts if k['name'] in ['Befriend','Alias'] and k['contract']=='Digital Friendship']
        print(key,how,a['C']==b['C'],len(t.same_volition(a,b)),b['skip'])
