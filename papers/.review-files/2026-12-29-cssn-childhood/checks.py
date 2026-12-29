#!/usr/bin/env python3
"""Run with python3 -I checks.py /path/to/SGLP /path/to/Children /path/to/GLP-spheres
Use trusted checkouts fa9e3fa, 27914b8 and 5334ec1 respectively. Executes the
project's own Python fixture, including its contract generator, in this process.
Each observation asserts a result of the review, including undesired outcomes.
A correction should change the corresponding assertion. See the two reports.
"""
import importlib.util
from pathlib import Path
import sys

if len(sys.argv) != 4 or not __debug__:
    sys.exit(__doc__)
sglp, children, spheres = (Path(p).resolve() for p in sys.argv[1:])
suite = children / "docs/w7-2026-12-28/checks-w7.py"
checker = sglp / "docs/reviews/childhood-review-checks-2026-12-27-pm.py"
spec = importlib.util.spec_from_file_location("w7", suite)
fixture = importlib.util.module_from_spec(spec)
sys.argv = list(map(str, (suite, checker, children, spheres)))
try:
    spec.loader.exec_module(fixture)
except SystemExit as result:
    if result.code:
        raise
assert fixture.count == 97 and not fixture.fails
# Keep the original fixtures and names for easy comparison to the supplied suite.
C2 = fixture.C2
H = fixture.H
a = fixture.a
ag = fixture.ag
apply = fixture.apply
b = fixture.b
blocked = fixture.blocked
can = fixture.can
checks = fixture.checks
cl = fixture.cl
cl2 = fixture.cl2
enrol = fixture.enrol
ex = fixture.ex
fa = fixture.fa
found = fixture.found
fresh = fixture.fresh
fx = fixture.fx
g = fixture.g
handed = fixture.handed
hidden = fixture.hidden
local = fixture.local
lost = fixture.lost
mk = fixture.mk
motion = fixture.motion
mr = fixture.mr
o = fixture.o
path = fixture.path
people = fixture.people
pl = fixture.pl
post = fixture.post
r = fixture.r
rem = fixture.rem
ret = fixture.ret
s = fixture.s
safe = fixture.safe
sp = fixture.sp
t = fixture.t
take = fixture.take
u = fixture.u
v = fixture.v
w = fixture.w
z = fixture.z

C = checks.terms(r, 'Children')
assert len(C) == 58 and len(H) == 198 and ('be_a_person' in C)


def cs(state, n, **env):
    out = apply(C, state, n, **env)
    assert out is not None, (n, env)
    return out



def observe(cond, label):
    if not cond:
        raise AssertionError(label)
    print('Observed', label)

p = cs(people(a), 'enter', Alice=a, Wendy=w)
p = cs(p, 'child_create', Wendy=w, Alice=a, Grupo=g)

# Have Will join Wendy's group and post after retirement.
q = cs(p, 'enter', Alice=a, Wendy=v)
q = cs(q, 'children_acquaint', Alice=a, Bob=a, Wendy=w, Will=v)
q = cs(q, 'children_of_one_guardian_befriend', Alice=a, Wendy=w, Will=v)
q = cs(q, 'children_of_one_guardian_join', Alice=a, Wendy=w, Will=v, Grupo=g)
q = cs(q, 'of_age', Alice=a, Wendy=w)
qnew = cs(q, 'child_post', Alice=w, Wendy=v, Grupo=g, Text='after')
deliv = dict(Alice=w, Bob=v, Text='after', Grupo=g)
seen = cs(qnew, 'deliver_leader', **deliv)
observe(
    ('group_message', w, v, 'after', g, w) in seen
    and ('retired', w) in seen,
    'S1 post created AFTER Of age reaches retired leader',
)
clean = cs(qnew, 'retired_leader', Wendy=w, Grupo=g)
observe(
    apply(C, clean, 'deliver_leader', **deliv) is None,
    'S2 Retired leader stops delivery',
)
observe(
    apply(C, clean, 'child_post', Alice=w, Wendy=v, Grupo=g, Text='after2') is not None,
    'S3 Post survives closure until Close member',
)
observe(
    apply(C, cs(clean, 'close_member', Alice=w, Bob=v, Grupo=g), 'child_post', Alice=w, Wendy=v, Grupo=g, Text='after2') is None,
    'S4 Close member stops post',
)
observe(
    apply(C, q, 'message', Alice=a, Bob=w, Text='after') is not None,
    'S5 Former guardian sends before Retired friend',
)
j = cs(
    cs(cs(people(a), 'enter', Alice=a, Wendy=w), 'create', Alice=a, Grupo=g),
    'guardian_join',
    Alice=a,
    Wendy=w,
    Grupo=g,
)
observe(
    apply(C, j, 'child_withdraw', Alice=a, Bob=a, Wendy=w, Grupo=g) is None
    and ('member', w, g, a) not in cs(j, 'remove', Alice=a, Bob=w, Grupo=g),
    'S6 Guardian join then Remove, not Child withdraw',
)
j = cs(j, 'close', Alice=a, Grupo=g)
observe(
    ('member', w, g, a) in j
    and apply(C, j, 'remove', Alice=a, Bob=w, Grupo=g) is None
    and apply(C, j, 'child_withdraw', Alice=a, Bob=a, Wendy=w, Grupo=g) is None
    and apply(C, j, 'close_member', Alice=a, Bob=w, Grupo=g) is not None,
    'S7 Residual membership in guardian’s closed group',
)

# Enrolment and a brand-new acquaintance after departure. No meet_all here.
org = enrol(enrol(found(fresh(), o, 'Teacher'), o), o, v, b)
bothfree = path(
    org,
    ('child_acquaint', dict(Alice=a, Bob=t, Wendy=w)),
    ('child_acquaint', dict(Alice=b, Bob=t, Wendy=v)),
    ('grant_acquaintances', dict(Wendy=w, Alice=a)),
    ('grant_acquaintances', dict(Wendy=v, Alice=b)),
)
school = path(bothfree, ('open', cl), ('admit_child', dict(**cl, Wendy=w, Dave=a)))
leave = take(school, 'withdraw_2', Alice=a, Wendy=w, Orga=o)
new = take(leave, 'admit_child', **cl, Wendy=v, Dave=b)
roster = dict(Alice=t, Bob=v, Carol=w, Grupo=g)
observe(
    ('participant', w, o) not in new
    and ('pupil', w, g, t, o) not in new
    and ('roll', w, v, g, t) in take(new, 'show_member', **roster),
    'C1 Roll shows late entrant to withdrawn pupil',
)
know = take(new, 'free_acquaint', **fa)
observe(
    ('knows', w, v) not in new
    and ('knows', w, v) in take(know, 'drop', Carol=w, **cl2)
    and set(H['free_acquaint'][-1]) == {'Wendy', 'Will', 'Bob'},
    'C2 First acquaintance under three guards survives Drop',
)
dropped = take(new, 'drop', Carol=w, **cl2)
observe(
    blocked(dropped, 'free_acquaint', **fa)
    and blocked(dropped, 'show_member', **roster),
    'C3 Drop first blocks both',
)
leadd = dict(Alice=t, Bob=w, Text='X', Grupo=g)
aud = {('posted_for', t, 'X', w, g, t)}
observe(
    blocked(lost, 'deliver_leader', **leadd)
    and can(lost | aud, 'deliver_leader', **leadd)
    and blocked(ex | aud, 'deliver_leader', **leadd),
    'C4 Teacher after role loss receives with audience until Disband',
)
closedclass = take(s, 'close', Alice=t, Grupo=g)
observe(
    ('class', t, g, o) not in closedclass
    and can(closedclass, 'hand_in', **handed)
    and can(closedclass, 'child_class_post', **post),
    'C5 After Close both Hand in and Child class post still enabled',
)
observe(
    blocked(take(closedclass, 'close_member', Alice=t, Bob=w, Grupo=g), 'hand_in', **handed),
    'C6 Close member stops Hand in',
)
revoked = take(s, 'take_back_own', Alice=t, Grupo=g, Text='Q')
observe(blocked(revoked, 'hand_in', **handed), 'C7 Hand in blocked after Take back')
revived = take(revoked, 'post_own', Alice=t, Grupo=g, Text='Q')
observe(
    can(revived, 'hand_in', **handed),
    'C8 Ordinary Post own reactivates withdrawn assignment before End assignment',
)
pr1 = take(s, 'propose_2', **pl)
arg = dict(**pl, Will=v)
supported = take(take(pr1, 'deliver_proposal', **arg), 'support', **arg)
absent = take(supported, 'withdraw_2', Wendy=v, Alice=b, Orga=o)
backagain = enrol(absent, o, v, b)
observe(
    can(absent, 'lapse_2', **arg)
    and blocked(backagain, 'lapse_2', **arg)
    and ('support', o, v, 'P', w) in backagain,
    'C9 Support survives exit and re-entry before Lapse',
)
observe(
    ('support', o, v, 'P', w) not in enrol(take(absent, 'lapse_2', **arg), o, v, b),
    'C10 Lapse first ends support',
)

# R1 of the 29 December Calculus. Both approvals recur, both positive showing facts persist.
observe(blocked(hidden, 'speak_showing', **fx), 'F1 Strict fixture rejects republication')
againpub = apply(H, hidden, 'speak_showing', allow_existing=True, **fx)
observe(
    againpub - hidden == {('forum_post', o, 'T', w)},
    'F2 Current R1 allows republication, changes live flag only',
)
livewithdraw = take(againpub, 'withdraw_from_forum', **fx)


def restore1(st):
    m = motion(take(st, 'appeal', **rem), 'M', mr)
    return take(m, 'restore', Motion='M', **rem)

restored = restore1(livewithdraw)
observe(
    ('forum_post', o, 'T', w) in restored
    and ('forum_shows', o, 'T', w, v) not in restored
    and ('forum_shown', v, 'T', w, o) not in restored,
    'F3 Restore of old removal after live withdrawal',
)
live2 = take(againpub, 'withdraw_removed', **fx, Rule='rule')
observe(
    ('forum_post', o, 'T', w) in live2
    and ('forum_shows', o, 'T', w, v) not in live2,
    'F4 Withdraw removed leaves live copy',
)
cleared = take(hidden, 'clear_2', Orga=o, Alice=w, Bob=t, Text='T')
rp = apply(H, cleared, 'speak_showing', allow_existing=True, **fx)
rp = take(rp, 'deliver_2', Orga=o, Alice=w, Bob=t, Text='T')
two_hides = apply(H, rp, 'moderate', allow_existing=True, Carol=t, **dict(rem, Rule='second'))
wd2 = take(two_hides, 'withdraw_removed', **fx, Rule='second')
observe(
    ('removed', o, 'T', w, 'rule') in wd2
    and blocked(motion(take(wd2, 'appeal', **rem), 'M', mr), 'restore', Motion='M', **rem),
    'F5 New marks_removed blocks old restoration immediately after second hidden withdrawal',
)

# A second version of F3. Clear the earlier delivery first, then try a fresh one.
after_clear = take(hidden, 'clear_2', Orga=o, Alice=w, Bob=t, Text='T')
reposted = apply(H, after_clear, 'speak_showing', allow_existing=True, **fx)
again_restored = restore1(take(reposted, 'withdraw_from_forum', **fx))
reached = take(again_restored, 'deliver_2', Orga=o, Alice=w, Bob=t, Text='T')
observe(
    ('forum_delivered', t, 'T', w, o) in reached
    and ('forum_shows', o, 'T', w, v) not in reached,
    'F6 Clear first still allows a fresh delivery after withdrawal and restoration',
)

# A second institutional referral.
eve = 'Eve'
B = path(
    local | people(eve),
    ('acquaint', dict(Alice=a, Bob=u)),
    ('found', dict(Alice=u, Orga=z, Role='Safeguarder', Bylaws='bylaws')),
)
B |= {('admitter', z, u, w), ('admitter', z, u, eve), ('appointer', z, u, eve)}
B = path(
    B,
    ('organisation_acquaint', dict(Alice=u, Orga=z, Bob=a)),
    ('enrol', dict(Alice=a, Carol=u, Orga=z, Wendy=w)),
    ('acquaint', dict(Alice=u, Bob=eve)),
    ('befriend', dict(Alice=u, Bob=eve)),
    ('organisation_acquaint', dict(Alice=u, Bob=eve, Orga=z)),
    ('join_2', dict(Alice=u, Bob=eve, Orga=z)),
    ('organisation_befriend', dict(Alice=u, Bob=eve, Orga=z)),
    ('appoint', dict(Bob=eve, Carol=u, Orga=z, Role='Safeguarder')),
)
fw = dict(Wendy=w, Carol=u, Dave=eve, Note='N', Reason='away', Orga=z)
mt = dict(Wendy=w, Carol=u, Orga=z)
observe(
    blocked(B, 'refer', **fw)
    and blocked(B, 'meet', **mt),
    'R1 Before Tell no meeting or cross-school step',
)
B = take(take(B, 'tell', **mt), 'meet', **mt)
observe(
    ('report', eve, w, 'N') in take(B, 'refer', **fw)
    and ('has_role', o, eve, 'Safeguarder') not in B,
    'R2 A to B referral via Dave after Tell and Meet',
)
observe(
    blocked(take(B, 'close_3', Wendy=w, Note='N'), 'refer', **fw),
    'R3 Close before forwarding blocks it',
)
unused = dict(Wendy=w, Note='unused')
pre = take(take(fresh(), 'close_3', **unused), 'report', **unused, Bob=a)
observe(
    can(ret, 'close_3', **unused)
    and blocked(pre, 'reply', **unused, Bob=a, Reply='R'),
    'R4 Close before first report and after retirement',
)

# Guardian lifetime and site permission
approval = take(C2, 'agree_to_guardian', **ag)
exitg = take(approval, 'guardian_resign', Bob=u, Wendy=w, Carol=a)
reentry = take(exitg, 'make_guardian', Bob=u, Wendy=w, Carol=a)
observe(
    can(reentry, 'make_guardian', **mk)
    and ('agreed_guardian', w, u, t) in reentry,
    'G1 Previous agreement still works on return to guardianship',
)
site = dict(Wendy=w, Site='example.org')
initial = take(fresh(), 'allow_2', Alice=a, **site)
changed = path(
    initial,
    ('acquaint', dict(Alice=a, Bob=b)),
    ('befriend', dict(Alice=a, Bob=b)),
    ('child_acquaint', dict(Alice=a, Bob=b, Wendy=w)),
    ('child_befriend', dict(Alice=a, Bob=b, Wendy=w)),
    ('make_guardian', dict(Carol=a, Bob=b, Wendy=w)),
    ('guardian_resign', dict(Bob=a, Wendy=w, Carol=b)),
)
observe(
    ('site', w, 'example.org') in changed
    and blocked(changed, 'disallow_2', Alice=a, **site)
    and can(changed, 'disallow_2', Alice=b, **site),
    'G2 Browser grant survives succession',
)

# Move both parties and the other adult to a new place, without a second declaration.
registered = take(safe, 'show', Alice=a, Bob=b, Wendy=w, **sp)
for i in [a, w, b]:
    registered = take(registered | {('time', i, 2)}, 'go', Alice=i, Here='park', There='home', Now=2)
observe(
    can(registered, 'child_encounter', Wendy=w, Alice=a, Bob=b, Spot='home', SpotTwo='home', SpotThree='home'),
    'P1 Safe declaration and showing survive move to another location',
)
