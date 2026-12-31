"""Generate and verify single-color no-three sets. All coordinates start at zero."""
from argparse import ArgumentParser
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

directory = Path(__file__).resolve().parent
MAX_SIDE = 32768


@lru_cache(None)
def prime(p):
    return p >= 3 and p % 2 and all(p%d for d in range(3,isqrt(p)+1,2))


def count(a,p):
    """Number of square roots modulo the odd prime p."""
    return (pow(a, (p-1)//2, p)+1) % p


def lower(m,n,p,k,a,b):
    """Clip the 2p square on coordinates starting at residues a,b."""
    assert prime(p) and 0 < k < p and 1 <= m <= 2*p and 1 <= n <= 2*p
    return (2*p-2 - sum(count(i*i-k,p) for i in range(a+m,a+2*p))
                  - sum(count(i*i+k,p) for i in range(b+n,b+2*p)))


def conic(m,n,p,k,a,b,e):
    assert prime(p) and 0 < k < p and 1 <= m <= 2*p and 1 <= n <= 2*p and e in (0,1)
    ys = {}
    for y in range(n):
        ys.setdefault(((y+b)**2 % p, y%2), []).append(y)
    return [(x,y) for x in range(m)
            for y in ys.get((((x+a)**2-k) % p, (x+e)%2), ())]


def check_extras(n,e,base,extra):
    pts = list(base)
    assert len(set(pts+extra)) == len(pts)+len(extra)
    assert all(0<=x<n and 0<=y<n and (x+y)%2==e for x,y in pts+extra)
    for x,y in extra:
        seen = set()
        for u,v in pts:
            a,b = u-x,v-y
            d = gcd(a,b)
            if a<0 or (a==0 and b<0):
                d = -d
            key = a//d,b//d
            assert key not in seen
            seen.add(key)
        pts.append((x,y))
    return pts


def rows(name):
    for line in (directory/name).read_text().splitlines():
        yield list(map(int,line.split()))


def required(n):
    return n + (isqrt(n) if n<=4096 else 0)


def verify():
    small = set()
    for n,e,*ix in rows('small.txt'):
        assert 6<=n<=27 and e in (0,1) and len(ix)>=required(n)
        assert (n,e) not in small
        check_extras(n,e,[],[divmod(i,n) for i in ix])
        small.add((n,e))
    assert len(small)==44
    print('Direct small boards',len(small))
    # For even n the whole board can be reflected to change color.
    nxt = 28
    plain = extended = extra_count = 0
    for n,end,p,k,a,b,e,*ix in rows('cover.txt'):
        assert 6<=n<=nxt<=end<=MAX_SIDE and e in (0,1)
        target = max(required(nxt),required(end))
        if nxt<=4096<=end:
            target = max(target,required(4096))
        if ix:
            assert n%2==0
            extra = [divmod(i,n) for i in ix]
            P = conic(n,n,p,k,a,b,e)
            assert len(check_extras(n,e,P,extra)) >= target
            extended += 1
            extra_count += len(ix)
        else:
            assert lower(n,n,p,k,a,b) >= target
            plain += 1
        nxt = end+1
    assert nxt == MAX_SIDE+1
    print('Pure crops',plain,'augmented crops',extended,'added sites',extra_count)
    print('Verified both colors at every side from 6 to',nxt-1)


def example(n,color):
    if not (6<=n<=MAX_SIDE and color in (0,1)):
        raise ValueError(f'Need 6 <= n <= {MAX_SIDE} and color 0 or 1')
    if n < 28:
        for m,e,*ix in rows('small.txt'):
            if n==m and e==color:
                return [divmod(i,n) for i in ix]
    else:
        for m,end,p,k,a,b,e,*ix in rows('cover.txt'):
            if end<n:
                continue
            assert m<=n
            if not ix:
                return conic(m,m,p,k,a,b,color)
            P = conic(m,m,p,k,a,b,e) + [divmod(i,m) for i in ix]
            assert len(P)>=required(n)
            return P if e==color else [(m-1-x,y)for x,y in P]
    raise ValueError('Missing record')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('n',nargs='?',type=int)
    parser.add_argument('--color',type=int,choices=(0,1),default=0)
    parser.add_argument('--direct',action='store_true',
                        help='Independently check every direction in an emitted example')
    args = parser.parse_args()
    if args.n is None:
        verify()
    else:
        P = example(args.n,args.color)
        if args.direct:
            check_extras(args.n,args.color,[],P)
        print('#',len(P),'points, side',args.n,'color',args.color)
        for x,y in P:
            print(x,y)
