"""Recompute selected angular records with Python arbitrary-precision integers."""
from argparse import ArgumentParser
from pathlib import Path
from collections import defaultdict
from itertools import product
from audit import old_input, K, D, N, SCALE
from inputs import HERE, check

MESH=K*D
UNIT=10**6
CUTOFF=26950500000000000


def ceil_ratio(x,y):
    check(x>=0 and y>0,'nonnegative quotient')
    return -(-x//y)


def corners(rectangles):
    # Keep the original and the local perturbation separate.
    events=defaultdict(int)
    for x,y,size,h in rectangles:
        if h:
            events[x,y]-=h
            events[x+size,y]+=h
            events[x,y+size]+=h
            events[x+size,y+size]-=h
    return [(x,y,c) for (x,y),c in events.items() if c]


def transform(point,size,swap,reflect,extent):
    x,y=point
    if swap:
        x,y=y,x
    return (x,extent-size-y if reflect else y)


def evaluate_chart(X,Y,f,swap,reflect,h,hinges,cap):
    origin=transform((X,Y),1,swap,reflect,f*MESH)
    low=origin[1]*N-f*MESH
    high=(origin[1]+1)*N+f*MESH
    eligible=[j for j in range(K) if j*D*f*N<=high and (j+1)*D*f*N>=low]
    strips=sum(max(h[i][K-1-j if reflect else j] for j in eligible) for i in range(K))
    first=ceil_ratio((strips*D+120*cap)*UNIT,MESH*SCALE)
    chart=[]
    for x,y,c in hinges:
        i,j=transform((x,y),0,swap,reflect,MESH)
        chart.append((i*f,j*f,-c if reflect else c))
    for ox,oy in product((0,1),repeat=2):
        X0,Y0=transform((X+ox,Y+oy),0,swap,reflect,f*MESH)
        # Each entry makes one transition at most. Find it by binary search.
        changes=defaultdict(list)
        for i,j,c in chart:
            a,b=i-X0,N*(Y0-j)
            if c>0:
                u,v=a,b
            else:
                u=2*(2*i-2*origin[0]-1)
                v=(2*i-2*origin[0]-1)+2*N*(2*origin[1]+1-2*j)
            active=u+v>0
            if active:
                changes[1].append((c>0,a*c,b*c))
            if (N*u+v>0)!=active:
                l,r=1,N
                while r-l>1:
                    middle=(l+r)//2
                    if (middle*u+v>0)==active:
                        l=middle
                    else:
                        r=middle
                sign=-1 if active else 1
                changes[r].append((c>0,sign*a*c,sign*b*c))
        total=first**2
        a=b=0
        # The previous bin uses only the updates to positive corners at its
        # right endpoint. Negative corners switch at the start of the new bin.
        for j in range(1,N+1):
            updates=changes.get(j,())
            for positive,da,db in updates:
                if positive:
                    a+=da
                    b+=db
            if j>1:
                right=ceil_ratio((a*j+b)*UNIT,j*MESH*f*SCALE)
                total+=ceil_ratio(left**2+left*right+right**2,3)
                total+=ceil_ratio(max(0,right-left)*right,3*(j-1))
            for positive,da,db in updates:
                if not positive:
                    a+=da
                    b+=db
            if j<N:
                left=ceil_ratio((a*j+b)*UNIT,j*MESH*f*SCALE)
        yield total


def replay(h,groups,n):
    corrections=[]
    for index,(i,j,b) in enumerate(groups,1):
        for x,y in {(i,j),(j,i)}:
            u,v=150*D+x,150*D+y
            corrections.append((u,v,1,b if index<=n else -h[u//D][v//D]))
    base=((i*D,j*D,D,h[i][j]) for i,j in product(range(K),repeat=2))
    hinges=corners(base)+corners(corrections)
    cap=max(b for i,j,b in groups)
    visits=0
    def tile(x,y,f=1):
        nonlocal visits
        visits+=1
        charts=[evaluate_chart(x,y,f,s,r,h,hinges,cap)
                for s,r in product((False,True),repeat=2)]
        value=max(map(sum,zip(*charts)))
        if f==8 or value<=CUTOFF:
            return value
        return max(tile(2*x+a,2*y+b,2*f) for a,b in product((0,1),repeat=2))
    i,j,_=groups[n-1]
    result=tile(150*D+i,150*D+j)
    print('Group',n,'pivot',i,j,'visits',visits,'angular score',result,flush=True)
    return i,j,result


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--upstream',type=Path,default=HERE/'upstream')
    parser.add_argument('groups',nargs='*',type=int,default=[1,129,591,2101])
    args=parser.parse_args()
    h=old_input(args.upstream)
    groups=[tuple(map(int,row.split())) for row in (HERE/'proof.dat').read_text().splitlines()[1:]]
    scores=[tuple(map(int,row.split())) for row in (HERE/'scores.txt').read_text().splitlines()]
    for n in args.groups:
        check(1<=n<=len(groups) and replay(h,groups,n)==scores[n-1],'mismatched score')
    print('PASS selected integer recomputations')
