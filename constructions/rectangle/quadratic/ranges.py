"""Exact check for all aspect ratios in each indicated interval."""
from check import F, S, Path, risk, verify_pi

def transform(v):
    a,b,c,d=v
    return (18*a,54*b-27*c-15*a+6*d,54*c-27*b-15*d+6*a,18*d)


def certify(l,r,q,p):
    n=len(q)
    count=0
    def box(k,j,d=1):
        nonlocal count
        J=j-k
        if J+1<=n*d/r or J-1>=n*d/l:
            return
        assert d<2**28,(k,j,d,float(F(n*d,J)))
        m=3*d
        cs=[]
        for a in range(4):
            u=3*k+a
            v=3*j
            ds=[]
            for b in range(4):
                w=v-u
                h=0
                for i in range(max(k//d,0),min(j//d+1,n)):
                    L=max(u,m*i)
                    U=min(v,m*(i+1))
                    h+=(6*q[i]-2*p[i])*w*w*(U-L)+p[i]*((2*U-u-v)**3-(2*L-u-v)**3)
                ds.append(h)
                v+=1
            cs.append(transform(ds))
        cols=[transform(col) for col in zip(*cs)]
        v=9*S*S*n*m*(3*J)**3*18**4
        if all(cols[b][a]<=0 or cols[b][a]**2<v*(6*J+5*(b-a))**2 for a in range(4) for b in range(4)):
            count+=1
            return
        for a in range(2):
            for b in range(2):
                box(2*k+a,2*j+b,2*d)
    assert n/r>5
    for J in range(int(n/r),int(n/l)+1):
        for k in range(-J,n):
            box(k,k+J)
    return count


def area(q,p,l,r,g):
    n=len(q)
    assert len(p)==n and 1<=l<r
    m=F(sum(q),S*n)
    assert m>g
    low=[3*a-b for a,b in zip(q,p)]
    high=[3*a+2*b for a,b in zip(q,p)]
    E=list(map(max,low,high))
    assert min(low+high)>0
    assert max(q)**2<4*S*S*l and max(E)**2<81*S*S*l
    assert max(sum(low),sum(high))**2*r<36*S*S*n*n
    assert sum(E)**2*r<81*n*n*S*S
    cuts=certify(l,r,q,p)
    a,u=risk(F(1),q,p,0)
    b,v=risk(F(1),q,p,1)
    print(l,r,n,f'{float(m):.10f}',cuts,f'{float(max(a,b)):.10f}',u+v,flush=True)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    verify_pi()
    expected=[('1','1.16','1.059'),('1.16','1.5','1.063'),('1.5','2','1.069'),
              ('2','3','1.0744'),('3','3.43','1.078')]
    for line in Path(__file__).with_name('ranges.txt').read_text().splitlines():
        l,r,g,*a=map(F,line.split())
        assert all(x.denominator==1 for x in a)
        n=len(a)//2
        assert (l,r,g)==tuple(map(F,expected.pop(0)))
        area(list(map(int,a[:n])),list(map(int,a[n:])),l,r,g)
    assert not expected
