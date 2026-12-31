"""python3 agora.py OUT/abstract/sasx OUT/digital/sasx
Compare the four self cases per sphere, before any reachability reasoning.
"""
from pathlib import Path
import sys
for folder,name in zip(sys.argv[1:],('Agora','Digital-Agora'),strict=True):
    lines=(Path(folder)/(name+'.txt')).read_text().splitlines()
    def rule(label):
        raw,=[s.split('■ '+label+': ')[1] for s in lines if '■ '+label+': ' in s]
        text=raw.rstrip('.').split(' possibly ')[0].replace('Carol','Alice')
        left,q=text.split(' guarded by ')
        h,b=left.split(' <- ')
        return set(h.split(', ')),set(b.split(', ')),q
    for x,y in [('Offer','Offer own'),('Want','Want own'),('Withdraw','Withdraw own'),('Withdraw wanted','Withdraw own wanted')]:
        h,b,q=rule(x)
        k,c,p=rule(y)
        assert h==k and q==p and c<=b
        print(name,y,'extra premises in general rule', sorted(b-c))
