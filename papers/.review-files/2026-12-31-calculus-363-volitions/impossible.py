"""python3 impossible.py OUT/abstract
Use a trusted expanded tree. A contradiction in a body cannot hold in any state.
"""
import shutil,sys,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
src=Path(sys.argv[1])
with TemporaryDirectory() as tmp:
    root=Path(tmp)
    shutil.copytree(src/'tools',root/'tools')
    shutil.copyfile(src/'NAMES.txt',root/'NAMES.txt')
    (root/'gr').mkdir()
    for f in ['Identity','Acquaintance','Friendship']:
        shutil.copyfile(src/'gr'/(f+'.txt'),root/'gr'/(f+'.txt'))
    p=root/'gr/Friendship.txt'
    old='Bob is a person and Alice and Bob know each other'
    assert p.read_text().count(old)==1
    p.write_text(p.read_text().replace(old,'Bob is a person, Alice and Bob know each other and Alice does not know Bob'))
    subprocess.run([sys.executable,'tools/gcsas.py'],cwd=root,check=True)
    line,=[s for s in (root/'sasx/Friendship.txt').read_text().splitlines() if '■ Befriend:' in s]
    body=set(line.split(' <- ')[1].split(' guarded by ')[0].split(', '))
    assert {'knows(Alice,Bob)','~knows(Alice,Bob)'} <= body
    subprocess.run([sys.executable,'tools/syntax.py','Friendship'],cwd=root,check=True)
    print("Reproduced: impossible body passes both checks")
