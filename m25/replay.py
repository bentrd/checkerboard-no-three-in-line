#!/usr/bin/env python3
"""Verify the stored M25 computation. Run with --full to repeat the complete search."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
import os
from pathlib import Path
import shlex
import subprocess as sp
import tempfile
import sys
import audit_inputs as audit
from frontier import check_frontier

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

def compile_solver(source, output, audit_all=False):
    flags=['-O3', '-std=c17']
    if source=='fast':
        flags.append('-DSCALAR') # replay does not require SIMD
    if audit_all:
        flags.append('-DNACHZAEHLEN')
    sp.run([*shlex.split(os.environ.get('CC','cc')), *flags, source+'.c', '-o', str(output)], check=True)

def execute(exe,p,row,split=None):
    cmd=[str(exe),str(p)]
    if split is not None: cmd += [str(split),'64','6']
    got=sp.run(cmd,input=row+'\n',text=True,stdout=sp.PIPE,check=True)
    lines=got.stdout.splitlines()
    assert len(lines)==1
    return lines[0]

def check_control(exe,p):
    ans=execute(exe,p,audit.positive(p)).split()
    assert ans[:3]==[str(p),'0','38'] and ans[4]=='1'
    pts={tuple(map(int,t.split(','))) for t in ans[6:44]}
    assert len(pts)==38 and all(max(abs(x),abs(y))<=12 and (x+y)%2==p for x,y in pts)
    for (a,b),(c,d),(e,f) in combinations(pts,3):
        assert (c-a)*(f-b)!=(d-b)*(e-a)
    print(f'{exe.name} | recovered a valid 38-point control on color {p} in {ans[5]} calls')

def check_records(rows,logs):
    # All parts must cover the same frontier. Match even the number of skipped subtrees.
    expect={(p,i,j) for p,i in rows for j in (range(64) if i==0 else [-1])}
    found={}
    for line in logs:
        f=line.split()
        p,i,n,b,hit,nodes=map(int,f[:6])
        assert n==39 and b==int(rows[p,i].split()[2]) and hit==0 and nodes>0
        if i==0:
            j=int(f[6].split('/')[0])
            assert f[6:]==[str(j)+'/64','at','6','of',str([6822,3929][p])]
        else:
            assert len(f)==6
            j=-1
        key=(p,i,j)
        assert key in expect and key not in found
        found[key]=line
    assert set(found)==expect
    for p in (0,1):
        print(f'Color {p} | {sum(k[0]==p for k in rows)} profiles, '
              f'{sum(int(line.split()[5]) for k,line in found.items() if k[0]==p):,} recorded visits')
    return found

def check_unsplit(rows,records):
    """The same 31 nonzero IDs and two extra, unsplit profile-zero traversals."""
    plain={}
    for line in Path('unsplit.txt').read_text().splitlines():
        p,i,n,b,hit,nodes=map(int,line.split())
        assert (p,i) in rows and (p,i,-1) not in plain
        assert n==39 and b==int(rows[p,i].split()[2]) and hit==0 and nodes>0
        if i!=0:
            assert line==records[p,i,-1]
        plain[p,i,-1]=line
    assert len(plain)==len(rows)
    total=sum(int(line.split()[5]) for line in plain.values())
    assert total==3102010159
    print(f'Unsplit record | {len(plain)} cases, {total:,} recorded visits')
    return plain

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='replay every search tree')
    parser.add_argument('--unsplit',action='store_true',help='use search.c only and replay each ID in one traversal')
    parser.add_argument('--jobs',type=int,default=1,help='parallel worker processes')
    parser.add_argument('--audit',action='store_true',help='recount the state and compute branching independently at every visited node (slow)')
    args=parser.parse_args()
    sp.run([sys.executable,'-B','verify.py'],check=True)
    for p in (0,1):
        audit.check_color(p)
        check_frontier(p)
    rows={(p,int(l.split()[0])):l for p in (0,1) for l in Path(f'input{p}.txt').read_text().splitlines()}
    records=check_records(rows,Path('results.txt').read_text().splitlines())
    plain=check_unsplit(rows,records)
    if args.unsplit:records=plain
    with tempfile.TemporaryDirectory() as d:
        for alg in (('search',) if args.unsplit else ('search','fast')):
            exe=Path(d)/alg
            compile_solver(alg,exe,args.audit)
            for p in (0,1): check_control(exe,p)
        def run(key):
            p,i,j=key
            alg='search' if j<0 else 'fast'
            ans=execute(Path(d)/alg,p,rows[p,i],None if j<0 else j)
            assert ans==records[key],(key,ans,records[key])
            return ans
        work=sorted(records,key=lambda k:-int(records[k].split()[5])) if args.full else [(0,30,-1),(1,11,-1),(1,38,-1)]
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for n,line in enumerate(pool.map(run,work),start=1):
                print(f'[{n}/{len(work)}] reproduced {line}',flush=True)
        if args.full:
            print('Full replay passed. Both colors have maximum 38.')
        else:
            print('Quick checks passed. Only three of the search trees were replayed. Use --full for the proof.')
if __name__=='__main__':main()
