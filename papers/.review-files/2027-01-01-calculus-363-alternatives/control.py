from pathlib import Path
import shutil,subprocess,sys
root=Path(sys.argv[1]).resolve()
o=Path('control')
shutil.copytree(root/'tests/namedact',o)
shutil.copytree(root/'tools',o/'tools')
(o/'NAMES.txt').write_text((root/'NAMES.txt').read_text()+(o/'NAMES.txt').read_text())
for n in ['Apart','Made','Others','Value']:
 (o/'gr'/('Probe-'+n+'.txt')).unlink()
def run():
 for t in [['origins'],['syntax','Probe-Desk']]:
  subprocess.run([sys.executable,'tools/'+t[0]+'.py',*t[1:]],cwd=o,check=True)
 for d in ['sasx','origins']:
  for s in (o/d/'Probe-Desk.txt').read_text().splitlines():
   if 'Probe Desk:2 ' in s:print(s)
run()
shutil.copytree(o,Path('original'))
p=o/'gr/Probe-Desk.txt'
s=p.read_text()
b='Alice may cancel the booking of Slot with Bob, provided Alice has a booking of Slot with Bob.'
assert s.count(b)==1
p.write_text(s.replace('2. ■ Cancel:',f'2. ■ Undo: {b} Undo: Alice may cancel the hold of Slot with Bob, provided Alice has Slot on hold with Bob. Cancel:'))
run()
# Reconstruct the neighbourhood used by Contract.named, at equal role values.
import re
orig=(o/'origins/Probe-Desk.txt').read_text().splitlines()
lines=[s for s in (o/'sasx/Probe-Desk.txt').read_text().splitlines() if ' <- ' in s]
assert len(orig)==len(lines)
groups={}
for entry,line in zip(orig,lines):
 if not entry.startswith('Probe Desk:2 '): continue
 label=re.sub(r', sentence \d+$','',entry.split(': ',1)[1])
 groups.setdefault(label,set()).add(line.split(': ',1)[1])
assert len(groups)==2
left,right=groups.values()
b,=left&right
u,=left-right
h,=right-left
def named(x):return set.union(*(s for s in groups.values() if x in s))
assert b in named(h) and h in named(b) and named(b)!=named(h)
print('Shared booking branch',len(named(b)),'other branches',len(named(u)),len(named(h)))
