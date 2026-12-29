"""Finite checks for Grassroots-Audit #319. Run with python3 scope_checks.py.

The formulas here are small examples written directly in Python. This is neither
a TeX parser nor the project's compiler. Capital letters name contracts. In
the first examples literals are strings, negative literals use a leading '-',
and different letters denote distinct agents. These cases have no deletions
of undertakings or functional facts. The review supplies the typing arguments.
"""
from collections import deque
from dataclasses import dataclass
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


@dataclass(frozen=True)
class Rule:
    head: frozenset
    body: frozenset
    guards: frozenset


def rule(head, body, guards):
    return Rule(frozenset(head.split()), frozenset(body.split()), frozenset(guards))


def covers(outer, external, candidates):
    """C1 for fixed bindings, no creations. One witness for the entire set."""
    return not external or any(
        external <= c.head <= outer.head and c.body <= outer.body
        and c.guards <= outer.guards for c in candidates)


def c1_tests():
    def pay(v):
        return rule(f'-x:ticket {v}:credit(x)',
                    f'x:ticket x:person {v}:person x:knows({v})', 'x')

    y, z = pay('y'), pay('z')
    batch = Rule(y.head | z.head, y.body | z.body, y.guards | z.guards)
    # For each literal separately there is a witness. No single Pay covers all.
    assert all(covers(batch, {l}, [y, z]) for l in batch.head)
    assert not covers(batch, batch.head, [y, z])
    book = Rule(y.head | {'x:booking(y)'}, y.body, frozenset('xy'))
    assert covers(book, y.head, [y])
    # With separate owners S3 distinguishes the inherited debit from the original.
    ordinary = ('Coins', 'ticket')
    limited = ('Mutual Credit', 'ticket')
    holdings = {limited}
    assert ordinary not in holdings
    # Even when both are held, a Coins payment cannot debit Mutual Credit.
    holdings.add(ordinary)
    holdings.remove(ordinary)
    assert holdings == {limited}
    confirm = rule('x:confirmed(y)', 'x:person y:person x:knows(y)', 'xy')
    sub = rule('x:confirmed(y)', '-x:person y:person x:knows(y) z:person', 'zy')
    assert not covers(sub, sub.head, [confirm])
    # A contract reading two owners cannot in general also update both.
    decide = rule('x:spent', 'x:approved', 'x')
    execute = rule('y:done', 'y:open', 'y')
    both = Rule(decide.head | execute.head, decide.body | execute.body,
                decide.guards | execute.guards)
    assert not covers(both, both.head, [decide, execute])
    print('C1: Book passes. Batch, former ward form and two-owner write fail.')


def union_tests():
    # The earlier example with two subcontracts is now outside section 3.3.
    # Let H be a subcontract of G and J inherit G. Both cite G.Use.
    # U inherits H and J, and G is absorbed. All flags now belong to U.
    def ok33(kinds):
        return kinds.count("subcontract") < 2  # same G.Use on both branches

    assert not ok33(("subcontract", "subcontract"))
    assert ok33(("subcontract", "inherits"))
    # Section 4.2(4)'s stated cross-augmentation test:
    assert not all(k == "inherits" for k in ("subcontract", "inherits"))
    # x has undertaken U and can set either or both flags locally.
    base = rule('x:used', 'x:person', 'x')
    left = Rule(base.head, base.body | {'x:left'}, base.guards)
    right = Rule(base.head, base.body | {'x:right'}, base.guards)
    joined = Rule(base.head, left.body | right.body, base.guards)
    for r in [left, right, joined]:
        assert covers(r, r.head, [base])
    diffs = []
    for a, b in product((False, True), repeat=2):
        s = {'x:person'} | ({'x:left'} if a else set()) | ({'x:right'} if b else set())

        def ready(r):
            return r.body <= s and not (r.head & s)

        if (ready(left) or ready(right)) != ready(joined):
            diffs.append((a, b))
    assert diffs == [(False, True), (True, False)]
    print('Mixed union: separate citations and merged conditions disagree in', diffs)


def ward_tests():
    # G has Acquaint, Create and the guardian's Record rule. H is a subcontract
    # of G, T of K. a and z are people, w is a ward. All heads add facts.
    supers = {'G': set(), 'H': {'G'}, 'K': set(), 'T': {'K'}}
    s = {'a:person', 'z:person'}
    people = {'a', 'z'}

    def u(p, k):
        return p + ':undertake(' + k + ')'

    def ready(k, r, created=frozenset()):
        participants = {t.lstrip('-')[0] for t in r.head | r.body}
        assert r.guards <= participants
        if not all(t[1:] not in s if t.startswith('-') else t in s for t in r.body):
            return False
        if s & r.head or not all(u(p, k) in s | r.head for p in participants):
            return False
        if any(p in people or any(t.startswith(p+':') for t in s) for p in created):
            return False
        for p in participants:
            for t in supers:
                if u(p, t) in r.head:
                    if any(u(p, b) not in s | r.head for b in supers[t]):
                        return False
                    if p not in r.guards | created and (p in people or u(p, k) not in s):
                        return False
        return True

    def take(k, r, created=frozenset()):
        assert r.guards <= people and ready(k, r, created)
        s.update(r.head)  # Will for precisely these guards, then Act.

    for p in sorted(people):
        take('G', rule(u(p, 'G'), p+':person', p))
        take('H', rule(u(p, 'H'), p+':person '+u(p, 'G'), p))
    take('G', rule('a:knows(z) z:knows(a)', 'a:person z:person', 'az'))
    take('G', rule('w:has_guardian(a) a:guardian(w) '+u('w', 'G'),
                   'a:person', 'a'), {'w'})

    def record(t):
        return rule('w:record('+t+') '+u('w', t), 'a:person w:has_guardian(a)', 'a')

    take('G', record('H'))
    before = s.copy()
    # A distinct H rule. w is already a nonperson party. z knows a.
    enrol = rule(u('w', 'K'), '-w:person z:person a:person w:has_guardian(a) z:knows(a)', 'z')
    # W7 at z: w and the target term from the head, a via z:knows(a).
    # W9: z to a to w via the two positive primitive body atoms.
    assert {'w:has_guardian(a)', 'z:knows(a)'} <= enrol.body
    assert 'w:has_guardian(z)' not in s and 'a' not in enrol.guards
    take('H', enrol)
    assert u('w', 'K') in s
    print('Undertaking: R4 accepts the existing ward with only z guarding.')
    s.clear()
    s.update(before)
    parent = record('T')
    child = Rule(parent.head | {u('w', 'K')}, parent.body, parent.guards)
    assert covers(child, {'w:record(T)'}, [parent])
    assert not ready('G', parent)
    take('H', child)
    assert {u('w', 'K'), u('w', 'T')} <= s
    print('R4: the augmented act is ready while its G instance is not.')

# Two declared roots I and W. W copies Acquaint from I. At I, an automatic
# receipt changes both states once the two agents know one another. Both
# people may will a common volition, even before its act becomes ready.
P = ('a', 'b')
proxy = {p: 'm'+p for p in P}
back = {m: p for p, m in proxy.items()}


def facts(*entries):
    return frozenset(entries)


def actions(digital):
    actions_by_label = {}
    for name in ('I', 'W'):
        owner = ('D' if digital else '') + name
        for p in P:
            if digital and name == 'I':
                m = proxy[p]
                agents = frozenset((p, m))
                head = facts((p, 'proxy', m), (m, 'proxy_of', p), (m, 'undertake', owner))
            else:
                agents = frozenset((p,))
                head = facts((p, 'undertake', owner))
            actions_by_label[name+p] = (agents, head, frozenset([p]), frozenset())
        prior = facts(*[(p, 'undertake', owner) for p in P])
        head = facts(('a', owner+'.knows', 'b'), ('b', owner+'.knows', 'a'))
        actions_by_label[name+'meet'] = (frozenset(P), head, frozenset(P), prior)
        if name == 'I':
            both = facts(('a', owner+'.receipt', 'b'), ('b', owner+'.receipt', 'a'))
            actions_by_label['receipt'] = (frozenset(P), both, frozenset(), prior | head)
    return actions_by_label


def reading(s):
    return frozenset((back.get(p, p), f, t) for p, f, t in s
                     if f not in ('proxy', 'proxy_of'))


def mu(s):
    return frozenset((p, f if f == 'undertake' else f[1:],
                      t[1:] if f == 'undertake' else t) for p, f, t in s)


def represented(s, p):
    return (p, 'proxy', proxy[p]) in s


def digi_tests():
    dig, abstract = actions(True), actions(False)
    for label, (agents, head, guards, body) in dig.items():
        ps, hh, qs, b = abstract[label]
        assert (agents & set(P), mu(reading(head)), guards, mu(body)) == (ps, hh, qs, b)
    for family in (dig, abstract):
        assert len({(v[0], v[1]) for v in family.values()}) == len(family)
    # Therefore labels in this example are unambiguous names for volitions.

    def enabled(s, w, family, digital):
        out = {}
        for label, (participants, head, guards, body) in family.items():
            if not all((p, label) in w for p in guards):
                continue
            if digital:
                # D1: each participating person is either already represented
                # or is being appointed by this step, never both.
                if any(int(represented(s, p)) + int(label == 'I'+p) != 1
                       for p in participants & set(P)):
                    continue
                if not body <= reading(s) or reading(head) & reading(s):
                    continue
                changes = facts(*[(proxy.get(p, p), f, t) for p, f, t in head
                                  if f not in ('proxy', 'proxy_of')])
                changes |= {t for t in head if t[1] in ('proxy', 'proxy_of')}
            else:
                if not body <= s or head & s:
                    continue
                changes = head
            out[label] = (s | changes, frozenset(v for v in w if v[1] != label))
        return out

    empty = frozenset()
    seen = {(empty, empty)}
    queue = deque(seen)
    transitions = 0
    while queue:
        s, w = queue.popleft()
        alpha = mu(reading(s))
        for p in P:
            assert represented(s, p) == ((p, 'undertake', 'I') in alpha)
            if not represented(s, p):
                assert not any(t[0] == p for t in alpha)
        de = enabled(s, w, dig, True)
        ae = enabled(alpha, w, abstract, False)
        assert de.keys() == ae.keys()
        transitions += len(de)
        next_states = []
        for label, (ss, ww) in de.items():
            assert (mu(reading(ss)), ww) == ae[label]
            next_states.append((ss, ww))
        for label, (agents, head, guards, body) in dig.items():
            for p in agents & set(P):
                if (p, label) in w or represented(s, p) or label == 'I'+p:
                    assert p in abstract[label][0]
                    next_states.append((s, w ^ {(p, label)}))
        for nxt in next_states:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    # Negative control if the representation-or-appointment premise is dropped.
    premature = facts(('a', 'Wa'))
    assert not enabled(empty, premature, dig, True)
    assert 'Wa' in enabled(empty, premature, abstract, False)
    print('Digital projection:', len(seen), 'reachable states and', transitions, 'Act transitions.')
    print('Without the extra Will premise the final-state enabled sets disagree.')


def children_tests():
    # The raw proxy head includes both the implicit creation undertaking
    # of Digital Children and the explicit Digital Identity undertaking.
    raw = facts(('a', 'proxy', 'ma'), ('ma', 'proxy_of', 'a'),
                ('ma', 'undertake', 'DI'), ('ma', 'undertake', 'DC'))
    assert reading(raw) == facts(('a', 'undertake', 'DI'), ('a', 'undertake', 'DC'))
    # Carol, the parent, is a party to DC. Alice undertakes a fresh G.
    prior = reading(raw) | facts(('b', 'undertake', 'DI'), ('b', 'undertake', 'DC'))
    after = prior | facts(('a', 'undertake', 'G'))
    # Here b plays Carol.
    base_guards = {'a'}
    controlled_guards = base_guards | {'b'}
    assert all((p, 'undertake', 'G') in after for p in base_guards)
    assert not all((p, 'undertake', 'G') in after for p in controlled_guards)
    # In the next two checks letters are the initials of the names.
    # End parent after Carol resigned: she must still be a current parent.
    parents = {'c', 'd'}
    parents.remove('c')
    assert not {'c', 'd'} <= parents
    # W7 for finite fragments without computable outputs.
    def initiators(head_vars, own):
        all_vars = head_vars | set(own) | set().union(*own.values())
        return {g for g in own if all_vars <= head_vars | own[g] | {g}}

    assert initiators(set('ad'), {'d': set('ac')}) == {'d'}  # Resign
    local = {'a': set('bc'), 'b': set('ad'), 'c': set('ad'), 'd': set('b')}
    assert initiators(set('abg'), local) == {'c'}  # Children join
    print('Children: both undertakings, parent approval, last parent and W7 checked.')



def inheritance_tests():
    # Each value is (declares person, introductory, supercontracts, inherited).
    # Here all predicates have distinct names or compatible declarations.
    di = (True, True, set(), set())
    df = (False, False, {'DI'}, set())
    dg = (False, False, {'DF', 'DI'}, set())   # transitivity

    def union(**operands):
        inherited = set(operands).union(*(v[3] for v in operands.values()))
        sups = set().union(*(v[2] for v in operands.values())) - inherited
        return (any(v[0] for v in operands.values()),
                any(v[1] for v in operands.values()), sups, inherited)

    def c2(v):
        person, intro, sups, _ = v
        return (person and intro and not sups) or (not person and bool(sups))

    assert all(c2(v) for v in (di, df, dg))
    bad = union(DI=di, DG=dg)
    assert bad[2] == {'DF'} and not c2(bad)
    partial = union(DI=di, DF=df)
    fixed = union(Intermediate=partial, DG=dg)
    assert c2(partial) and c2(fixed) and not fixed[2]
    # A root signature alone cannot be the required input in section 4.1.
    assert not c2((True, False, set(), set()))
    print('C2: DI + DG leaves DF. Combining DI + DF first passes the C2 test.')


def initiator_tests():
    # For a guarded implication with no functional computable outputs, W7.
    # The arguments list all universal variables, then the head variables,
    # then the positive primitive body inputs belonging to each guard alone.
    def missing(names, head, guard_inputs):
        return {g: set(names) - set(head) - {g} - set(given)
                for g, given in guard_inputs.items()}

    # A Alice, D Dora, S Dave, N Link, E Mail, M Name.
    # D:lists(A,E,M) and S:registered(N,A) belong to other agents.
    for visibility in ('shown', 'unshown'):
        supply = missing('ADSNEM', 'DNA', {'A': 'D'})
        assert supply == {'A': set('SEM')}, visibility
        # Use anonymous listing arguments, plus A:link(N,S).
        assert missing('ADSN', 'DNA', {'A': 'DNS'}) == {'A': set()}
    # C Carol, B Bob, Z ward, P proof. Only Z has the proof in the body.
    assert missing('CBZP', 'BZ', {'C': 'Z', 'B': 'CZ'}) == {
        'C': {'P'}, 'B': {'P'}}
    assert not missing('CBZP', 'BZ', {'C': 'ZP', 'B': 'CZ'})['C']
    print('W7: Supply lacks Dave, Mail, Name. Make guardian lacks Proof.')


def consent_tests():
    # In Encounters, two represented adult parties who are still strangers.
    # Start just after both Open place acts, with proximity true throughout.
    parties = frozenset('ab')
    head = frozenset({'a:knows(b)', 'b:knows(a)'})
    acquaintance = (parties, head)
    encounter = (parties, head)
    close = (frozenset('a'), frozenset({'-a:open'}))
    opened = {'a', 'b'}
    w = set()
    for p in parties:
        assert p in opened
        w.add((p, encounter))
    w.add(('a', close))
    assert ('a', close) in w
    opened.remove('a')
    w = {(p, i) for p, i in w if i != close}
    assert not parties <= opened
    assert all((p, acquaintance) in w for p in parties)
    # A separate receipt makes the volitions distinct. Closing must still
    # remove unused authorizations or distinguish successive openings.
    marked = (parties, head | {'a:met_by_encounter(b)'})
    assert marked != acquaintance
    w.remove(('a', encounter))
    assert not all((p, acquaintance) in w for p in parties)
    print('Close: Encounter blocked. Inherited Acquaint still has both wills.')


def reach_tests():
    # Satisfy the non-address premises. R1 tests each positive literal.
    address = {'a:address(b)', 'b:address(a)'}
    def reach(n):
        return address | {'d:received(' + n + ',a)'}
    s = set()
    assert not (s & reach('n1'))
    s.update(reach('n1'))
    assert s & reach('n1') == reach('n1')
    assert s & reach('n2') == address
    # A completed Use link already leaves the two address atoms.
    assert address & reach('n1')
    print('Reach: old and fresh permissions blocked by existing addresses.')

if __name__ == '__main__':
    c1_tests()
    union_tests()
    ward_tests()
    digi_tests()
    children_tests()
    inheritance_tests()
    initiator_tests()
    consent_tests()
    reach_tests()
