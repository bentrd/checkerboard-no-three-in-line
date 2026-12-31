"""Numerical certificate for averaging collinear triples on one checkerboard color."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SCALE = 10000
Q = 10**14


def parameters():
    def poly(t):
        return t**3 + 12*t**2 + 24*t - 18
    l,r = F('.57609'),F('.57610')
    assert poly(l)<0<poly(r)
    for _ in range(60):
        t=(l+r)/2
        if poly(t)<0:
            l=t
        else:
            r=t
    def A(t):
        return 1-(411-252*t-34*t**2)/1203
    def h(t):
        return (342-438*t-40*t**2)/1203
    # A increases, h decreases.
    assert F('.7884116983') < A(l) <= A(r) < F('.7884116985')
    assert F('.0635047843') < h(r) <= h(l) < F('.0635047844')
    assert F('.2750930859') < 1-A(r)+h(r) <= 1-A(l)+h(l) < F('.2750930861')
    for t in (l,r):
        a,b=A(t)/2+h(t),A(t)/2-h(t)
        e,f=A(t)-h(t)/2,A(t)+h(t)/2
        assert F('.457710')<a<F('.457712') and F('.330700')<b<F('.330702')
        assert F('.756658')<e<F('.756661') and F('.820163')<f<F('.820165')
    # Machin's identity with alternating series.
    def atan(b,k):
        return sum(F((-1)**i,(2*i+1)*b**(2*i+1)) for i in range(k))
    assert 16*atan(5,9)-4*atan(239,8)<F(355,113)


def sq(z):
    x=isqrt(z*Q**2//SCALE)
    return F(x,Q),F(x+1,Q)


def term(i,j):
    # Upper bound on the integral of a linear interpolant to power 3/2.
    if j<i:
        i,j=j,i
    a,b=F(i,SCALE),F(j,SCALE)
    if i==j:
        return a*sq(i)[1]
    return F(2,5)*(b*b*sq(j)[1]-a*a*sq(i)[0])/(b-a)


def integral(h,t):
    # Exact integral from 0 to t.
    n=len(h)-1
    k=min(n-1,int(t*n))
    x=t*n-k
    return (sum(F(u+v,2) for u,v in zip(h[:k],h[1:]))+x*h[k]+x*x*(h[k+1]-h[k])/2)/(n*SCALE)


def test(path,cap):
    raw=(HERE/path).read_bytes()
    lines=raw.splitlines()
    K,H,J,goal=map(int,lines[0].split())
    data=[list(map(int,l.split())) for l in lines[1:]]
    assert len(data)==K+2 and 1<=K<=24 and H==112 and J==56
    u,v=data[-2:]
    assert len(u)==len(v)==J+1 and all(len(row)==H+1 for row in data[:K])
    assert max(map(abs,u+v))<=20*SCALE
    assert all(0<=a<=20*SCALE for row in data[:K] for a in row)
    # Pass unambiguous canonical integers to the spatial verifier.
    wire=' '.join(map(str,[K,H,J,goal]+sum(data,[])))+'\n'
    subprocess.run([str(HERE/'check')],input=wire,text=True,check=True)
    G=sum(term(i,j) for row in data[:K] for i,j in zip(row,row[1:]))/(K*H)
    # Endpoint uncertainties below 10^-10 each, function bounds at most 20.
    R=integral(u,F('.7884116984'))+integral(v,F(1))-integral(v,F('.2750930860'))-F(1,10**7)
    if cap:
        assert max(u+v)<=0 and R<0
        multiplier=4/F('1.18')
    else:
        assert R>0
        multiplier=2/F('.7884116985')
    Z=F(goal,SCALE)+R*multiplier
    assert Z>0 and G>0
    M2=F(355,113)**2*G**2/(4*Z**3)
    print(path,'Z >=',float(Z),'G <=',float(G),'ceiling',float(M2)**.5,flush=True)
    if cap:
        assert M2<F('1.18')**2
    else:
        assert K==20 and M2<F(10,9)**2
        alpha0=F('1.576823396')
        sigma=F('.497')
        delta=F(1,50000)
        assert sigma*alpha0**2*(1-20*delta/(alpha0*Z))**3>M2
        assert F('2.01')*M2<alpha0**2
        assert Z>F('1.97') and F('.792')**3*alpha0**2>M2
        assert 1-F('1.97')*(1-F('.792'))/3<F('.864')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    parameters()
    test('full.dat',False)
    test('cap.dat',True)
