"""Reproduce the scope tests for both versions of Maths #40, file 73.
Run with python3 scope_checks.py. Standard library only. No GLP installation required.

This checks a finite fragment by evaluating the proposed rules independently of GLP.
In the first three tests, all variable letters are instantiated by distinct persons.
The last test uses one nonperson x with guardian a and two other persons y and z. All predicates
are simple primitive predicates except for the built-in person and undertaking rules.
The ownership and typing of predicates and the C1 witnesses are explained in the report.
The tested steps do not create agents. Test 4 starts after a creation and an undertaking. A step includes Will by exactly the stated guards,
followed by Act, so no will survives a step. No unguarded act is used.
"""
from dataclasses import dataclass
from itertools import permutations
import re

@dataclass(frozen=True)
class Act:
    contract: str
    origin: str
    head: frozenset
    body: frozenset
    guards: frozenset

def act(contract, origin, head, body, guards):
    return Act(contract, origin, frozenset(head.split()), frozenset(body.split()),
               frozenset(guards))

def variables(terms):
    return {v for t in terms for v in re.findall(r'(?<![a-zA-Z])([xyz])(?=[:)])', t)}

def subject(t):
    return t.lstrip('-')[0]

def check_form(a):
    terms = a.body | a.head
    subjects = {subject(t) for t in terms}
    assert variables(terms) == subjects and a.guards <= subjects and a.guards
    # W1 to W6 are immediate except W2 in this fragment.
    assert all('person' not in t and 'undertake' not in t for t in a.head)
    assert all(t[1:] in a.body for t in a.head if t.startswith('-'))
    assert all(any(subject(t) == v for t in a.body) for v in subjects)
    # W7. W8 holds because every variable is an agent of a literal.
    positive = {t for t in a.body if not t.startswith('-')}
    assert any(subjects <= ({g} | variables(a.head) |
               variables(t for t in positive if subject(t) == g)) for g in a.guards)
    # W9. Grow the union of components with a guard.
    reached = set(a.guards)
    for _ in subjects:
        for t in positive:
            vs = variables([t])
            if reached & vs:
                reached.update(vs)
    assert reached == subjects

def augments(a, b):
    return b.head <= a.head and b.body <= a.body and b.guards <= a.guards

def strict(a,b):
    return augments(a,b) and (a.head,a.body,a.guards) != (b.head,b.body,b.guards)

def setup(children):
    # Each person can undertake the root G and then each listed direct subcontract.
    return {v+':person' for v in 'xyz'} | {v+':undertake('+c+')'
        for c in ['G'] + children for v in 'xyz'}

def ready(s, a, rules):
    check_form(a)
    holds = lambda t: t[1:] not in s if t.startswith('-') else t in s
    r1 = all(map(holds,a.body)) and not any(map(holds,a.head))
    r2 = all(v+':undertake('+a.contract+')' in s for v in variables(a.body|a.head))
    # Each contract except G is a direct subcontract of G, with no descendants.
    r3 = not any(a.contract=='G' and b.contract != 'G' and a.origin==b.origin
                 and strict(b,a) and g+':undertake('+b.contract+')' in s
                 for b in rules for g in a.guards)
    # R4 and R5 are vacuous for these acts.
    return r1 and r2 and r3

def take(s, a, rules=()):
    assert ready(s,a,rules)
    return (s - {t[1:] for t in a.head if t.startswith('-')}) | {
        t for t in a.head if not t.startswith('-')}

def meet(v):
    return act('G','Acquaint',f'x:knows({v}) {v}:knows(x)',f'x:person {v}:person','x'+v)

def pay(v):
    return act('G','Pay',f'-x:ticket {v}:credit(x)',f'x:person {v}:person x:knows({v}) x:ticket','x')

issue = act('G','Issue','x:ticket x:issued','x:person -x:issued','x')
a,b = pay('y'),pay('z')
def initial(children):
    return take(take(take(setup(children),meet('y')),meet('z')),issue)

# 1. The proposed C1 covers both projections. Each component is enabled alone.
s = initial(['Batch'])
batch = Act('Batch','Batch',a.head|b.head,a.body|b.body,a.guards|b.guards)
assert all(augments(batch,p) and ready(s,p,()) for p in (a,b))
assert all(not ready(take(s,p),q,()) for p,q in permutations([a,b]))
assert len([t for t in take(s,batch) if ':credit(' in t]) == 2
assert len([t for t in take(s,a) if ':credit(' in t]) == 1
print('C1: one ticket funds two credits. Neither sequential order is possible.')

# 2. L limits Pay. B offers a booking, or even a second citation of Pay.
s = initial(['L','B'])
limit = Act('L','Pay',a.head,a.body|{'x:approved'},a.guards)
assert ready(s,a,[]) and not ready(s,a,[limit])
assert ready(s|{'x:approved'},limit,[limit])
for origin in ['Book','Pay']:
    book = Act('B',origin,a.head|{'x:booking(y)'},a.body,frozenset('xy'))
    assert augments(book,a) and strict(limit,a)
    rules = [limit,book]
    assert not ready(s,a,rules) and not ready(s,limit,rules)
    assert 'y:credit(x)' in take(s,book,rules)
    print('R3: direct and limited Pay blocked, Book ready with origin',origin)

# 3. V declares gamma a guardianship. No rule in file 73 requires a nonperson.
s = initial(['V'])
assign = act('V','Assign','x:gamma(z)','x:person z:person z:knows(x)','z')
ward = Act('V','WardPay',a.head,(a.body-{'x:person'})|{'x:gamma(z)','z:person'},frozenset('z'))
assert not ready(s,ward,())
s = take(s,assign)
assert 'x:person' in s and 'x' not in ward.guards
assert 'y:credit(x)' in take(s,ward)
print('Ward form: z spends the ticket of person x without x guarding the payment.')

# 4. At 119c17b, a person cannot occupy the ward position. A fresh person z can
# still take the guardian's place with no connection to x. See the reachability
# prefix in the review. Here x,y,z are the only participants of the tested act.
s = {'a:person','y:person','z:person','x:guardian(a)','a:ward(x)','x:knows(y)',
     'a:undertake(G)'} | {v+':undertake('+c+')' for v in 'xyz' for c in ['G','V']}
base = act('G','Confirm','x:confirmed(y)','x:person y:person x:knows(y)','xy')
check_form(base)
sub = act('V','WardConfirm','x:confirmed(y)','-x:person y:person x:knows(y) z:person','zy')
assert not ready(s|{'x:person'},sub,())
assert 'x:guardian(z)' not in s and 'a' not in sub.guards
assert 'x:confirmed(y)' in take(s,sub)
protected = Act('V','Protected',sub.head,sub.body|{'x:guardian(z)'},sub.guards)
assert not ready(s,protected,())
assert ready(s|{'x:guardian(z)'},protected,())
print('119c17b: person substitution blocked. An unrelated z can still guard for nonperson x.')
