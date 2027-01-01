"""python3 trace.py out/digital   (after expansion, with tools/plays.py)"""
import os, sys
os.chdir(sys.argv[1])
sys.path.insert(0,os.path.abspath('tools'))
from plays import Play, setting
p=Play('Rendezvous')
setting(p)
p.take('Open server',{})
# Wendy is Alice's ward. Bob is the party receiving the permission.
b=dict(Alice='Bob', Bob='Wendy')
p.take('Permit',b)
p.take('Retire',dict(Alice='Alice',Wendy='Wendy'))
w=dict(Bob='Wendy')
cleanup=p.act('Retired withdraw')
assert not cleanup['guards'] and not p.fails(cleanup,w)
if len(sys.argv)>2 and sys.argv[2]=='fixed':
    assert p.fails(p.act('Reach'),b)==['not retired(Wendy)']
    p.take('Retired withdraw',w)
    print('Reach blocked by retirement. Cleanup still works.')
    sys.exit()
assert not p.fails(p.act('Reach'),b)
p.take('Reach',b)
assert ('address',('Bob','Wendy','Req')) in p.state
p.take('Retired withdraw',w)
assert p.fails(p.act('Reach'),dict(b,Req='Fresh'))==['not permission_withdrawn(Dave,Perm)']
assert ('address',('Bob','Wendy','Req')) in p.state
assert p.fails(cleanup,w)
print('Retire, Reach, Retired withdraw. Fresh Reach blocked, address retained.')
