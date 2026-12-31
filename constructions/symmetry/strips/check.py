"""Exact check for the two-level invariant square sweep. Python 3, no dependencies."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

a=F(239,250)
b=F(259,500)
D=1-b
dmax=1-a

def plus(*polys):
    return [sum((p[i] for p in polys if i<len(p)),F(0)) for i in range(max(map(len,polys)))]

def times(*polys):
    p=[F(1)]
    for q in polys:
        if isinstance(q,(int,F)):
            q=[q]
        val=[F(0)]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q):
                val[i+j]+=x*y
        p=val
    return p

def neg(p):return times(-1,p)
def absolute(p):return list(map(abs,p))

def bernstein(p):
    n=len(p)-1
    return [sum(p[j]*dmax**j*F(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]

@lru_cache(None)
def log_bounds(c):
    assert isinstance(c,F) and c>0
    if c<1:
        l,u=log_bounds(1/c)
        return -u,-l
    if c>2:
        l,u=log_bounds(c/2)
        x,y=log_bounds(F(2))
        return l+x,u+y
    v=(c-1)/(c+1)
    l=sum(2*v**k/k for k in range(1,40,2))
    return l,l+2*v**41/(41*(1-v*v))

def mul_log(P,L):
    # L = u + v*d. Add an upper bound on P(d)*log L to result.
    global result,logd
    u,v=L
    assert u>=0 and u+v*dmax>0
    if u==0:
        logd=plus(logd,P)
        u,v=v,F(0)
    if u!=1: constants[u]=plus(constants.get(u,[F(0)]),P)
    z=-v/u
    assert 0<=z*dmax<F(1,20)
    # log(1-z*d) truncated after degree four with error at most (z*d)^5.
    result=plus(result,times(P,[0]+[-z**i/i for i in range(1,5)]),
                times(absolute(P),[0]*5+[z**5]))

def derivative_term(P,W,Wz):
    # Add an upper bound on P(d)*Wz*d / W(d), Wz a scalar.
    global result
    u,v=W
    if u==0:
        result=plus(result,times(P,Wz/v))
        return
    z=-v/u
    assert 0<=z*dmax<F(1,20)
    q=times(P,F(Wz)/u,[0,1])
    result=plus(result,times(q,[z**i for i in range(4)]),
                times(absolute(q),[0]*4+[2*z**4]))

def ray(cols,offset):
    global result
    terms=[]
    for (u,v),sz,coeff in cols:
        W=[F(u),F(v)]
        terms.extend((W,F(sz),H,c) for H,c in zip(heights,coeff))
    for W,S,H,c in terms:
        for V,T,G,k in terms:
            p,q=times(W,G),times(V,H)
            r=bernstein(plus(p,neg(q)))
            if max(r)<=0:
                x,y,X,Y,z,Z=W,V,G,H,S,T
            else:
                assert min(r)>=0
                x,y,X,Y,z,Z=V,W,H,G,T,S
                p,q=q,p
            # K=p*(2+log(q/p)), p=xX<=q=yY. Linearize in z at the chosen ray.
            dp=times([0,z],X)
            w=c*k
            result=plus(result,times(w,plus(times(2,p),times(offset,dp))))
            derivative_term(times(w,offset,p),y,Z)
            h=times(w,plus(p,times(offset,dp)))
            for L in (y,Y):mul_log(h,L)
            for L in (x,X):mul_log(neg(h),L)

def certify(case):
    global result, logd,constants
    # Bound 8*(risk - (1-d)^2).
    result=[F(-8),F(16),F(-8)]
    logd=[F(0)]
    constants={}
    if case=='middle':
        for _ in range(2):ray([((1,0),0,C),((1,-1),0,B)],F(0))
    else:
        z=F(2,3)
        offset=case-z
        ray([((0,z),1,C)],offset)
        ray([((2,-z),-1,C),((2,-1-z),-1,B),((0,1-z),-1,neg(B))],offset)
    for u,h in constants.items():
        lo,hi=log_bounds(u)
        result=plus(result,[max(i*lo,i*hi) for i in h])
    assert min(bernstein(logd))>=0
    # Upper tangent to log d at dmax.
    result=plus(result,times(logd,[log_bounds(dmax)[1]-1,1/dmax]))
    values=bernstein(result)
    print(case,'Bernstein coefficients for upper bound:',[round(float(v),9) for v in values])
    assert values[0]==0 and max(values[1:])<0

heights=[[F(0),F(1)],[F(2),F(-1)],[F(2),F(0)]]
C=[D,-D,F(1)]
B=[-2*D,2*D,-D]
assert (F('3.1415926')*(1-2*a*(1-a)*D))**2>12*(a*F('0.910172'))**2
for i in ('middle',0,1):certify(i)
