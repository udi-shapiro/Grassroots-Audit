"""Checks for Grassroots-Audit PR 319, Calculus 5ec0638, 20 December 2026.

Run with python3 scope_checks.py. Standard library only. Do not disable assertions.
This is a finite, independent fragment, not a parser or the GLP implementation.
Distinct letters in an act denote distinct agents. Values of :person in the sets
encode the fixed interpretation, not writes. Primitive facts have unambiguous
owners here. All steps tested by take are guarded, with no creation, new
undertakings, or remaining wills. The report supplies the C1 witnesses and the
prefixes for the ward tests. The last checks are diagnostics for the papers, as explained in the report.
"""
from dataclasses import dataclass
from itertools import permutations
import re

if not __debug__:
    raise SystemExit("Run without -O to enable the checks.")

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
    assert all(g+':person' in s for g in a.guards)  # each can Will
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


def combine(p, q):
    return Act('Batch', 'Batch', p.head | q.head, p.body | q.body,
               p.guards | q.guards)

def serial(s, parts, target, rules=()):
    # Diagnostic for these examples only. No local effects in target.
    for order in permutations(parts):
        tmp = s
        for part in order:
            if not ready(tmp, part, rules):
                break
            tmp = take(tmp, part, rules)
        else:
            if tmp == target:
                return True
    return False

# 1. Both C1 witnesses use the same ticket. Neither order can pay twice.
s = initial(['Batch'])
batch = combine(a,b)
assert all(augments(batch,p) and ready(s,p,()) for p in (a,b))
double_result = take(s,batch)
assert len([t for t in double_result if ':credit(' in t]) == 2
assert len([t for t in take(s,a) if ':credit(' in t]) == 1
assert not serial(s,[a,b],double_result)
print('1  C1 admits two credits for one ticket. Both orders fail.')

# Positive control. The second payer z spends z's own ticket.
s2 = take(take(s,act('G','Acquaint','z:knows(y) y:knows(z)',
                     'z:person y:person','zy')),
          act('G','Issue','z:ticket z:issued','z:person -z:issued','z'))
other = act('G','Pay','-z:ticket y:credit(z)',
            'z:person y:person z:knows(y) z:ticket','z')
pair = combine(a,other)
assert all(augments(pair,p) and ready(s2,p,()) for p in (a,other))
assert serial(s2,[a,other],take(s2,pair))
print('1+ Two independent tickets give the same result in a serial execution.')

# 2. L limits Pay. B adds a booking. The sibling test isolates C1 and R3.
s = initial(['L','B'])
limit = Act('L','Pay',a.head,a.body|{'x:approved'},a.guards)
assert ready(s,a,[]) and not ready(s,a,[limit])
for origin in ['Book','Pay']:
    book = Act('B',origin,a.head|{'x:booking(y)'},a.body,frozenset('xy'))
    assert augments(book,a) and strict(limit,a)
    rules = [limit,book]
    assert not ready(s,a,rules) and not ready(s,limit,rules)
    assert 'y:credit(x)' in take(s,book,rules)
    print('2  Pay in G and L blocked. Book succeeds with origin',origin)

approved = s | {'x:approved'}
assert ready(approved,limit,[limit])
assert not serial(approved,[a],take(approved,limit,[limit]),[limit])
assert serial(approved,[a],take(approved,limit,[limit]))
print('2+ Approved Pay in L succeeds. Requiring ordinary G readiness would reject it.')

# Testing only extra body literals ignores a promise to seek a second guard.
joint = Act('L','Pay',a.head,a.body,frozenset('xy'))
solo = Act('B','Book',a.head|{'x:booking(y)'},a.body,a.guards)
assert augments(solo,a) and strict(joint,a) and ready(s,joint,[joint,solo])
assert joint.body - a.body == frozenset() and joint.guards - solo.guards == {'y'}
assert 'y:credit(x)' in take(s,solo,[joint,solo])
print('2g Checking only extra conditions misses a required second guard.')

# 3 and 4. x is a ward with guardian a. z is another person.
s = {'a:person','y:person','z:person','x:has_guardian(a)','a:guardian(x)',
     'x:knows(y)','a:undertake(G)'} | {
         v+':undertake('+c+')' for v in 'xyz' for c in ['G','V']}
base = act('G','Confirm','x:confirmed(y)','x:person y:person x:knows(y)','xy')
check_form(base)
sub = act('V','WardConfirm','x:confirmed(y)','-x:person y:person x:knows(y) z:person','zy')
ward_form = Act('V','WardConfirm',base.head,
                (base.body-{'x:person'})|{'-x:person','z:person'},
                (base.guards-{'x'})|{'z'})
assert sub == ward_form
assert not ready(s|{'x:person'},sub,())
print('3  The old person substitution is blocked by the current negative premise.')
assert 'x:has_guardian(z)' not in s and 'a' not in sub.guards
assert 'x:confirmed(y)' in take(s,sub)
protected = Act('V','Protected',sub.head,sub.body|{'x:has_guardian(z)'},sub.guards)
assert not ready(s,protected,())
assert ready(s|{'x:has_guardian(z)','z:guardian(x)'},protected,())
print('4  An unrelated person can substitute. A trusted direct link excludes this case.')

# 5. Check the guardian premises of Ward acquaint, not reachability of a new
# contract. x is a ward, o its only direct guardian, z the sole guardian of o.
def direct_person_guardians(ward, links, persons):
    return {g for w,g in links if w == ward and g in persons}

links = {('x','o'),('o','z')}
persons = {'y','z'}
assert direct_person_guardians('o',links,persons) == {'z'}
assert not direct_person_guardians('x',links,persons)
assert direct_person_guardians('x',links|{('x','z')},persons) == {'z'}
print('5  A person guarding the organ need not be a direct guardian of its ward.')

# 6. C3 protects the introductory implication from a citation. An unrelated
# origin can have a strictly stronger body. A naive strengthening of R3
# based on inclusion alone would block the sole way for two people to meet.
s = {v+':person' for v in 'xy'} | {
    v+':undertake('+c+')' for v in 'xy' for c in ('G','H')}
for u,v in [('x','y'),('y','x')]:
    intro = act('G','Acquaint',f'{u}:knows({v}) {v}:knows({u})',
                f'{u}:person {v}:person','xy')
    extra = Act('H','Special',intro.head,intro.body|{u+':approved'},intro.guards)
    assert strict(extra,intro) and ready(s,intro,[extra])
    assert not ready(s,extra,[extra])
    assert not all(t in s for t in extra.body - intro.body)
print('6  The current R3 preserves introduction. Mandatory inclusion alone can block it.')

# 7. Project two acquaintance heads in the translated family. In both
# contracts the text originates in Identity. Predicate owners differ.
def project_knows(owner):
    return frozenset((p,owner,'knows',q) for p,q in [('x','y'),('y','x')])

owners = {'Digital Identity':'Identity', 'Digital Ward':'Ward'}
source = {k:'Identity' for k in owners}
def two_meetings(mapping):
    state = set()
    for contract in ('Digital Ward','Digital Identity'):
        changes = project_knows(mapping[contract])
        if state & changes:    # R1 requires each addition to be new
            return False
        state.update(changes)
    return True

assert two_meetings(owners)
assert not two_meetings(source)
print('7  Declaring owners preserve both meetings. Their shared origin loses the second.')
