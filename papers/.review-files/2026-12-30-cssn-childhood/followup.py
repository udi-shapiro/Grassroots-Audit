#!/usr/bin/env python3
"""Recheck PR 354 using the original fixtures in trusted, pinned checkouts.

python3 -I followup.py SGLP Children GLP
The paths and compatible pins, including the optional class patch, are in the review.
Observations assert the published results, including open counterexamples.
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
f = importlib.util.module_from_spec(spec)
sys.argv = list(map(str, (suite, checker, children, spheres)))
try:
    spec.loader.exec_module(f)
except SystemExit as result:
    if result.code:
        raise
assert f.count in (123, 126, 128) and not f.fails
for name in ("a b t u w v o g z H checks take apply can blocked path people enrol "
             "fresh found cl cl2 fa s forum hidden fx copy post d pv lost ex "
             "local safe sp three ae en END").split():
    globals()[name] = getattr(f, name)
C = checks.terms(f.r, 'Children')


def observe(cond, label):
    if not cond:
        raise AssertionError(label)
    print('Confirmed', label)


def cs(state, act, **env):
    result = apply(C, state, act, **env)
    assert result is not None, act
    return result


# Check the base contract separately from the complete Childhood term.
j = cs(people(a), 'enter', Alice=a, Wendy=w)
j = cs(j, 'create', Alice=a, Grupo=g)
j = cs(j, 'guardian_join', Alice=a, Wendy=w, Grupo=g)
j = cs(j, 'close', Alice=a, Grupo=g)
deletion = cs(j, 'child_withdraw', Alice=a, Bob=a, Wendy=w, Grupo=g)
observe(('member', w, g, a) in j and ('member', w, g, a) not in deletion
        and ('listed', a, w, g) not in deletion, 'Guardian withdraws after Close')

p = cs(people(a), 'enter', Alice=a, Wendy=w)
p = cs(p, 'child_create', Wendy=w, Alice=a, Grupo=g)

# Have Will join Wendy's group and post after retirement.
q = cs(p, 'enter', Alice=a, Wendy=v)
q = cs(q, 'children_acquaint', Alice=a, Bob=a, Wendy=w, Will=v)
q = cs(q, 'children_of_one_guardian_befriend', Alice=a, Wendy=w, Will=v)
q = cs(q, 'children_of_one_guardian_join', Alice=a, Wendy=w, Will=v, Grupo=g)
before = cs(q, 'child_post', Alice=w, Wendy=v, Grupo=g, Text='earlier')
aged = cs(before, 'of_age', Alice=a, Wendy=w)
observe(apply(C, aged, 'child_post', Alice=w, Wendy=v, Grupo=g, Text='new') is None
        and apply(C, aged, 'deliver_leader', Alice=w, Bob=v, Grupo=g, Text='earlier') is None
        and apply(C, aged, 'message', Alice=a, Bob=w, Text='new') is None,
        'Base Children blocks old delivery, new post and adult message')

# Withdraw after the first delivery has already been cleared. No pending appeal is needed.
cleared = take(hidden, 'clear_2', Orga=o, Alice=w, Bob=t, Text='T')
again = take(cleared, 'speak_showing', **fx)
off = take(again, 'withdraw_from_forum', **fx)
observe(not any(x[0] in ('forum_post', 'removed', 'forum_shows', 'forum_shown') for x in off)
        and f.restored(off) is None
        and blocked(off, 'deliver_2', Orga=o, Alice=w, Bob=t, Text='T'),
        'No restoration or delivery after Clear, republication and withdrawal')

# The enrolment cleanup and Of age are separate acts. Compare the orders.
age = dict(Alice=b, Wendy=v)
fm = take(forum, 'of_age', **age)
published = take(fm, 'speak', Alice=w, Text='late', Orga=o)
fd = dict(Alice=w, Bob=v, Text='late', Orga=o)
received = take(published, 'deliver_2', **fd)
observe(('retired', v) in received and ('forum_delivered', v, 'late', w, o) in received
        and blocked(take(published, 'of_age_2', Wendy=v, Orga=o), 'deliver_2', **fd),
        'A retired participant receives a new forum post before participation cleanup')

class_state = take(s, 'of_age', **age)
written = take(class_state, 'child_class_post', **post)
got = take(written | {pv}, 'class_deliver', **d)
observe(('retired', v) in got and ('group_message', v, w, 'X', g, t) in got
        and blocked(written, 'class_deliver', **d)
        and blocked(take(written, 'of_age_2', Wendy=v, Orga=o) | {pv}, 'class_deliver', **d),
        'With the audience fact a retired pupil receives a new class post before cleanup')

# Whose approval expires? Carol stays a guardian. Dave leaves and comes back.
approved = take(three, 'agree_to_end', **ae)
departed = take(approved, 'guardian_resign', Bob=u, Carol=a, Wendy=w)
yes_again = take(departed, 'agree_to_guardian', **ae)
returned = take(yes_again, 'make_guardian', Bob=u, Carol=a, Wendy=w)
observe(('agreed_end', w, t, u) in returned and can(returned, END, **en)
        and blocked(take(returned, 'withdraw_agreement_to_end', **ae), END, **en),
        'A past vote to end Dave survives his resignation and reappointment')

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
if 'class_show_member' in H:
    opts = dict(Orga=o, OrgaTwo=o, OrgaThree=o, GrupoTwo=g, GrupoThree=g)
    observe(blocked(new, 'class_show_member', **roster, **opts)
            and blocked(new, 'show_member', **roster)
            and blocked(new, 'class_acquaint', Bob=t, Wendy=w, Will=v, Grupo=g, **opts)
            and blocked(new, 'free_acquaint', **fa),
            'Candidate closes both routes to a new pupil after school exit')
    other = dict(roster, Bob=w, Carol=v)
    roll = take(new, 'class_show_member', **other, **opts)
    observe(('roll', v, w, g, t) in roll
            and blocked(take(new, 'drop', Carol=w, **cl2), 'class_show_member', **other, **opts),
            'Candidate still shows the withdrawn child to the new pupil before Drop')
else:
    know = take(new, 'free_acquaint', **fa)
    observe(('knows', w, v) not in new
            and ('knows', w, v) in take(know, 'drop', Carol=w, **cl2)
            and ('roll', w, v, g, t) in take(new, 'show_member', **roster),
            'Current rules leave both school-exit routes open')

leadd = dict(Alice=t, Bob=w, Text='X', Grupo=g)
aud = {('posted_for', t, 'X', w, g, t)}
observe(
    blocked(lost, 'deliver_leader', **leadd)
    and can(lost | aud, 'deliver_leader', **leadd)
    and blocked(ex | aud, 'deliver_leader', **leadd),
    'C4 Teacher after role loss receives with audience until Disband',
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
    blocked(take(B, 'close_3', Wendy=w, Bob=t, Note='N'), 'refer', **fw),
    'R3 Close before forwarding blocks it',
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

# Closing and re-reporting permits a fresh reply, but does not reset the old reply key.
note = dict(Wendy=w, Bob=t, Note='N')
first = take(f.sent, 'reply', **note, Reply='R')
repeat = take(take(first, 'close_3', **note), 'report', **note)
observe(blocked(repeat, 'reply', **note, Reply='R')
        and can(repeat, 'reply', **note, Reply='new'),
        'Re-reporting permits new reply text but not an identical earlier reply')
