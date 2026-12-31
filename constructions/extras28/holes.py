"""Generate margin vectors from the initial 74,047 pairs without other exclusion data."""
from functools import lru_cache
import sys


@lru_cache(None)
def cost(q,m,k,x):
    if m<0 or k<0 or k>m or (m-k)%2 or m+k>2*(28-q) or abs(x)>m*27:
        return 10000
    if m==0:
        return 0
    u=2*q-27
    return min(a*u*u+cost(q+1,m-a,k-(a==1),x-a*u)for a in range(3))

def ways(q,m,k,x,z):
    if cost(q,m,k,x)>z:
        return
    if m==0:
        yield (),z
        return
    u=2*q-27
    for a in range(3):
        for v,w in ways(q+1,m-a,k-(a==1),x-a*u,z-a*u*u):
            yield (q,)*a+v,w

def gen(rows,lower):
    P=[2*i-27 for i in range(28)]
    Q=[2*i-26 for i in range(27)]
    for i,raw in enumerate(rows):
        D=list(map(int,raw.split()))[1:]
        n=D.count(1)
        assert len(D)==55 and sum(D[:28])==sum(D[28:])==43 and min(D)>=0 and max(D)<=2
        if n+26<lower:continue
        X=-sum(v*u for v,u in zip(D,P+Q))
        Y=-sum(v*u for v,u in zip(D,P+[-q for q in Q]))
        z=4*sum(u*u for u in P)-2*sum(v*u*u for v,u in zip(D,P+Q))
        assert 0<=z<=2658
        for k in range(13,0,-2):
            for l in range(13,0,-2):
                if k+l+n<lower:break
                j=cost(0,13,l,Y)
                for A,rem in ways(0,13,k,X,z-j):
                    for B,u in ways(0,13,l,Y,rem+j):
                        if u or sum(a%2 for a in A)!=sum(b%2 for b in B):continue
                        d=D+[2-S.count(i)for S in (A,B)for i in range(28)]
                        assert d.count(1)>=lower and sum(d)==172
                        yield i,d
    assert i==74046

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases=list(gen(sys.stdin,34))
    assert len(cases)==14
    assert all(d.count(1)==34 for _,d in cases)
    assert sorted(i for i,_ in cases)==[6112,6150]+[24962]*7+[24968,24973,24990,34699,38465]
    for i,d in cases:
        print(i,*d)
