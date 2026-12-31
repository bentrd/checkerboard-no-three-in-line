"""Direct determinant and multiplicity checks on the two static outputs."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import math
folder=Path(__file__).resolve().parent
def decode(t):
    assert 0<=t<378
    return (t//14,t//14%2+2*(t%14))
def line(p,q):
    a=p[1]-q[1]
    b=q[0]-p[0]
    g=math.gcd(a,b)
    if a<0 or (a==0 and b<0):g=-g
    a//=g
    b//=g
    return (a,b,a*p[0]+b*p[1])
def check(file,n):
    values=set()
    images=set()
    lines=set()
    spectra=set()
    for row in (folder/file).read_text().splitlines():
        numbers = list(map(int,row.split()))
        if file=='unique41':
            assert numbers.pop(0)==41
        p=tuple(sorted(map(decode,numbers)))
        assert len(set(p))==len(p)==n and p not in values
        values.add(p)
        images.add(p)
        images.add(tuple(sorted((26-x,y)for x,y in p)))
        c=Counter(line(a,b)for a,b in combinations(p,2))
        if n==41:
            assert max(c.values())==1
            sig=tuple(sorted((a-c)**2+(b-d)**2 for (a,b),(c,d)in combinations(p,2)))
            if file=='distinct':assert sig not in spectra
            spectra.add(sig)
        else:
            assert max(c.values())==3 and sum(v>1 for v in c.values())==1
            lines.update(l for l,v in c.items()if v==3)
    print(file,len(values),'sets',len(images),'including reflection')
    if n==42:print('Required lines',len(lines),'directions',len(set(l[:2]for l in lines)))
    return values,images,lines
if __name__=='__main__':
    samples,_,_=check('distinct',41)
    full,images,_=check('unique41',41)
    _,_,lines=check('near42',42)
    assert samples<=full and len(samples)==316 and len(full)==321 and len(images)==639
    assert len(lines)==40 and len(set(t[:2]for t in lines))==8
