"""Enumerate the cases with at least twelve singly occupied diagonals."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import gzip
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from replay import compile_cpp

def run():
    parser=ArgumentParser()
    parser.add_argument('--fast',action='store_true',help='Use AVX-512BW and AVX-512DQ')
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--smoke',action='store_true',help='Only run the two smallest profiles')
    args=parser.parse_args()
    assert 1<=args.workers<=128
    data=subprocess.check_output([sys.executable,str(root/'sieve28/check.py'),'--emit'],text=True)
    jobs={}
    for i,line in enumerate(data.splitlines()):
        r,*w=map(int,line.split())
        assert len(w)==55
        if w.count(1)>=12:
            jobs[i]=w
    assert sorted(jobs)==[25290,25442,33128,58580]
    expected={int(r.split()[0]):list(map(int,r.split()[1:]))
              for r in (root/'sieve28/records.txt').read_text().splitlines()}
    assert set(expected)==set(jobs)
    with tempfile.TemporaryDirectory() as tmp:
        flags=['-DVECTORIZED','-march=native'] if args.fast else []
        exe=compile_cpp(tmp,'sieve28/branch',flags)
        for i in [33128,58580,25442,25290]:
            if args.smoke and i in (25442,25290):
                continue
            tree=gzip.decompress((root/'sieve28'/f'profile{i}.txt.gz').read_bytes())
            text=(' '.join(map(str,[i,*jobs[i]]))+'\n').encode()+tree
            depth=5 if i==25290 else 3
            def check(j):
                z=subprocess.check_output([exe,str(depth),str(j),str(args.workers)],input=text)
                tag,rays,subtrees,nodes,prefix=map(int,z.split())
                assert tag==i and rays==len(tree.splitlines())
                assert nodes>=prefix>=rays>=subtrees
                return rays,subtrees,prefix,nodes-prefix
            with ThreadPoolExecutor(args.workers) as pool:
                results=list(pool.map(check,range(args.workers)))
            rays,subtrees,prefix=results[0][:3]
            assert all(row[:3]==results[0][:3] for row in results)
            total=prefix+sum(row[3] for row in results)
            assert [rays,subtrees,prefix,total]==expected[i]
            print(i,rays,subtrees,prefix,total,flush=True)
    if not args.smoke:
        print('No 43-point placement with at least twelve singly occupied diagonals.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
