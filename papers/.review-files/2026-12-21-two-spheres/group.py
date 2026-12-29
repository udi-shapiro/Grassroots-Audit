"""A Digital Children run after appointment. Pass Digital-Children.txt from sasx.
This tests the printed friendship and group premises. It starts with the
post-Create parent record, supplies each required Will, and assumes each
person has undertaken Digital Children. No bulk operations are used.
"""
import re
import sys
from pathlib import Path

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("python3 group.py digital/sasx/Digital-Children.txt")
rules = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    if ' ■ ' in line and ' <- ' in line:
        name, rule = line.split(' ■ ',1)[1].split(': ',1)
        assert name not in rules
        rules[name] = rule
people = {'a','b','d'}
# a = adult leader, b = minor, d = parent of b.
facts = {f'person({p})' for p in people} | {
    'minor(b)', 'parent(b,d)', 'child(d,b)', 'creator(d,b)',
    'knows(b,d)', 'knows(d,b)', 'friend(b,d)', 'friend(d,b)'}

def take(name, **sub):
    assert len(set(sub.values())) == len(sub)
    rule = re.sub(r'\b[A-Z][A-Za-z]*\b', lambda m: sub[m[0]], rules[name])
    rule = rule.split(' possibly ')[0].rstrip('.')
    head, rest = rule.split(' <- ')
    body, _, guards = rest.partition(' guarded by ')
    if guards:
        assert set(guards.split(', ')) <= people
    for lit in body.split(', '):
        assert (lit.lstrip('~') in facts) != lit.startswith('~'), (name,lit)
    for lit in head.split(', '):
        if lit.startswith('~'):
            facts.remove(lit[1:])
        else:
            assert lit not in facts
            facts.add(lit)
    print(name, head)
for name in ['Acquaint', 'Befriend']:
    take(name,Alice='a',Bob='d')
for name in ['Child acquaint','Child befriend']:
    take(name,Alice='b',Bob='a',Carol='d')
take('Create group', Alice='a',Grupo='g')
take('Join', Alice='a',Bob='d',Grupo='g')
take('Child join', Alice='a',Bob='b',Dave='d',Grupo='g')
take('Unfriend',Alice='a',Bob='b')
assert 'friend(a,b)' not in facts
take('Post',Alice='a',Bob='d',Grupo='g',Text='t')
take('Deliver',Alice='a',Bob='d',Carol='b',Grupo='g',Text='t')
take('Post',Alice='a',Bob='b',Grupo='g',Text='u')
take('Lapse',Alice='a',Bob='b',Grupo='g')
assert 'group_message(b,d,t,g,a)' in facts and 'posted(a,u,b,g)' in facts
assert 'member(b,g,a)' not in facts and 'listed(a,b,g)' not in facts
