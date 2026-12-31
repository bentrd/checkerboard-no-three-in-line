"""Upper bound the total weighted cost and lower bound the counting exponent."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent

B=1048576
S=100000
U=1000000
M=3840
g=Q(73478515264,51957118025)
lo=Q('3.14159265358')
def evaluate(path):
    rows=[tuple(map(int,l.split())) for l in open(path)]
    m,v,r=rows.pop(0)
    total=Q(m,M*M*S)
    c=total*g/2
    var=Q(v,S)
    L=8
    cost=4*L**2*total/B
    print('mass',float(c),'variation',float(var),'corners',r,'first bin',float(cost))
    assert rows[0][0]==1 and rows[-1][0]==B
    error=0
    for (i,u,v),(j,w,y) in zip(rows,rows[1:]):
        assert 0<j-i and min(u,v,w,y)>=0
        dt=Q(j-i,B)
        cost+=2*dt*(Q(u+v+w+y,2)+Q((j-i)*(max(w-u,0)+max(y-v,0)),6*i))/U
        error+=4*dt*3*L**2*var*dt**2*B/(96*i)
    risk=g**3*(cost+error)/(4*lo**2)
    assert 16*sum(Q((-1)**i,(2*i+1)*5**(2*i+1)) for i in range(10))-4*sum(
        Q((-1)**i,(2*i+1)*239**(2*i+1)) for i in range(5))>lo
    assert (m,r)==(2394220458058,28006) and var==Q('1570.61046')
    assert c == Q(1374404409943717381229,1197091999296000000000)
    assert c>Q('1.148119') and c-risk > Q('0.10823')
    assert risk/c**3 < Q('0.687108')
    z=Q('1.148119')
    assert z-Q('0.687108')*z**3 > Q('0.108233')
    assert cost+error<Q('14.51442') and risk<Q('1.039887')
    print('angle', float(cost), 'error',float(error),'risk',float(risk),'exponent',float(c-risk))
if __name__=='__main__':
    up=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'upstream'/'m160.dat'
    base=up.read_bytes().replace(b'\r\n',b'\n')
    assert sha256(base).hexdigest()=='606cfb7c926e3b5c7ab6398dd35b85ce50c65de4421471653bfdac8c618a3b1a'
    raw=(here/'profile.dat').read_bytes().replace(b'\r\n',b'\n')
    assert sha256(raw).hexdigest()=='462c29a46c7012ca3c2313107e5147f69b5955d2b34b864619e2a7c60042b055'
    h=[list(map(int,l.split())) for l in base.splitlines()[1:161]]
    assert sum(map(max,h))==114738457
    assert Q(114738457,160*S)+Q(5,160)<8
    evaluate(here/'energy.txt')
