"""Finite two-window lower bound and explicit coordinates on M by N."""
from argparse import ArgumentParser
from math import isqrt
from crop import check_extras, conic, lower, prime


def bound(p,r):
    """Ceiling of the positive root using integer arithmetic only."""
    assert prime(p) and 1 <= r <= (p-1)//2
    c = 2*r-1
    d = (c + isqrt(c*c+4*(p-1)*r*c)) // (2*(p-1))
    return d + int((p-1)*d*d != c*(d+r))


def windows(p,r):
    assert prime(p) and 1 <= r <= (p-1)//2
    return (-(r//2), (p-r+1)//2)


def construct(m,n,e,p=None):
    if min(m,n) < 1 or e not in (0,1):
        raise ValueError('Need positive sides and color 0 or 1')
    if m>n:
        p,k,a,lo,pts=construct(n,m,e,p)
        return p,k,a,lo,[(y,x) for x,y in pts]
    if p is None:
        p=min(n//2,(2*m-1)//3)
        while p>m//2 and not prime(p):
            p-=1
    r=2*p-m
    if not (prime(p) and 2*p<=n and 1<=r<=(p-1)//2):
        raise ValueError('There is no eligible prime in the specified range')
    lo=m-2+bound(p,r)
    sq=[0]*p
    for t in range(p):
        sq[t*t%p]+=1
    for j in windows(p,r):
        a=(j+r)%p
        z=[t*t%p for t in range(j,j+r)]
        for k in range(1,p):
            if sum(sq[u-k] for u in z) <= 2*p-2-lo:
                pts=conic(m,2*p,p,k,a,0,e)
                assert len(pts)==lower(m,2*p,p,k,a,0)>=lo
                return p,k,a,lo,pts
    raise AssertionError('Two-window bound failed')


def test():
    tests=0
    for p in range(3,104,2):
        if not prime(p):
            continue
        for r in range(1,(p-1)//2+1):
            m,n=2*p-r,2*p
            c=2*r-1
            L=bound(p,r)
            assert (p-1)*L*L>=c*(L+r) and (p-1)*(L-1)**2<c*(L-1+r)
            i,j=windows(p,r)
            assert not ({t*t%p for t in range(i,i+r)} & {t*t%p for t in range(j,j+r)})
            for e in range(2):
                _,k,a,lo,pts=construct(m,n,e,p)
                assert len(pts)>=lo==m-2+L
                assert all(0<=x<m and 0<=y<n for x,y in pts)
                assert construct(n,m,e,p)[-1]==[(y,x) for x,y in pts]
                check_extras(n,e,[],pts)
                tests+=1
    print('Verified',tests,'two-window examples for primes through 103.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('sides',type=int,nargs='*')
    parser.add_argument('--color',type=int,choices=(0,1),default=0)
    parser.add_argument('--prime',type=int)
    args=parser.parse_args()
    if not args.sides:
        test()
    elif len(args.sides)==2:
        try:
            p,k,a,lo,pts=construct(*args.sides,args.color,args.prime)
        except ValueError as exc:
            parser.error(str(exc))
        print('# guaranteed',lo,'constructed',len(pts),'p',p,'k',k,'shift on shorter side',a)
        for x,y in pts:
            print(x,y)
    else:
        parser.error('Supply two sides, or omit both for self-checks.')
