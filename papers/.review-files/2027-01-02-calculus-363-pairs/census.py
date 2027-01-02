import os,sys,collections,pathlib
os.chdir(sys.argv[1])
sys.path.insert(0,os.path.abspath('tools'))
import syntax
within=collections.Counter()
allcases=collections.defaultdict(set)
n=0
for f in pathlib.Path('sasx').glob('*.txt'):
    acts=syntax.acts_of(f.stem)
    local=collections.defaultdict(set)
    for e in acts:
        key=tuple(frozenset((bool(neg),p,tuple(a)) for neg,p,a in e[k]) for k in ('head','body'))+(frozenset(e['guards']),)
        pair=frozenset(frozenset(p.split('=')) for p in e.get('same') or ())
        local[key].add(pair)
        allcases[key].add(pair)
        n+=1
    within[f.stem]=sum(len(v)>1 for v in local.values())
print(n,'within',sum(within.values()),'across',sum(len(v)>1 for v in allcases.values()))
