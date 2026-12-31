"""Test third-line vacancies given two singly occupied edges on side 28."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import argparse
import gzip
import subprocess
import tempfile
import priced

here=Path(__file__).resolve().parent

def cases():
    v,prices=priced.v,priced.prices
    prices.verify()
    # Two missing edge slots, one missing third-line slot.
    assert 2*prices.AXIS[0]+prices.AXIS[2]==640
    d=v.diagonals()
    w=[list(prices.words(a,[2]*len(a),43,122))
       for a in [prices.SUM,prices.DIF]]
    p={(i+j,tuple(a+b)) for (i,a),(j,b) in product(*w) if i+j<=122}
    assert p=={(68,tuple(d[:28][::a]+d[28:][::b])) for a,b in product([1,-1],repeat=2)}
    slots=defaultdict(list)
    for x,y in priced.completions((0,0,2)):
        def gap(i):
            return ((x,y)[i//28]>>((i%28)*2))&3
        out=[i for i in [0,27,28,55] if gap(i)]
        if len(out)==2:
            third=[i for i in [2,25,30,53] if gap(i)]
            assert len(third)==1
            slots[tuple(out+third)].append((x,y))
    assert len(slots)==16 and sum(map(len,slots.values()))==30970
    return d,sorted(slots.items())

def run():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs-only',action='store_true')
    ap.add_argument('--scalar',action='store_true')
    ap.add_argument('--case',type=int)
    args=ap.parse_args()
    d,groups=cases()
    rows=(here/'third.txt').read_text().splitlines()
    record={int(row.split()[0]):row for row in rows}
    assert len(rows)==len(groups)==16 and set(record)==set(range(16))
    for i,(k,l) in enumerate(groups):
        idx,total,passed,applied,visits=map(int,record[i].split())
        assert idx==i and total==len(l)==len(set(l))
        assert 0<=applied<=passed<=total and visits>=applied
    totals=[sum(int(r.split()[k]) for r in rows) for k in range(1,5)]
    assert totals==[30970,14685,14685,8912533564]
    print('Third-line calculation, recorded all 16 groups')
    print('Margins, survivors, trees, visits',*totals)
    if args.inputs_only:return
    folder=here.parent/'alternative28'
    with tempfile.TemporaryDirectory() as work:
        tmp=Path(work)
        (tmp/'allprices').write_bytes(gzip.decompress((folder/'allprices.gz').read_bytes()))
        exe=tmp/'test'
        options=[] if args.scalar else ['-march=native','-DVECTORIZED']
        subprocess.run(['g++','-std=c++17','-O3',*options,'-I',folder,
                        here/'test.cpp','-o',exe],check=True)
        for i in sorted(record) if args.case is None else [args.case]:
            assert i in record
            k,l=groups[i]
            z=' '.join(map(str,d))+'\n%d %d\n'%(i,len(l))+''.join('%d %d\n'%v for v in l)
            p=subprocess.check_output([exe],cwd=tmp,input=z,text=True)
            assert p.strip()==record[i]
            print('Checked',i,k,p.strip(),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    run()
