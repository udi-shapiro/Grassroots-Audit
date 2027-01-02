"""Run with the expanded digital tree as the only argument. Predicate-level checks only."""
import os,sys
os.chdir(sys.argv[1])
sys.path.insert(0,os.path.abspath('tools'))
from plays import Play,setting
for count in (0,1,5):
    p=Play('Rendezvous')
    setting(p)
    p.take('Open server',{})
    give=dict(Alice='Bob', Bob='Wendy')
    p.take('Permit',give)
    p.take('Retire',dict(Alice='Alice',Wendy='Wendy'))
    withdraw=dict(Bob='Wendy')
    for i in range(count):
        r=dict(give,Req=str(i))
        assert not p.fails(p.act('Retired withdraw'),withdraw)
        p.take('Reach',r)
        assert p.fails(p.act('Reach'),r)
    p.take('Retired withdraw',withdraw)
    assert p.fails(p.act('Reach'),dict(give,Req='fresh'))==['not permission_withdrawn(Dave,Perm)']
    assert all(('address',('Bob','Wendy',str(i))) in p.state for i in range(count))
    print('Reached before withdrawal:',count,'fresh request then blocked')
for shown in ('shown','unshown'):
    for first in (True,False):
        p=Play('Directory')
        p.take('given',[('lists_'+shown,('Dora','Alice','Mail','Name')),('lookup_'+shown,('Dora','Bob','Mail','Name')),('supplied',('Dora','Link','Alice','Mail','Name'))])
        g='Give link'+('' if shown=='shown' else ' by address')
        e='Expire supplied'
        a,b=(g,e) if first else (e,g)
        assert all(not p.fails(p.act(n),{}) for n in (g,e))
        p.take(a,{})
        assert p.fails(p.act(b),{})
        assert (('holds_link',('Bob','Link','Alice','Dora','Mail','Name')) in p.state)==first
        print(shown,a,'blocks',b)
