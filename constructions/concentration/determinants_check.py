"""Small arithmetic checks for Nonzero triple determinants.

Uses only the Python standard library. Run with assertions enabled.
The checks concern identities, scalar inequalities and normalization.
They do not certify the combinatorial proof or the external theorems.
"""

from fractions import Fraction as F
from itertools import product
from math import factorial, gcd

def f(t):
    return t**3 + 12*t**2 + 24*t - 18


def H(z):
    return 401*z**3 - 1744*z**2 + 2240*z - 768


def params(t):
    return ((411-252*t-34*t**2)/1203,
            (342-438*t-40*t**2)/1203,
            (450+690*t+74*t**2)/1203,
            (26976+28050*t+2677*t**2)/55338)


def check_identities():
    # Degrees in t are at most six. For the bivariate identities the
    # degrees in each of z,w separately are at most two.
    for t in map(F,range(7)):
        p,h,g,L=params(t)
        A=1-p
        c=(1+p)/2-h
        d=c+2*h
        j=1-2*h-L
        k=L-g
        b=c-p
        B=b*(2*L-c-p)
        U=lambda z: B+(L-p)*(z-c)
        V=lambda z: ((z-L)**2-k**2)/2
        W=lambda z: V(p)+h**2/8+(p-L)*(z-p)
        T=2*B+2*h*(L-p)+W(p)
        I=A*(B+h*(L-p))-2*b**3/3+j*b**2
        J=(L**3-k**3)/6-k**2*g/2+h**3/12
        assert H(2*A)==64*f(t)*(4913*t**3+50286*t**2+53652*t-275958)/4341627
        assert j**2-k**2-h**2/4==-2*(5*t-69)*f(t)/83007
        assert 4*(I+J)-2*A*T==-2*f(t)*(12299*t**3+157452*t**2+410886*t+151902)/99857421
        for z,w in product(map(F,range(3)),repeat=2):
            assert U(z)+U(w)+W(z+w-1)==T
            assert U(z)-(z-c)*(z-c+j)==(z-p)*(2*(L-p)-(z-p))
            assert W(z)-V(z)==h**2/8-(z-p)**2/2
            # R terms cancel when the two gains G are subtracted.
            balance=(U(z)+U(w)+V(z+w-1)+V(1+z-w)-T
                     -(z-c)*(z-c+j)-(d-w)*(d-w+j))
            assert balance==(j**2-k**2-h**2/4)/2
    print("All polynomial identities passed.")


def between(low,lo,hi,high):
    assert F(low)<lo<=hi<F(high)


def check_bounds():
    a=F(".57609")
    b=F(".57610")
    assert f(a)<0<f(b)
    assert H(0)<0<H(1) and H(2)<0<H(3)
    # p,h decrease and g,L increase on this interval.
    p1,h1,g0,L0=params(a)
    p0,h0,g1,L1=params(b)
    between(".21158",p0,p1,".21159")
    between(".06350",h0,h1,".06351")
    between(".72490",g0,g1,".72492")
    between(".79554",L0,L1,".79555")
    j0=1-2*h1-L1
    j1=1-2*h0-L0
    k0=L0-g1
    k1=L1-g0
    between(".077",j0,j1,".078")
    between(".070",k0,k1,".071")
    c0=(1+p0)/2-h1
    c1=(1+p1)/2-h0
    d0=(1+p0)/2+h0
    d1=(1+p1)/2+h1
    assert 0<p0-h1/2<p1+h1/2<c0<c1<d0<d1<g0<g1<L0<L1<1
    b0=c0-p1
    b1=c1-p0
    B0=b0*(2*L0-c1-p1)
    B1=b1*(2*L1-c0-p0)
    T0=2*B0+2*h0*(L0-p1)+((p1-L0)**2-k1**2)/2+h0**2/8
    T1=2*B1+2*h1*(L1-p0)+((p0-L1)**2-k0**2)/2+h1**2/8
    between(".79",T0,T1,".80")
    # P on [0,c], [c,d], [d,1]. Bound each endpoint required.
    assert F(".50") < c0 < c1 < F(".58") < F(".65") < d0
    assert b1 < L0-p1
    assert B0+(L0-p1)*(1-c1)-b1**2+j0*b0>F(".46")
    for start, bound in ((".40",".184"),(".47",".23"),(".50",".25")):
        r = F(start)-p1
        assert r*(2*(L0-p1)-r)>F(bound)
    for start, bound in ((".58",".27"),(".65",".31")):
        assert B0+(L0-p1)*(F(start)-c1)>F(bound)
    assert L0+k0-c1>F(".31")
    assert j1-F(".05")<k0
    assert (F(".31")-F(".128"))*(F(".252")+F(".154"))>(1-L0)**2
    assert 2*h0*(2*h0+j0)>(1-L0)**2/2
    assert 2*(1-p0)<3*F(".53")
    for start, bound in ((".25",".31"),(".35",".27"),(".42",".25"),(".50",".23")):
        assert 4*F(start)*F(bound)**2>=F(".31")**2
    assert F(1,3)>F(".31")
    assert 3*F(".81")/(8*F(".31"))<F(".99")
    # Other strict asymptotic margins.
    c=F(".95")
    assert 5*c>6-2*c*c and c+c*c/2>1
    assert 11*c*c>9*c and 8*c>12-5*c*c
    assert (c*c-c/2)/3>F(".14")
    assert F(4,5)/(F(6,5)*F(8,7)*F(12,11))>F(1,2)
    assert (F(1,4)+F(1,6)+F(1,10)+F(1,12))/4==F(".15")
    assert F(124,125)*F(".6")>F(1,2)
    assert H(F("1.57682339687"))>0>H(F("1.57682339688"))
    assert F("1.61266029")<F(45,44)*F("1.57682339687")
    assert F(45,44)*F("1.57682339688")<F("1.61266030")
    print("All scalar margins passed.")


def weights(t):
    """Local formula from Section 3, with t>=2."""
    n=t
    values={1:1}
    for l in range(2,t+1):
        if n%l:
            continue
        a=1
        while n%l==0:
            n//=l
            a*=l
        local={1:1,a:a}
        h=l
        while h<a:
            local[h]=h-h//l
            h*=l
        values={i*j:u*v for i,u in values.items() for j,v in local.items()}
    return values


def check_counts():
    for t in range(2,25):
        vectors=list(product(range(t),repeat=2))
        directions={frozenset(((i*x)%t,(i*y)%t) for i in range(t))
                    for x,y in vectors if gcd(x,y,t)==1}
        w=weights(t)
        assert sum(F(v,h*h) for h,v in w.items())==F(len(directions),t)
        for x,y in vectors:
            assert sum(v for h,v in w.items() if x%h==y%h==0)==sum((x,y) in d for d in directions)
    print("Direction counts passed for t from 2 through 24.")


def check_carry():
    # The sample masks are monic with mixed coefficients.
    for p in (13,17,19,23,29,31,37,41,43):
        for h in range(2,(p-2)//3+1):
            values=[]
            for b in range(p):
                total=sum(((-i)**h-3*i+1)*((b-i)**h-7*(b-i)+2)
                          for i in range(1,b+1))
                values.append(total%p)
            for _ in range(2*h+1):
                values=[(b-a)%p for a,b in zip(values,values[1:])]
            assert set(values)=={(-1)**h*factorial(h)**2%p}
    print("Carry leading differences passed on sample masks.")


def check_small():
    """Enumerate all admissible sets attaining every first coordinate for q<=6."""
    for q in range(2,7):
        counts=[0,0,0]
        def visit(placed,allowed):
            if len(placed)+len(allowed)<q:
                return
            if len(set(x for x,y in placed))==q:
                counts[0]+=1
                counts[1]+=int(len(placed)>q)
                if all(len({(a*x+b*y)%q for x,y in placed})==q
                       for a,b in [(0,1),(1,1),(1,-1)]):
                    counts[2]+=1
            while allowed:
                a,b=allowed.pop()
                new=[(x,y) for x,y in allowed if all(
                    ((a-u)*(y-v)-(b-v)*(x-u))%q
                    for u,v in placed)]
                visit(placed+[(a,b)],new)
        # Translate a point to the origin. Translation preserves all tests.
        visit([(0,0)],list(product(range(q),repeat=2))[1:])
        assert bool(counts[2])==(q==2)
        assert bool(counts[1])==(q in (2,3))
        print(f"q={q}, through origin, first full {counts[0]}, "
              f"first full and size > q {counts[1]}, all four full {counts[2]}")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check_identities()
    check_bounds()
    check_counts()
    check_carry()
    check_small()
