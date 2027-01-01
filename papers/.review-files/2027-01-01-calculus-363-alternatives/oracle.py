"""Exercise the Python model directly with isolated declarations."""
import sys
sys.path.insert(0,sys.argv[1])
from cvgi_run import Contract,World
c=Contract.__new__(Contract)
c.decl={x:dict(kind='primitive',mods=['counted'] if x=='shares' else []) for x in ['points','above','shares']}
w=World(c,['a'],[])
def val(x):return ('c',str(x))
def lit(p,*v):return ('lit',False,p,[('v','X')]+[('v',x) for x in v])
c.decl['beyond']=dict(kind='derived',head=lit('beyond','Y'),body=[lit('points','Z'),lit('above','Z','Y')])
s=w.c['a']
s['shares']={(val(2),)}
print('counts 0,1,2,3', [bool(list(w.true('a','shares',[val(n)],{}))) for n in range(4)])
s['points']={(val('j'),)}
for z in ['k','j']:
 s['above']={(val(z),val('y'))}
 ok=bool(list(w.holds(lit('beyond','Y'),dict(X=val('a'),Y=val('y')))))
 print('shared witness',z,ok)
 assert ok==(z=='j')
