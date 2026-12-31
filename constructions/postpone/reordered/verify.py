"""Audit the reordered profile, with optional complete replay of the tile enclosures."""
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
            '-fno-sanitize-recover=all',*mode,str(parent/'signed'/'refine.cpp'),'-o',str(exe)],check=True)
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


def audit(paths,spotcheck=False):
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
    old=[tuple(map(int,line.split())) for line in
         (parent/'signed'/'profile.dat').read_text().splitlines()[1:]]
    check(sorted(g[:2] for g in groups)==sorted(g[:2] for g in old),'same tiles')
    check([g[:2] for g in groups]!=[g[:2] for g in old],'different order')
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
    check(sum(z<0 for i,j,z in groups)==489,'number of reduced groups')
    check(min(z for i,j,z in groups)==-26343,'minimum increment')
    check(max(z for i,j,z in groups)==41180,'maximum increment')
    check(min(h[150+i//24][150+j//24]+z for i,j,z in groups)==1458,'minimum density')
    check(corners<=1177000000,'corner sum')
    check(area==4134 and boost==40705691,'area or mass')
    c=original.G*(24**2*sum(map(sum,h))+boost)/(2*M*M*S)
    check(c>Q('1.148121'),'mass coefficient')
    print('Coefficient',c,float(c),'corner sum bound',corners,flush=True)
    active=set(range(len(groups)))
    for title,bins in [('coarse',8192),('fine',32768)]:
        result=scores(title,bins,groups,active,paths)
        active={i for i,v in result.items() if v>LIMIT}
        print(title,'groups',len(result),'remaining',len(active),flush=True)
    check(not active,'unresolved group')
    atan=original.atan_series
    pi=original.PI_LO
    check(pi<16*atan(5,10)-4*atan(239,5),'Machin bound')
    check(Q(3,2)*LIMIT*(original.G/pi)**2 < 1-3*original.EPS,'risk')
    if spotcheck:
        import spot
        records=[tuple(map(int,row.split())) for row in (HERE/'coarse.txt').read_text().splitlines()]
        for idx in (1,190):
            check(records[idx-1][2]<=spot.CUTOFF,'coarse target')
            check(spot.replay(h,groups,idx)==records[idx-1],'independent score check')
    print('PASS conditional on the original angular records and the sweep theorem')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--parent',type=Path,default=HERE.parent)
    parser.add_argument('--upstream',type=Path)
    parser.add_argument('--spot',action='store_true')
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    parent=args.parent.resolve()
    up=(args.upstream or parent/'upstream').resolve()
    with tempfile.TemporaryDirectory() as work:
        audit((parent,up,Path(work) if args.replay else None),args.spot)
