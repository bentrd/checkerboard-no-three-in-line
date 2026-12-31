"""Recompute the variation moment, chord bound and exponent for the reordered profile."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
K=160
D=24
M=K*D
S=100000
B=2**22
G=Q(73478515264,51957118025)
PI=Q('3.14159265358')


def check(ok,why):
    if not ok:
        raise ValueError(why)


def strip_bound(h):
    # For 0<=t<=1, y=tx+c, in units of one coarse cell.
    # Subdivide t with mesh 1/K, and c with mesh 1.
    best=0
    for table in (h,[r[::-1] for r in h]):
        for k in range(K):
            sums=[0]*(2*K)
            for i,column in enumerate(table):
                a=(k*i)//K
                b=((k+1)*(i+1)-1)//K+1
                # For c in [z,z+1] the possible cells have z+a <= j <= z+b.
                for z in range(-b,K-a):
                    sums[z+K]+=max(column[max(0,z+a):z+b+1])
            best=max(best,max(sums))
    return Q(best,K*S)+Q(5,K)


def corner_moment(h,groupfile):
    d=defaultdict(int)
    def tile(i,j,k,w):
        d[i,j]+=w
        d[i+k,j]-=w
        d[i,j+k]-=w
        d[i+k,j+k]+=w
    mass=D**2*sum(map(sum,h))
    for i,col in enumerate(h):
        for j,w in enumerate(col):
            tile(i*D,j*D,D,w)
    for line in groupfile.read_text().splitlines()[1:]:
        i,j,w=map(int,line.split())
        for a,b in {(i,j),(j,i)}:
            tile(3600+a,3600+b,1,w)
            mass+=w
    v=sum(map(abs,d.values()))
    moment=Q(sum(abs(w)*(2*i-M)**2 for (i,j),w in d.items()),8*M*M*S)
    return (mass,v,sum(w!=0 for w in d.values())),moment


def energy(parent,base,groupfile,path,den):
    with tempfile.TemporaryDirectory() as work:
        source=(parent/'signed'/'energy.cpp').read_text()
        check(source.count('B = 1048576')==1,'upstream denominator declaration')
        src=Path(work)/'energy.cpp'
        src.write_text(source.replace('B = 1048576','B = '+str(den)))
        exe=Path(work)/'energy'
        subprocess.run(['g++','-std=c++17','-O3','-fsanitize=signed-integer-overflow',
            '-fno-sanitize-recover=all',str(src),'-o',str(exe)],check=True)
        result=subprocess.run([str(exe),str(base),str(groupfile)],check=True,capture_output=True)
        check(result.stdout==path.read_bytes(),'energy replay')


def evaluate(parent,up,replay):
    profile=HERE/'profile.dat'
    path=HERE/'energy.txt'
    check(sha256(profile.read_bytes().replace(b'\r\n',b'\n')).hexdigest()==
          '3d972db6e12f8cba0eb67141fdc095c600d2113d877b0a295972974b38ac6ca3','profile')
    raw=(up/'m160.dat').read_bytes().replace(b'\r\n',b'\n')
    check(sha256(raw).hexdigest()=='606cfb7c926e3b5c7ab6398dd35b85ce50c65de4421471653bfdac8c618a3b1a','base')
    h=[list(map(int,l.split())) for l in raw.splitlines()[1:161]]
    L=strip_bound(h)
    thin=[[w*(100000-650*max(0,120-i-j))//100000 for j,w in enumerate(row)]
          for i,row in enumerate(h)]
    thinfile=HERE/'thin.txt'
    if replay:
        energy(parent,up/'m160.dat',profile,path,B)
        with tempfile.TemporaryDirectory() as work:
            fn=Path(work)/'thin.dat'
            fn.write_text('160\n'+''.join(' '.join(map(str,row))+'\n'for row in thin))
            energy(parent,fn,profile,thinfile,2**20)
    c,risk=estimate(h,profile,path,B,L)
    d,small=estimate(thin,profile,thinfile,2**20,L)
    check(c==Q(2748813694986004713683,2394183998592000000000),'full coefficient')
    check(d==Q(2394616954017325908563,2394183998592000000000)>1,'thinned coefficient')
    check(L==Q(35498361,8000000),'strip cap')
    check(risk*4*PI**2/G**3<Q('14.508778'),'full angle')
    check(risk<Q('1.0394822')<Q('1.0129913')**3,'full endpoint')
    check(risk/c**3<Q('0.686838'),'full ratio')
    check(small/d**3<Q('0.842133')**3,'unit endpoint')
    check(1-Q('0.842133')**3>Q('0.402769'),'unit exponent')
    z=Q('1.148121')
    p=Q('0.842133')+(Q('1.0129913')-Q('0.842133'))*(z-1)/(c-1)
    check(z-p**3>Q('0.108639'),'near-full exponent')
    print('PASS counting inequalities')


def estimate(h,profile,path,B,L):
    header,W=corner_moment(h,profile)
    assert_pi=16*sum(Q((-1)**i,(2*i+1)*5**(2*i+1)) for i in range(10))
    assert_pi-=4*sum(Q((-1)**i,(2*i+1)*239**(2*i+1)) for i in range(5))
    check(assert_pi>PI,'Machin bound')
    rows=[tuple(map(int,l.split())) for l in path.read_text().splitlines()]
    check(rows.pop(0)==header,'mass and corner totals')
    check(rows[0][0]==1 and rows[-1][0]==B,'positive slope range')
    total=Q(header[0],M*M*S)
    c=G*total/2
    cost=4*L**2*total/B
    print('Header',header,'samples',len(rows),'C',float(c))
    print('Chord bound',L,float(L),'moment',W,float(W))
    error=0
    for (i,u,v),(j,w,y) in zip(rows,rows[1:]):
        check(0<j-i and min(u,v,w,y)>=0,'slope samples')
        dt=Q(j-i,B)
        cost+=2*dt*(Q(u+v+w+y,2)+Q((j-i)*(max(w-u,0)+max(y-v,0)),6*i))/10**6
        error+=4*dt*L**2*W*dt**2*B/(4*i)
    risk=G**3*(cost+error)/(4*PI**2)
    print('Angle',float(cost+error),'including error',float(error),'risk',float(risk))
    print('Ratio',float(risk/c**3),'net',float(c-risk))
    return c,risk


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--parent',type=Path,default=HERE.parent)
    parser.add_argument('--upstream',type=Path)
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    parent=args.parent.resolve()
    evaluate(parent,(args.upstream or parent/'upstream').resolve(),args.replay)
