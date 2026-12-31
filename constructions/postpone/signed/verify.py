"""Audit the raised profile, with optional complete replay of the tile enclosures."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent
M=3840
S=100000
LIMIT=Q(26950559920549541,8192*10**12)


def check(valid,why):
    if not valid:
        raise ValueError(why)


def scores(title,bins,groups,active,paths):
    parent,up,temp=paths
    if temp is not None:
        exe=temp/title
        mode=[] if title=='coarse' else ['-D'+title.upper()]
        subprocess.run(['g++','-std=c++20','-O3','-fsanitize=signed-integer-overflow',
            '-fno-sanitize-recover=all',*mode,str(HERE/'refine.cpp'),'-o',str(exe)],check=True)
        mask=temp/'mask'
        mask.write_text(''.join(f'{int(i in active)}\n' for i in range(len(groups))))
        replay=subprocess.run([str(exe),str(up/'m160.dat'),str(HERE/'profile.dat'),
                               str(mask)],check=True,capture_output=True)
        check(replay.stdout==(HERE/(title+'.txt')).read_bytes(),title+' replay')
        check(replay.stderr==(HERE/(title+'.bins')).read_bytes(),title+' box counts')
    values=(HERE/(title+'.txt')).read_text().splitlines()
    check(len(values)==len(active),title+' count')
    result={}
    for i,line in zip(sorted(active),values):
        x,y,v=map(int,line.split())
        check((x,y)==groups[i][:2] and v>=0,title+' data')
        result[i]=Q(v,bins*10**12)
    return result


def audit(paths):
    parent,up,_=paths
    sys.path.insert(0,str(parent))
    import audit as original
    h=original.old_input(up)
    original.check_lines(h)
    check(original.old_angle(up)==LIMIT,'original angle limit')
    lines=(HERE/'profile.dat').read_text().splitlines()
    groups=[tuple(map(int,l.split())) for l in lines[1:]]
    check(len(groups)==int(lines[0])==2101,'group count')
    check(len({(x,y) for x,y,_ in groups})==len(groups),'group uniqueness')
    area=boost=0
    corners=0
    for i,j,z in groups:
        check(-48<=i<=j<72 and -h[150+i//24][150+j//24]<=z<=S,'tile range')
        mult=1+(i!=j)
        area+=mult
        boost+=mult*z
        corners+=4*mult*max(abs(z),h[150+i//24][150+j//24])
    p=[row+[0] for row in h]+[[0]*161]
    base=sum(abs(p[i][j]+p[i-1][j-1]-p[i-1][j]-p[i][j-1])
                 for i in range(161) for j in range(161))
    check(base<=133000000,"base corner sum")
    corners+=base
    check(sum(z<0 for i,j,z in groups)==300,'number of reduced groups')
    check(min(z for i,j,z in groups)==-7300,'minimum increment')
    check(max(z for i,j,z in groups)==24259,'maximum increment')
    check(min(h[150+i//24][150+j//24]+z for i,j,z in groups)==5700,'minimum density')
    check(corners<=1154000000,'corner sum')
    check(area==4134 and boost==36459466,'area or mass')
    c=original.G*(24**2*sum(map(sum,h))+boost)/(2*M*M*S)
    check(c>Q('1.148119'),'mass coefficient')
    print('Coefficient',c,float(c),'corner sum bound',corners,flush=True)
    active=set(range(len(groups)))
    for title,bins in [('coarse',8192),('fine',32768),('final',65536)]:
        result=scores(title,bins,groups,active,paths)
        active={i for i,v in result.items() if v>LIMIT}
        print(title,'groups',len(result),'remaining',len(active),flush=True)
    check(not active,'unresolved group')
    atan=original.atan_series
    pi=original.PI_LO
    check(pi<16*atan(5,10)-4*atan(239,5),'Machin bound')
    check(Q(3,2)*LIMIT*(original.G/pi)**2 < 1-3*original.EPS,'risk')
    print('PASS conditional on the original angular records and the sweep theorem')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--parent',type=Path,default=HERE.parent)
    parser.add_argument('--upstream',type=Path)
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    parent=args.parent.resolve()
    up=(args.upstream or parent/'upstream').resolve()
    with tempfile.TemporaryDirectory() as work:
        audit((parent,up,Path(work) if args.replay else None))
