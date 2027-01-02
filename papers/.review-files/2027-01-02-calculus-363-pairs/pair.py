"""python3 pair.py PATH/TO/GLP   (uses a disposable copy of the public namedact fixture)"""
from pathlib import Path
import tempfile,sys,subprocess,shutil,os
root=Path(sys.argv[1]).resolve()
base=root/'calculus'
sys.path.insert(0,str(root/'programs/vglp/cva/compiler'))
import cvgi
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    shutil.copytree(base/'tools',t/'tools')
    f=base/'tests/namedact'
    (t/'NAMES.txt').write_text((base/'NAMES.txt').read_text()+(f/'NAMES.txt').read_text())
    (t/'gr').mkdir()
    (t/'rev').mkdir()
    for name in ['Acquaintance','Identity','Probe-Desk']:
        src=f/'gr'/(name+'.txt')
        s=src.read_text()
        if name=='Probe-Desk':
            ls=s.splitlines()
            ls[2]=ls[2].rstrip('.')+'; in clause 3 Alice and Bob are possibly one person.'
            i=next(i for i,l in enumerate(ls) if l.startswith('2. '))
            ls[i]=ls[i].split('. Cancel:')[0]+' and Bob knows Alice.'
            ls.insert(i+1,ls[i].replace('2. ','3. ',1).replace('Cancel:','Undo:'))
            s='\n'.join(ls)+'\n'
        (t/'gr'/src.name).write_text(s)
    for tool in ['origins','syntax']:
        subprocess.run([sys.executable,'tools/'+tool+'.py']+(['Probe-Desk'] if tool=='syntax' else []),cwd=t,check=True)
    py=root/'programs/vglp/cva/compiler/cvgi.py'
    for flags in (['--term'], []):
        rows=subprocess.run([sys.executable,str(py),str(t),'Probe Desk',*flags],capture_output=True,text=True,check=True).stdout
        if flags:
            assert 'probe_desk_5' in rows and 'probe_desk_6' in rows
        else:
            print('Printed implications:',sum(l.startswith('Implication ') for l in rows.splitlines()))
    space,data=cvgi.load(str(t))
    m=cvgi.Mapping(space,data,['Probe Desk'])
    a,b=[d for d in m.acts if d['name'] in ('Cancel','Undo')]
    for z in (a,b): print(z['name'],z['N'],z['one'],z['C'],z['i'])
    assert a['one']!=b['one'] and a['N']!=b['N']
    print('same will',a['i']==b['i'])
    print(m.pairs(a),m.pairs(b),len(m.same_volition(a,b)),[(d['name'],d['fixed'],d['skip']) for d in m.cases if d['name'] in ('Cancel','Undo')])
    os.chdir(root)
