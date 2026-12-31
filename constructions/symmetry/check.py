"""Small rational checks for symmetry/count.md and symmetry/rectangles.md."""
from fractions import Fraction as F
from pathlib import Path
import argparse

HOME = Path(__file__).resolve().parent
AREA = HOME.parent/'rectangle'/'area'
DEN = 10**8
PI = F('3.1415926')  # strict lower bound from rectangle/area/verify.py

def check(source=None):
    gamma = F(73478515264,51957118025)
    assert F('10.13989')*gamma < F('14.35')
    assert 12*F('14.35') < F('17.5')*PI**2
    if source:
        a = list(map(int,source.read_text().split()))
        k = a[0]
        assert k==160 and len(a)==1+k*k+(k+1)**2
        h,t = a[1:1+k*k], a[1+k*k:]
        for z,r in ((h,k),(t,k+1)):
            assert all(z[r*i+j]==z[r*j+i] for i in range(r) for j in range(i))
        assert max(h)==1013989 and min(h)==0
        for i in range(k):
            for j in range(k):
                b=i*(k+1)+j
                for d in (1,k+1):
                    assert len({t[b],t[b+d],t[b+k+2]})>=2
        print('Symmetric input arrays, peak height and clock checked')
    z = (AREA/'area.txt').read_text().splitlines()[0].split()
    assert z[:3]==['1','1.051','65']
    f=[F(int(x),DEN) for x in z[3:]]
    assert len(f)==64 and f[:13]==[F('1.99999')]*13
    r=F(48)/PI**2
    u=F(13,64)
    assert r*u<1
    integral=u-r*u*u/2
    loss=F('0.01')*F('3.44')*integral+65*F('0.004')**2
    assert integral < F('.103') and loss < F('.00459')
    total=f[0]*integral-loss
    assert total>F('.2009')
    print('Area, initial weighted mass after loss', float(total))
    goal={F(2):F('1.5151'), F('2.16'):F('1.5769'), F('2.2'):F('1.5913'), F('3.44'):F(2)}
    for row in (AREA/'windows.txt').read_text().splitlines():
        ratio,*values=row.split()
        s=F(ratio)
        q=[F(int(x),DEN) for x in values]
        a=sum(q)/len(q)
        assert a>goal.pop(s)
        k={F(2):6,F('2.16'):10,F('2.2'):5,F('3.44'):5}[s]
        top=q[0]
        assert q[:k]==[top]*k
        u=F(k,len(q))
        r=12*top**2/(PI**2*s)
        assert r*u<1
        factor=min(F(1),2/a)
        score=top*factor*(u-r*u*u/2)
        assert score > F('.2')
        if s==F('2.16'):
            assert score>F('.20546') and a<F('1.57691')
            assert (score-(a-F('1.57682')))/2>F('.1026')
        print('Aspect',s,'first strips', k, '/',len(q),'saving',float(score))
    assert not goal
    def poly(t):
        return 401*t**3-1744*t**2+2240*t-768
    assert poly(F('1.57682'))>0>poly(F('1.5769'))
    print('Rational comparisons passed. Area and angular enclosures are separate inputs.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--tiles',type=Path,help='Optional downloaded m160.dat')
    check(arg.parse_args().tiles)
