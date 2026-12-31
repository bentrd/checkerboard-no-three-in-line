"""Generate certified lower bounds on either color of an M by N board."""
from argparse import ArgumentParser
from itertools import accumulate
from functools import lru_cache
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0,str(root/'crops'))
sys.path.insert(0,str(root/'rectangle'))
from bounds import bounds
from construction import first_odd_prime
from crop import check_extras, conic, example, prime, MAX_SIDE
from windows import construct as two_windows


def parabola(m,n,e,p):
    """Find a best vertical translate among the y=x^2+b (mod p) lifts."""
    assert prime(p) and p >= m
    # In a column with y=2j+h the permitted j are 0,...,count-1.
    # After adding c to j mod p, there are q or q+1 usable sites,
    # with the bonus occurring on one cyclic interval of translates.
    columns = []
    delta = [0]*(p+1)
    for x in range(m):
        h = (x+e)%2
        t = ((x*x-h)*((p+1)//2))%p
        count = min(2*p,(n+1-h)//2)
        q,r = divmod(count,p)
        columns.append((h,t,count))
        delta[0] += q
        a = (-t)%p
        delta[a] += 1
        if a+r > p:
            delta[0] += 1
        delta[(a+r)%p if a+r>p else a+r] -= 1
    lengths = list(accumulate(delta[:p]))
    c = max(range(p),key=lengths.__getitem__)
    pts = [(x,2*j+h) for x,(h,t,count) in enumerate(columns)
           for j in range((t+c)%p,count,p)]
    assert len(pts)==lengths[c]
    return pts


def fit(points,m,n,e):
    if not points or max(x for x,y in points)>=m or max(y for x,y in points)>=n:
        return []
    x,y=points[0]
    if (x+y)%2==e:
        return [(x,y) for x,y in points]
    if m%2==0:
        return [(m-1-x,y) for x,y in points]
    if n%2==0:
        return [(x,n-1-y) for x,y in points]
    if max(x for x,y in points)<m-1:
        return [(x+1,y) for x,y in points]
    if max(y for x,y in points)<n-1:
        return [(x,y+1) for x,y in points]
    return []


def stored():
    for path in sorted((root/'boards').glob('*.json')):
        yield path.name, json.loads(path.read_text())['points']
    for path in sorted((root/'board30'/'odd').glob('*.json')):
        yield path.name, json.loads(path.read_text())['points']
    path = root/'fourjump'/'26x28-0.json'
    yield path.name, json.loads(path.read_text())['points']
    folder = root/'rectangle'/'full'
    for row in json.loads((folder/'witnesses.json').read_text()):
        yield f"{row['M']}x{row['N']}",row['points']
    for path in sorted(folder.glob('*x*.json')):
        data=json.loads(path.read_text())
        for pts in (data if path.name=='7x11.json' else [data]):
            yield path.name,pts


records=list(stored())


@lru_cache(maxsize=32)
def square(m,e):
    return example(m,e)


@lru_cache(None)
def transfers():
    """Certified square crops and additional examples, largest first."""
    found=[]
    for source,skip in [('witnesses.txt',5),('fill.txt',0),('augmented.txt',0)]:
        for i,row in enumerate((root/'lifted'/source).read_text().splitlines(),1):
            side,e,size,*data=map(int,row.split())
            pts=[divmod(t,side) for t in data[skip:]]
            assert len(pts)==size
            found.append((size,side,e,f'lifted/{source} line {i}',pts))
    for f in sorted((root/'lifted'/'small').glob('*.json')):
        b=json.loads(f.read_text())
        found.append((b['size'],b['side'],b['colour'],f'lifted/small/{f.name}',b['points']))
    return sorted(found, reverse=True)


def transferred(m,n,e):
    for _,side,color,label,pts in transfers():
        if side>m:
            continue
        placement=fit(pts,m,n,e)
        if placement:
            return label,placement
    return 'empty',[]


def candidates(m,n,e):
    # This first pair is enough for the trivial lower bound.
    yield 'first sites',[(x,y) for x in range(min(m,4))
                         for y in range((x+e)%2,min(n,4),2)][:2]
    for name,pts in records:
        yield name,fit(pts,m,n,e)
        yield name,fit([(y,x) for x,y in pts],m,n,e)
    yield transferred(m,n,e)
    if 6<=m<=MAX_SIDE:
        yield 'square certificate',square(m,e)
    p=first_odd_prime(m)
    yield 'translated parabola',parabola(m,n,e,p)
    p=m//2
    while p>=3 and not prime(p):
        p-=1
    if p>=3:
        yield 'embedded hyperbola',conic(2*p,2*p,p,1,0,0,e)
    p=min(n//2,(2*m-1)//3)
    while p>m//2 and not prime(p):
        p-=1
    if 2*p>m and prime(p):
        yield 'two windows',two_windows(m,n,e,p)[-1]

def construct(m,n,e):
    if n<m:
        label,pts,hi=construct(n,m,e)
        return label,[(y,x) for x,y in pts],hi
    lo,hi=bounds(m,n,e)
    # These are separately proved upper bounds. See crops/README.md.
    if m==n:
        hi=min(hi,{25:38,26:40,28:43,31:48}.get(m,hi))
    if (m,n)==(27,28):  # rectangle/guided/README.md
        hi=min(hi,42)
    if (m,n) in ((7,11),(10,16),(14,23)):
        hi=min(hi,2*m-1)
    label,pts='empty',[]
    for name,q in candidates(m,n,e):
        if len(q)>len(pts):
            label,pts=name,q
        if len(pts)==hi:
            break
    assert len(pts)==len(set(pts)) and lo<=len(pts)<=hi
    assert all(0<=x<m and 0<=y<n and (x+y)%2==e for x,y in pts)
    return label,pts,hi


def test():
    count=0
    for m in range(1,43):
        for n in range(m,5*m+1):
            for e in range(2):
                label,pts,hi=construct(m,n,e)
                check_extras(n,e,[],pts)
                assert construct(n,m,e)[1]==([(y,x) for x,y in pts] if m!=n else pts)
                if (m,n) in ((6,10),(7,11),(8,12),(10,16),(14,23)):
                    assert len(pts)=={6:12,7:13,8:16,10:19,14:27}[m]
                if (m,n)==(27,28):
                    assert hi==42 and len(pts)>=41
                if (m,n)==(26,28):
                    assert len(pts)>=41
                count+=1
    for m in range(6,173):
        sizes=[]
        for e in range(2):
            _,pts,_=construct(m,m,e)
            check_extras(m,e,[],pts)
            sizes.append(len(pts))
        for a,b,hi in [(37,25,35),(29,20,47),(10,7,79),(7,5,82),(11,8,87),
                       (4,3,117),(13,10,123),(5,4,138),(6,5,144),(7,6,148),
                       (8,7,152),(9,8,172)]:
            if m<=hi: assert min(sizes)>=a*m//b
        if m<=33:
            # See lifted/coverage.py for the exact root bracket.
            target=m*1576823396//10**9-1
            if m<=27 or m in (29,31): assert max(sizes)>=target
            assert max(sizes)>=target-1 and (m==33 or min(sizes)>=target-1)
    print('Checked finite square guarantees on both colors from side 6 through 172.')
    print('Verified',count,'examples on rectangles through width 42.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('sides',type=int,nargs='*')
    parser.add_argument('--color',type=int,choices=(0,1))
    parser.add_argument('--points',action='store_true',help='emit zero-based coordinates')
    parser.add_argument('--direct',action='store_true',help='check all directions in quadratic time')
    args=parser.parse_args()
    if not args.sides:
        test()
    elif len(args.sides) in (1,2) and min(args.sides)>0:
        m,n=args.sides[0],args.sides[-1]
        for e in ((0,1) if args.color is None else [args.color]):
            method,pts,hi=construct(m,n,e)
            if args.direct:
                check_extras(max(m,n),e,[],pts)
            info = '    cited upper bound' if (m==n and m in (25,26,28,31)) or sorted([m,n])==[27,28] else ''
            print(f'# {m} x {n} color {e}    {len(pts)} <= maximum <= {hi}    {method}{info}')
            if args.points:
                for x,y in pts:
                    print(x,y)
    else:
        parser.error('Supply one or two positive dimensions or omit both for self-checks.')
