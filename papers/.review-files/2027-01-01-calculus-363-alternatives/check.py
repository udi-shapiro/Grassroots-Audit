"""Independent finite controls. Run from a folder containing the two expanded spheres."""
from pathlib import Path
import re,sys
from collections import Counter
for folder in map(Path,sys.argv[1:]):
 total=0
 for f in (folder/'origins').glob('*.txt'):
  keys=[re.sub(r', sentence \d+$','',s.split(': ',1)[1]) for s in f.read_text().splitlines() if s]
  counts=Counter(keys)
  assert all(v==1 for v in counts.values()),(f,counts.most_common(1))
  total+=len(keys)
 print(folder,total,'singletons')
 e=next(s for f in (folder/'sasx').glob('*Encounters.txt') for s in f.read_text().splitlines() if '■ Encounter: ' in s)
 h,b=e.split(' <- ')
 assert 'Spot' not in h and b.count('Spot')==2
 assert h.replace('Spot','East')==h.replace('Spot','West')
 assert b.replace('Spot','East')!=b.replace('Spot','West')
 a=next(s for f in (folder/'sasx').glob('*Friendship.txt') for s in f.read_text().splitlines() if '■ Unfriend: ' in s)
 def ground(x,y):
  t=a.split('■ Unfriend: ')[1].replace('Alice',x).replace('Bob',y)
  pair,q=t.split(' guarded by ')
  return tuple(frozenset(z.split(', ')) for z in pair.split(' <- ')),q
 r,q=ground('p','q')
 s,q2=ground('q','p')
 assert r==s and q!=q2
# Two-state lasso, each row is a set of (branch, guard set) witnesses.
def owed(cycle):
 return set.intersection(*({q for _,q in row} for row in cycle))
assert owed([{('b','A')},{('h','A')}])=={'A'}
assert not owed([{('b','A')},{('b','B')}])
# Counted prefix and the paper's beyond example. z is one shared witness.
assert {m for m in range(4) if 1<=m<=2}=={1,2}
assert not any(z in {'a'} and (z,'y') in {('b','y')} for z in ['a','b'])
assert any(z in {'a'} and (z,'y') in {('a','y')} for z in ['a','b'])
print('finite controls passed')
