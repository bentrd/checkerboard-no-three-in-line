"""Exact lower bound for repeated displacements. Python 3.10+, standard library."""
from fractions import Fraction as Q
from bisect import bisect_right
from pathlib import Path

# Every polygon vertex has integral scaled coordinates. The possible normal
# determinants divide 120. Every interpolation is checked for divisibility.
L = 120*2*10**11
W = 10**5
n = 100
p = 21158830157*(L//10**11)
g = 72490691406*(L//10**11)
h = 6350478437*(L//10**11)
a = h//2
c = (L+p)//2-h
d = (L+p)//2+h
X = sorted({0,p-a,p+a,g,L,L-2*h} | {j*L//n for j in range(1,n)})
Z = sorted({p,c,d,L} | {j*L//(2*n) for j in range(1,2*n) if j*L>2*n*p})
H = [i*(L//1000) for i in (-4000,1100,1120,1140,1155,1165,1180,1190,1205,1220,1235,1250,1270,4000)]
Z2 = [2*x for x in Z]
H2 = [2*x for x in H]
forms = [(1,1,0),(1,-1,2*L),(-3,-1,4*L),(-3,1,2*L),
         (-1,-3,4*L),(1,-3,2*L)]


def roots():
    # The increasing cubic has a root in [lo,hi]. Evaluate the parameters
    # at rational endpoints by monotonicity on the positive half-line.
    lo, hi = Q(0), Q(1)
    for _ in range(70):
        x = (lo+hi)/2
        if x**3+12*x*x+24*x-18 < 0:
            lo=x
        else:
            hi=x
    def parameters(x):
        return ((411-252*x-34*x*x)/1203,
                (342-438*x-40*x*x)/1203,
                (450+690*x+74*x*x)/1203)
    for x in (lo,hi):
        u,v,w = parameters(x)
        assert 0 < Q(p,L)-u < Q(1,10**11)
        assert abs(v-Q(h,L)) < Q(1,10**11)
        assert 0 < w-Q(g,L) < Q(1,10**11)


def cut(points,form,level,side):
    A,B,C = form
    delta = [side*(A*x+B*y+C-level) for x,y in points]
    out=[]
    for i,(x,y) in enumerate(points):
        u,v = delta[i-1],delta[i]
        if u*v<0:
            r,s = points[i-1]
            xx,e = divmod(r*v-x*u,v-u)
            yy,f = divmod(s*v-y*u,v-u)
            assert e==f==0
            out.append((xx,yy))
        if v>=0:
            out.append((x,y))
    return out


def split(points,j,levels):
    A,B,C = form = forms[j]
    values = [A*x+B*y+C for x,y in points]
    start = bisect_right(levels,min(values))-1
    end = bisect_right(levels,max(values))-1
    # z and w below p are omitted. All four other functions
    # include two exterior zero bands, covering the whole range.
    if j>=2:
        assert 0<=start<=end<len(levels)-1
    for i in range(max(start,0),min(end+1,len(levels)-1)):
        z = cut(cut(points,form,levels[i],1),form,levels[i+1],-1)
        if len(z)>=3:
            yield i,z


def sector():
    for j in range(len(X)-1):
        for k in range(j,len(X)-1):
            x,u = X[j:j+2]
            y,v = X[k:k+2]
            middle = p-a<=x and u<=p+a
            if middle:
                if y<L-2*h:
                    continue
            elif x>=g or y>=g or y<p+a:
                continue
            poly=[(x,y),(u,y),(u,v),(x,v)]
            if j==k:
                poly.pop(1)
            for i,first in split(poly,0,Z2):
                if not ((c<=Z[i]<d) if middle else (p<=Z[i]<c)):
                    continue
                for l,last in split(first,1,Z2):
                    if ((c<=Z[l]<d) if middle else (Z[l]>=d)):
                        yield (j,k,i,l),last


def refine(points,band,cost,j=2):
    if j==6:
        area=sum(points[i-1][0]*y-points[i-1][1]*x for i,(x,y) in enumerate(points))
        assert area>=0
        if area:
            yield area,cost
        return
    for k,q in split(points,j,H2):
        yield from refine(q,band,cost+band[k],j+1)



def verify():
    roots()
    q,r,e=[tuple(map(int,row.split())) for row in
           Path(__file__).with_name('weights100.txt').read_text().splitlines()]
    assert len(q)==len(X)-1 and len(r)==len(Z)-1 and len(e)==len(H)-1
    assert e[0]==e[-1]==max(e)==0
    assert max(q[X.index(g):])<=0
    assert 2*max(q)+2*max(r)<=53*W

    def integral(weights,edges):
        return Q(sum(w*(v-u) for w,u,v in zip(weights,edges,edges[1:])),W*L)
    A=4*integral(q,X)+4*integral(r,Z)+8*integral(e,H)
    count=energy=area0=0
    for (i,j,k,l),poly in sector():
        price=q[i]+q[j]+r[k]+r[l]
        for area,cost in refine(poly,e,price):
            area0+=area
            energy+=area*max(cost,0)**2
            count+=1
    B=Q(energy,L*L*W*W)+Q(1,10000)
    assert Q(area0,L*L)+Q(3,10**9)<Q(".31616")
    assert Q(4*L,h+240)>Q("62.987")
    assert Q(1,2000)*(4-62*(Q(h+240,L)+Q(1,2000)))>Q(".000015")
    assert 2*A*A>Q('24.0947')*B
    assert A>12
    assert 2*(A-53*Q('.019'))**2>Q("20.2351")*B
    print("cells",count,"area",float(Q(area0,L*L)))
    print("A",A,"B",B)
    print("bounds",float(2*A*A/B),float(2*(A-53*Q('.019'))**2/B))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
