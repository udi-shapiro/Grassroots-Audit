"""python3 pairs.py out    (expanded trees under out/{abstract,digital}/sasx)"""
import re,sys
from pathlib import Path
for sphere,prefix in [('abstract',''),('digital','Digital-')]:
    root=Path(sys.argv[1])/sphere/'sasx'
    count=0
    def test(c,g,s,**subst):
        global count
        lines=(root/(prefix+c+'.txt')).read_text().splitlines()
        def get(name,sub):
            x,=[m[1] for l in lines if (m:=re.search('[■○] '+name+': (.*)\\.$',l))]
            x,_,pos=x.partition(' possibly ')
            x=re.sub(r'\b\w+\b',lambda m:sub.get(m[0],m[0]),x)
            return [set(part.split(', ')) for part in re.split(' <- | guarded by ',x)],pos
        a,p=get(g,subst)
        b,q=get(s,{})
        assert a==b,(sphere,c,g,s,[i^j for i,j in zip(a,b)])
        assert any(f'{y}={x}' in p or f'{x}={y}' in p for x,y in subst.items())
        count+=1
        if q: print(c,s,p,'=>',q)
    for n in ['Deposit own coins','Deposit with the issuer','Deposit own bonds','Deposit bond with the issuer']:
        test('Denominated-Currencies','Deposit',n,Dave='Alice' if 'own' in n else 'Carol',Type='bond(Day)' if 'bond' in n else 'coin')
    for c in ['Denominated-Currencies','Mutual-Credit']:
        test(c,'Pay accepted coins','Pay own accepted coins',Carol='Alice')
        test(c,'Pay accepted coins','Pay accepted coins to the issuer',Carol='Bob')
    for c in ['Backed-Community-Bank','Financial-Organisation','Nonprofit']:
        test(c,'Pay accepted coins for Orga','Pay own accepted coins for Orga',Dave='Orga')
        if c!='Backed-Community-Bank':test(c,'Pay accepted coins for Orga','Pay accepted coins to the issuer for Orga',Dave='Bob')
    test('DAO','Propose','Propose own',Carol='Alice')
    for v in ['for','against']:
        for c,n in [('DAO','Vote'),('Liquid-DAO','Count')]:
            test(c,n+' '+v,n+' own '+v,Carol='Alice')
    test('Liquid-DAO','Delegate','Delegate own',Carol='Alice')
    test('Liquid-DAO','Delegate','Delegate to the steward',Dave='Alice')
    print(sphere,count)
