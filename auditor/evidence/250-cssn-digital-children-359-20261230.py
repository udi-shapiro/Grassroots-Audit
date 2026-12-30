"""Bounded Digital Children checks for audit PR 359 (Python 3.10+).
Run from EShapiro2/GLP ac4d1f1e4539c557412e4ccff37c4b4f1f9f1f4e.
Model selected signed literals and wildcard updates with consenting guards.
The two agreement queries follow programs/vglp/cva/algorithms/children.glp.
This checks concrete transitions only. No compiler, scheduler or UI is run.
"""
import ast
import re
from pathlib import Path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

lines = Path("programs/tests/vglp/cvgi/children.term").read_text().splitlines()
rules = {}
for part in lines[0].split("vgi(")[1:58]:
    # Read a literal VGI without evaluating embedded code.
    expr = ast.parse("vgi(" + part.removesuffix(","), mode="eval").body
    rules[int(expr.args[0].value.split("_")[-1])] = expr.args[1:3]
roles = {int(i): re.findall(r"v\('([^']+)'", args) for i, args in
         re.findall(r"act\((\d+),'digital_children_\d+','[^']+',\[([^\]]*)\]", lines[4])}

def holds(state, fact):
    owner, pred, *args = fact
    if pred == 'knows' and args == [owner]:
        return True
    if pred in ('all_agreed_guardian', 'all_agreed_end'):
        proposer, target = args
        required = {row[2] for row in state if row[:2] == (owner, 'has_guardian')}
        required.discard(proposer)
        if pred == 'all_agreed_end':
            required.discard(target)
        return all((owner, pred[4:], voter, target) in state for voter in required)
    return fact in state

def step(state, number, **env):
    effects, requirements = rules[number]
    assert set(env) == set(roles[number]), (number, env, roles[number])
    def literal(node):
        assert node.func.id in ('pos','neg') and node.args[0].func.id == 'at'
        owner, pred, args = node.args[0].args
        values = []
        for arg in args.elts:
            if isinstance(arg, ast.Name):
                assert arg.id == 'any'
                values.append(None)
            else:
                assert arg.func.id == 'var'
                values.append(env[arg.args[0].value])
        return node.func.id == 'pos', (env[owner.value], pred.value, *values)
    for req in requirements.elts:
        sign, fact = literal(req)
        assert None not in fact
        if holds(state, fact) != sign:
            return None
    out = state.copy()
    for eff in effects.elts:
        sign, fact = literal(eff)
        if sign:
            out.add(fact)
        else:
            out = {row for row in out if len(row) != len(fact) or
                   any(b is not None and a != b for a,b in zip(row,fact))}
    return out

def take(state, number, **env):
    result = step(state, number, **env)
    assert result is not None, (number, env)
    return result

# Start after the three persons have undertaken the contract. Replay the
# fixture through Bob's vote against Dana, then branch before End guardian.
state = {(p, 'person') for p in ['alice','bob','dana']}
for line in Path('programs/cssn/scenes/guardians.seen').read_text().splitlines():
    match = re.search(r'digital_children_(\d+)\(([^)]+)\)', line)
    if not match or match[1] == '0':
        continue
    n = int(match[1])
    # Use explicit role assignments for the fixture. The committed tuple's
    # order can differ from the interface declaration.
    order = {14: 'Bob Alice', 1: 'Alice Bob', 16: 'Alice Wendy', 25: 'Alice Bob Wendy',
             26: 'Alice Bob Wendy', 52: 'Dave Wendy Alice', 19: 'Carol Wendy Bob',
             54: 'Bob Carol Wendy', 56: 'Bob Carol Wendy'}
    state = take(state, n, **dict(zip(order[n].split(), match[2].split(', '), strict=True)))
    if n == 56:
        break
vote = ('carol','agreed_end','bob','dana')
assert vote in state
appointment = dict(Carol='alice', Bob='dana', Wendy='carol')
ballot = dict(Carol='bob', Bob='dana', Wendy='carol')
# The sibling control changes who cast the vote. Dana knows Bob after
# Introduce friend (52) in the fixture, and both are still guardians.
outgoing = take(state, 56, Carol='dana', Bob='bob', Wendy='carol')
for exit_rule in (20, 22, 21):
    control = take(outgoing, exit_rule, **appointment)
    assert ('carol', 'agreed_end', 'dana', 'bob') not in control
    left = take(state, exit_rule, **appointment)
    assert (vote in left) == (exit_rule != 21)
    if exit_rule == 22:
        left = take(left, 26, Alice='alice', Bob='dana', Wendy='carol')
    renewed = take(take(left, 54, **ballot), 19, **appointment)
    assert (step(renewed, 21, **appointment) is not None) == (exit_rule != 21)
    if vote in renewed:
        withdrawn = take(renewed, 57, **ballot)
        assert step(withdrawn, 21, **appointment) is None
        assert step(take(withdrawn, 56, **ballot), 21, **appointment) is not None
    print('exit', exit_rule, 'old removal vote usable after reappointment:', vote in renewed)

parent = dict(Alice='alice', Wendy='carol')
base = take({('alice','person')}, 16, **parent)
group = dict(Alice='alice', Grupo='class')
joined = take(take(base, 4, **group), 42, **group, Wendy='carol')
closed = take(joined, 5, **group)
assert step(closed, 4, **group) is None
withdrawn = take(closed, 45, **parent, Bob='alice', Grupo='class')
for fact in [('alice','listed','carol','class'), ('carol','member','class','alice')]:
    assert fact in closed and fact not in withdrawn
print('guardian-leader withdrawal removed both records, group name reuse blocked')

pair = dict(Alice='alice', Wendy='carol', Will='will')
siblings = take(take(take(base,16,Alice='alice',Wendy='will'),30,**pair,Bob='alice'),32,**pair)
members = take(take(siblings,38,**parent,Grupo='club'),44,**pair,Grupo='club')
post = dict(Alice='carol', Wendy='will', Grupo='club')
posted = take(members,36,**post,Text='old')
retired = take(posted,17,**parent)
for n, args in [(36,dict(**post,Text='new')), (13,dict(Alice='carol',Bob='will',Grupo='club',Text='old')),
                (3,dict(Alice='alice',Bob='carol',Text='hello'))]:
    assert step(posted,n,**args) is not None and step(retired,n,**args) is None
print('retirement blocked new post, delivery to leader and direct message with live controls')
