"""Reproduce the catalogue with Python 3.9+ on the reviewed checkouts.

python3 check.py /path/to/GLP-spheres /path/to/GLP-Website-site
Use GLP 394c3712a and Website-site b20ef294. The site and contract
tools are trusted project source at those commits. This runs only the
pinned parsing and catalogue sections of build.py, never a deployment.
Fresh output (including both sasx directories) goes into a temporary
directory printed at startup. Compiler runs can take several minutes.
"""
import json, re, os, csv, collections, sys, graphlib, tempfile, shutil, subprocess
from pathlib import Path
if not __debug__ or len(sys.argv)!=3:
    raise SystemExit("python3 check.py GLP-spheres GLP-Website-site")
source = Path(sys.argv[1]).resolve() / "calculus"
build = Path(sys.argv[2]).resolve() / "servers/peoplesweb/tools/build.py"
work = Path(tempfile.mkdtemp(prefix="spheres-review-"))
print(work, flush=True)
os.chdir(work)
ns=[]
for row in (source/'SPHERES.txt').read_text().splitlines():
    if ' | ' in row:
        n,s,h=row.split(' | ')
        ns.append([s,n.replace("'","").replace(' ','-'),n,h])
assert len(ns)==172
for s in ['abstract','digital']:
    for area in ['gr','rev','tools']:
        Path(s,area).mkdir(parents=True,exist_ok=True)
    for st,k,n,h in ns:
        if s!=st:continue
        for area,fn in [('rev','contract.txt'),('gr','logic-pragmas.txt')]:
            path=source/s/k/fn
            if not path.exists():
                assert area=='gr' and k.endswith('Basic-Democratic-Organ')
            else:
                shutil.copy(path,Path(s,area,k+'.txt'))
    for mod in ['names','nameslines','toglp','gcsas','syntax']:
        shutil.copy(source/'tools'/(mod+'.py'),Path(s,'tools'))
    shutil.copy(source/'NAMES.txt',s)
    with open(Path(s,'build.log'),'w') as log:
        subprocess.run([sys.executable,'tools/gcsas.py'],cwd=s,stdout=log,check=True)
    subprocess.run([sys.executable,'tools/syntax.py','--test'],cwd=s,check=True)
    with open(Path(s,'syntax.log'),'w') as log:
        code=subprocess.run([sys.executable,'tools/syntax.py'],cwd=s,stdout=log).returncode
    assert code==1 and 'not syntactically grassroots' in Path(s,'syntax.log').read_text().splitlines()[-1]
sys.path.insert(0,str(work/'abstract/tools'))
import names as NM
exec('\n'.join((source/'tools/spheres.py').read_text().splitlines()[418:442]))
B=build.read_text().splitlines()
def lines(i,j):return '\n'.join(B[i-1:j])+'\n'
exec(lines(97,99)+lines(246,292)+lines(327,337)+lines(350,439))
GLP='site'
ALONE=True
D={n:'Digital '+n for s,k,n,h in ns if s=='abstract'}
for s,k,n,h in ns:
 p=Path(GLP,'calculus',s,k);p.mkdir(parents=True,exist_ok=True)
 for t,f in [('rev','contract.txt'),('gr','logic-pragmas.txt')]:
  source=Path(s,t,k+'.txt').resolve()
  if source.exists() and not (p/f).exists():(p/f).symlink_to(source)
src={};out=[]
for SUB in ('Abstract','Digital'):
 s=SUB.lower()
 VILLAGERS=os.path.join(GLP,'calculus',s)
 texts={k:os.path.join(VILLAGERS,k,'contract.txt') for ss,k,n,h in ns if s==ss}
 NAMEID.clear();NAMES_RE[0]=None
 exec(lines(442,479))
 ss={n:k for st,k,n,h in ns if s==st}
 stats=collections.Counter()
 graph={}; rejects={};bad=[]
 syntax=Path(s,'syntax.log')
 if syntax.exists():
  for l in syntax.read_text().splitlines():
   if not l.startswith(' '):
    k=l.split()[0];rejects[k]=[]
   else:rejects[k].append(l.strip())
 checks={}
 for l in Path(s,'build.log').read_text().splitlines():
  if 'commute ' in l:
   left,right=l.split('commute ',1);checks[left.strip()]=right
 for st,k,n,h in ns:
  if s!=st:continue
  c=cat[k];t=read(texts[k]);lp=Path(s,'gr',k+'.txt')
  ps=parents(t);graph[n]=ps
  assert n==c['name']
  stats['edges']+=len(ps)
  if set(c['extends'])!=set(ss.get(p) for p in ps):print('diff web parents',n,ps,c['extends'])
  if any(p not in ss for p in ps):print('cross',n,ps)
  if lp.exists() and set(parents(lp.read_text()))!=set(ps): print('LP edge',n,ps,parents(lp.read_text()))
  typ='subcontract' if ' is a subcontract of ' in t.splitlines()[1] else 'inherits' if ps else 'root'
  notes=[]
  if s=='abstract':src[n]=(t,lp.read_text() if lp.exists() else '',ps,c,typ)
  if n in D.values():
   x=n[8:];tx,lx,px,cx,ty=src[x]
   stats['pairs']+=1
   assert c['textOfName']==x
   if [D[a] if a!='Identity' else 'Digital Proxy' for a in px]!=ps or typ!=ty:print('diff graph',n,ps,px,typ,ty)
   if c['clauses'][:len(cx['clauses'])]!=cx['clauses']:print('diff text',n)
   if n!='Digital Identity' and lx:
    ll=rename(lx,D).split('\n');ll[0]=n;ll[1]=re.sub(r"(?<![A-Za-z])Digital Identity(?![A-Za-z])","Digital Proxy",ll[1]);ll[1]=re.sub(r' \([^()]*\)\.$','.',ll[1])
    val='\n'.join(ll).replace('Gossip has a *gossip protocol*','Digital Gossip has a *gossip protocol*')
    if val!=lp.read_text():print("LP diff",n)
    else:stats['matchedLP']+=1
   raw='\n'.join(tx.splitlines()[2:]);rn='\n'.join(rename(tx,D).splitlines()[2:])
   if raw!=rn:
    cnt=rn.count('Digital ')-raw.count('Digital ')
    stats['citations']+=cnt;stats['cited']+=1;notes.append(str(cnt)+' renamed references in tool text only')
   if n=='Digital Identity':print('identity',c['preamble'])
  stats['clauses']+=len(c['clauses'])
  pre=Path(s,'sasx',k+'.txt')
  acts=[l for l in pre.read_text().splitlines() if ' <- ' in l] if pre.exists() else []
  wild=sum(bool(re.search(r'(?:\(|,)_(?:,|\))',l.split(' <- ')[0])) for l in acts)
  stats['actrows']+=len(acts);stats['wild']+=wild;stats['nwild']+=bool(wild)
  if not lp.exists():result='no pragmas'
  elif k not in rejects:result='pending'
  elif not rejects[k]:result='pass'
  else:result=', '.join(sorted(set(re.findall(r'(?:: |^)(W\d|C\d|Q|R\d),',' '.join(rejects[k]))))) or 'no introduction'
  stats[result]+=1
  if result not in ('pass','no pragmas','pending'):bad.append((n,result))
  out.append([s,n,h,typ,' | '.join(ps),len(c['clauses']),len(acts),checks.get(n,'-'),result,wild,' | '.join(notes),' | '.join(rejects.get(k,[]))])
 print(s,len(graph),len(list(graphlib.TopologicalSorter(graph).static_order())),stats,bad)
with open('catalogue.csv','w') as f:
 w=csv.writer(f);w.writerow(['sphere','name','source','relation','parents','short clauses','expanded rows with arrow','commute / return / recover','syntax check','wildcard head rows','short page note','checker detail']);w.writerows(out)

def acts(path):
    return collections.Counter(line.replace("Digital ","") for line in path.read_text().splitlines() if " <- " in line)
pairs=list(Path("abstract/sasx").glob("*.txt"))
assert len(pairs)==72
for path in pairs:
    assert acts(path)==acts(Path("digital/sasx","Digital-"+path.name)),path
assert len(out)==172 and not any(row[8]=='pending' for row in out)
print("All 72 expanded pairs agree after name substitution.")
print("Per-contract evidence",work/'catalogue.csv')
