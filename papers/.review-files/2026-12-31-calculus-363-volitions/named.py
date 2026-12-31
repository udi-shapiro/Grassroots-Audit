"""python3 named.py PATH/TO/cvgi.py EXPANDED/digital
Run separately on each compiler. The final five cases mutate only in-memory
compiler records. They test key construction, not source admissibility.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]).resolve().parent))
import cvgi
space,data=cvgi.load(sys.argv[2])
m=cvgi.Mapping(space,data,['Digital Bonds'])
for name in ['Swap','Redeem']:
    print(name,sorted(set((d["N"],d.get("C")) for d in m.cases if d["name"]==name)))
def pairs(m,a,b):
    return [(d['N'],e['N'],len(s)) for d in m.cases if d['name']==a and not d['skip']
            for e in m.cases if e['name']==b and not e['skip'] and (s:=m.same_volition(d,e))]
print('Swap/Redeem',pairs(m,'Swap','Redeem'))
m=cvgi.Mapping(space,data,['Digital Friendship'])
print('Unfriend/self',pairs(m,'Unfriend','Unfriend'))
d=next(x for x in data if x['name']=='Befriend' and x['contract']=='Digital Friendship')
for name,fields in [('Alias',{}),('BodyOrder',{'B':d['B'][::-1]}),('Reversed',{'Q':d['Q'][::-1]}),('DifferentBody',{'B':d['B'][1:]}),('OnePair',{'one':[('Alice','Bob')]})]:
    assert d['one']==[]
    t=cvgi.Mapping(space,data+[dict(d,name=name,**fields)],['Digital Friendship'])
    print(name,pairs(t,'Befriend',name),[(k['N'],k.get('C')) for k in t.acts if k['name'] in ['Befriend',name]])
