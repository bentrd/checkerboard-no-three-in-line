"""Optional arithmetic checks for the dyadic obstructions manuscript.

All numbers are rational. Polynomial identities are checked on grids
larger than the separate degrees. Bounds use exact interval arithmetic.
This does not replace the combinatorial or analytic arguments.
"""
from fractions import Fraction as F
from itertools import product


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
    # Estimates for the squared-distance bill in moments.tex.
    K=F('.671')
    A=F('.78842')
    lam=F('.33071')
    amin=F('.58395')
    amax=F('.58397')
    assert amin < L0-p1 <= L1-p0 < amax
    assert 1-p0<A and b1<lam
    assert 1-p1+b0>amax/(2*K)
    assert amax<2*K*(1-p1) and amax<2*b0
    assert amin*(A+lam)-lam**2-K*A**2-amin**2/(4*K)>F(8,10**7)
    assert B0+(L0-p1)*(1-c1)-b1**2+j0*b0>F(".46")
    # Ring and central band estimates in rings.tex.
    assert (1-p1)/2-h1 > F(".33069")
    assert F(".50") < c0 and d1 < F(".67")
    for z,bound in ((F(".50"),F(".25")), (F(".40"),F(".184"))):
        y = z - F(".21159")
        assert 0 < y < amin and y*(2*amin-y) > bound
    assert F(".46")-F(".24")**2 == F(".4024")
    assert 2*F(".79646")+F(4,300) < F("1.607") < min(
        4*F(".4024"), 7*F(".25"), 9*F(".184"))
    assert F(".79646")+F(4,600) < F(".804") < 2*F(".4024")
    assert F("1.05")*F(".79646")+F(4,1200) < F(".84") == 2*(F(".46")-F(".20")**2)
    assert 632 < 401*F("1.57682") < 401*F("1.57683") < 633
    assert K*A**2<F(".418")
    assert T1<F(".79646") and T1/(2*K)<F(".5935")
    low,high=F('1.57682'),F('1.57683')
    u0=(8-(2-low)**3)/48
    u1=(8-(2-high)**3)/48
    l0=low**3/24
    assert u0>0 and 2*l0>u1
    assert F('1.187')<low*F('.868')**2
    assert F('.5935')**2<F('3.64')**2*u0*(2*l0-u1)
    assert 2/(3*K)+2*high/3+F(2,3)<F('2.72')
    assert L0+k0-c1>F(".31")
    assert j1-F(".05")<k0
    assert (F(".31")-F(".128"))*(F(".252")+F(".154"))>(1-L0)**2
    assert 2*h0*(2*h0+j0)>(1-L0)**2/2
    assert B0>F(".25")
    assert B0+(L0-p1)*(1-c1)-b1**2+j0*b0>F(".25")
    assert 2*(L0-p1)-F(".025")>F("1.14")
    A0=F(".78841")
    A1=F(".78842")
    assert A0<1-p1<1-p0<A1
    beta0=(3*A0-2)/5
    beta1=(3*A1-2)/5
    assert beta0/2>F(1,28) and beta0/16>F(1,220) and beta1/4<F(".025")
    assert A1-F("1.14")*beta0**2/(8*F(".81"))<F(63,80)
    for _ in range(50):
        mid=(a+b)/2
        if f(mid)<0: a=mid
        else: b=mid
    A0=1-params(a)[0]
    A1=1-params(b)[0]
    between("1.5768233968",2*A0,2*A1,"1.5768233969")
    between(".0730470",(3*A0-2)/5,(3*A1-2)/5,".0730471")
    print("All rational interval estimates passed.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled")
    check_identities()
    check_bounds()
