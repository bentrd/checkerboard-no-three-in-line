"""Finite two-color guarantees from stored witnesses and one-step inclusions."""
from check import records, directed, BASE
import json

if not __debug__:
    raise RuntimeError("Enable assertions")

sizes={}
def enter(m,e,k,p):
    assert len(set(p))==len(p)==k and all(0<=x<m and 0<=y<m and (x+y)%2==e for x,y in p)
    directed(p)
    sizes[m,e]=max(k,sizes.get((m,e),0))

for m,e,k,n,r,x0,y0,j,p in records():
    enter(m,e,k,p)
for filename in ['fill.txt','augmented.txt']:
    for line in (BASE/filename).read_text().splitlines():
        m,e,k,*w=map(int,line.split())
        enter(m,e,k,[divmod(t,m) for t in w])
for path in sorted((BASE/'small').glob('*.json')):
    crop=json.loads(path.read_text())
    enter(crop['side'],crop['colour'],crop['size'],list(map(tuple,crop['points'])))

for m in range(6,173):
    previous=max(sizes.get((m-1,e),0) for e in range(2))
    for e in (0,1):
        sizes[m,e]=max(previous,sizes.get((m,e),0),
                       sizes.get((m,1-e),0) if m%2==0 else 0)

def poly(t,b):
    return 401*t**3-1744*t**2*b+2240*t*b**2-768*b**3
b=10**9
lo=1576823396
assert poly(lo,b)>0>poly(lo+1,b)
for m in range(6,34):
    k=m*lo//b-1
    assert k==m*(lo+1)//b-1
    x,y=sizes[m,0],sizes[m,1]
    assert max(x,y)>=k-1
    if m<=32: assert min(x,y)>=k-1
    if m<=27 or m in [29,31]: assert max(x,y)>=k
print('At most one below target through 33, both colors through 32.')
for a,b,h,hi in [(3,2,1,35),(37,25,0,35),(29,20,0,47),(10,7,0,79),(7,5,0,82),
                 (11,8,0,87),(4,3,0,117),(13,10,0,123),(5,4,0,138),
                 (6,5,0,144),(7,6,0,148),(8,7,0,152),(9,8,0,172)]:
    assert all(sizes[m,e]>=a*m//b-h for m in range(6,hi+1) for e in range(2))
    print("Both colors through",hi,"from side 6 reach floor(%dm/%d) - %d."%(a,b,h))
