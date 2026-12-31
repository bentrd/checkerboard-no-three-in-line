"""Check the line and mass inequalities and both sets of angular records."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
from inputs import HERE, get, check

K = 160
D = 24
N = 8192
SCALE = 10**5
G = Q(73478515264,51957118025)
EPS = Q(1,10**11)
PI_LO = Q(314159265358,10**11)
TARGET = Q(1148115,10**6)


def atan_series(q,n):
    return sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))


def old_input(folder):
    get(folder)
    data = list(map(int,(folder/'m160.dat').read_text('ascii').split()))
    check(data[0]==K and len(data)==1+K*K+(K+1)**2, 'table size')
    h=[data[1+K*i:1+K*(i+1)] for i in range(K)]
    for i in range(K):
        for j in range(K):
            check(0<=h[i][j]<=1600000 and h[i][j]==h[j][i], 'heights')
    check(sum(map(sum,h))==4156569442,'base mass')
    return h


def old_angle(folder):
    # Check the arithmetic of the records. Their geometric scores are assumed.
    largest = Q()
    visits = leaves = 0
    for part in range(32):
        lines=(folder/'records'/f'sector{part:02d}.txt').read_text('ascii').splitlines()
        check(lines[:2]==[f'part {part} of 32','mass 4156569442/2560000000'],'header')
        d,n=16,2048
        count=sum((2*j+1)*d*d for j in range(part,K,32))
        total=accepted=0
        check(len(lines)%2==1,'stages')
        for head,body in zip(lines[2:-1:2],lines[3:-1:2]):
            check(count and head==f'D {d} N {n} count {count}','part coverage')
            row=body.split()
            check(row[:8:2]==['accepted','max','digest','remaining'],'score syntax')
            ok,v,remaining=map(int,(row[1],row[3],row[7]))
            check(ok+remaining==count and v>=0,'subdivision totals')
            largest=max(largest,Q(v,n*10**12))
            total+=count
            accepted+=ok
            d,n,count=2*d,min(32768,2*n),4*remaining
        check(count==0 and lines[-1]==f'PASS triangles {total} leaves {accepted}',
              'unfinished old record')
        visits+=total
        leaves+=accepted
    check((visits,leaves)==(13151928,11502346),'upstream totals')
    check(largest==Q(26950559920549541,8192000000000000),'upstream angular maximum')
    print('Upstream records',visits,'tests,',leaves,'leaves, max angular ratio',largest)
    return largest


def check_lines(h):
    # In cell coordinates b*y=a*x+c. Breakpoints in c are integers.
    # For given integer c, component intervals in x lie on a 1/abs(a) mesh.
    old=Q()
    incident=Q()
    for b in range(1,8):
        for a in range(-b,b+1):
            if gcd(a,b)!=1:
                continue
            H=b if (a+b)%2==0 else 2*b
            if a==0:
                rows=list(map(sum,h))
                old=max(old,Q(max(rows),K*SCALE*H))
                incident=max(incident,Q(max(rows[148:153]),K*SCALE*H))
                continue
            step=abs(a)
            lo=148*b-max(a*148,a*153)
            hi=153*b-min(a*148,a*153)
            peak=near=0
            for c in range(min(0,-K*a),K*b+max(0,-K*a)+1):
                total=0
                for u in range(K*step):
                    j=(a*(2*u+1)+2*c*step)//(2*b*step)
                    if 0<=j<K:
                        total+=h[u//step][j]
                peak=max(peak,total)
                if lo<=c<=hi:
                    near=max(near,total)
            old=max(old,Q(peak,K*SCALE*H*step))
            incident=max(incident,Q(near,K*SCALE*H*step))
    tail=Q(max(map(max,h)),8*SCALE)
    old=max(old,tail)
    incident=max(incident,tail)
    check(old==Q(5653451,4000000),'old short lines')
    # Every boost is at most 1, inside a square of side 5/K.
    line=G*max(old,incident+Q(5,K))
    check(line<=2-3*EPS,'new line capacity')
    print('Largest old line ratio',old,'box estimate',incident,'new bound',line)
    return line


def new_angle(h,record):
    rows=(HERE/'proof.dat').read_text('ascii').splitlines()
    scores=record.read_text('ascii').splitlines()
    check(len(scores)==int(rows[0])==len(rows)-1==2101,'number of postponed groups')
    seen=set()
    bump=maximum=total=0
    for line,score in zip(rows[1:],scores):
        i,j,b=map(int,line.split())
        x,y,v=map(int,score.split())
        check((i,j)==(x,y) and -48<=i<=j<72 and (i,j) not in seen,'group coordinates')
        check(0<=b<=SCALE and 0<=v<=26950500000000000,'boost or score')
        seen.add((i,j))
        bump+=(1+(i!=j))*b
        total+=1+(i!=j)
        maximum=max(maximum,v)
    check(total==4134 and bump==28815902,'postponed area and mass')
    C=G*(D**2*sum(map(sum,h))+bump)/(2*(K*D)**2*SCALE)
    check(C>TARGET,'new coefficient')
    print('Postponed tiles',total,'added height',bump,'maximum score',maximum)
    print('Mass coefficient',C,'approximately',float(C))
    return Q(maximum,N*10**12)


def main():
    parser=ArgumentParser()
    parser.add_argument('--upstream',type=Path,default=HERE/'upstream')
    parser.add_argument('--scores',type=Path,default=HERE/'scores.txt')
    args=parser.parse_args()
    check(PI_LO<16*atan_series(5,10)-4*atan_series(239,5),'Machin bound')
    h=old_input(args.upstream)
    check_lines(h)
    for name,j in [('old',old_angle(args.upstream)),('postponed',new_angle(h,args.scores))]:
        risk=Q(3,2)*j*(G/PI_LO)**2
        check(0<risk<=1-3*EPS,name+' risk bound')
        print(name,'risk bound',risk,'slack approximately',float(1-risk))
    print('PASS conditional on the geometric records and ordered-sweep theorem')


if __name__=='__main__':
    main()
