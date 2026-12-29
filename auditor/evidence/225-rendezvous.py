"""Run in the scratch digital tree after gcsas.py Rendezvous 'Digital Encounters'.
Check the printed ground rules under fixed undertakings, signed link, knowledge and server premises.
"""
from pathlib import Path

lines = Path('sasx/Rendezvous.txt').read_text().splitlines()
def rule(name):
    [line] = [s for s in lines if '■ ' + name + ': ' in s]
    head, body = line.split(': ', 1)[1].split(' <- ')
    return head.split(', '), body.split(' guarded by ')[0].rstrip('.').split(', ')

def step(state, name, who='Bob'):
    head, body = rule(name)
    def holds(literal):
        atom = literal.lstrip('~').replace('Bob', who)
        return (atom in state) != literal.startswith('~')
    if not all(map(holds, body)) or any(map(holds, head)):
        return False
    for literal in head:
        atom = literal.lstrip('~').replace('Bob', who)
        (state.remove if literal.startswith('~') else state.add)(atom)
    return True

initial = {'knows(Bob,Dave)', 'knows(Carol,Dave)', 'knows(Alice,Dave)',
           'serial(Dave,Link,Serial)', 'link(Alice,Link,Dave)', 'rendezvous_server(Dave)'}
use, register, give = 'Use link', 'Invite by link', 'Give addresses'
s = initial.copy()
assert step(s, use) and not step(s, give)
assert step(s, register) and step(s, give)
assert step(s, use) and not step(s, give) and not step(s, register)
print('pre-registration receipt, release after registration, post-spend receipt, second release blocked')
s = initial.copy()
assert step(s, register) and step(s, use) and step(s, use, 'Carol')
assert step(s, give) and not step(s, give, 'Carol')
assert 'link_received(Dave,Link,Carol)' in s
print('two presenters, one release, losing receipt retained')
s = initial.copy()
assert step(s, register) and step(s, use)
s.add('expired(Dave,Link)')
assert not step(s, give) and not step(s, use, 'Carol')
print('externally supplied expiry blocks presentation and release')
