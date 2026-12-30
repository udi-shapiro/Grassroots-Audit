"""python3 paper.py NEW/main.tex OLD/main.tex GLP/calculus/digital"""
from pathlib import Path
import re
import sys


def norm(s):
    s = re.sub(r'\\(?:begin|end)\{enumerate\}.*|\\setcounter\{enumi\}\{\d+\}|\\item|\\textbf|\\textit|\\par|\\pragmas\{Logic\}|[{}■○]|^\d+\. |^Logic pragmas\.$', '', s, flags=re.M)
    return s.replace(r'\_', '_').replace('~', ' ').replace('’', "'").split()


new, old, root = map(Path, sys.argv[1:])
body, appendix = new.read_text().split(r'\section{Pragmas}')
assert body == old.read_text().split(r'\section{Pragmas}')[0]
matched = {}
for name, block in re.findall(r'\\begin\{contractbox\}\{(.*?)\}(.*?)\\end\{contractbox\}', appendix, re.S):
    if name == 'Digital Identity':
        continue
    folder = (('Digital ' if name == 'Encounters' else '') + name).replace(' ', '-')
    lines = (root / folder / 'logic-pragmas.txt').read_text().splitlines()
    first = next(i for i, line in enumerate(lines) if line.startswith('Alice'))
    tokens = norm(block)
    assert tokens == norm('\n'.join(lines[first:])), name
    matched[name] = len(tokens)
print(matched)
assert len(matched) == 5 and sum(matched.values()) == 2742

