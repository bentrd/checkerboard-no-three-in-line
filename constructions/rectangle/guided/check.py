"""Additional 27 by 28 exclusions. Local IDs differ from square IDs."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
import tempfile
from math import comb

here = Path(__file__).resolve().parent
parent = here.parent
sys.path.insert(0,str(parent))
from replay import prices, generate, rows


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--inputs-only', action='store_true')
    mode.add_argument('--case', type=int)
    args = parser.parse_args()
    profiles,_ = generate(list(prices()))
    original = rows(parent/'records.txt')
    prior = {row[0] for row in original}
    assert len(prior)==len(original)==44
    data = {}
    for i,calls,depth,extra,mode in rows(here/'cases.txt'):
        assert 0<=i<64 and i not in prior and i not in data and calls>0
        src = here/f'{i}.txt'
        head,*vectors = rows(src)
        assert head==(i,*profiles[i][1:])
        assert len(vectors)==16
        for p in vectors:
            assert len(p)==111 and max(map(abs,p))<=2000000 and min(p[55:])>=0
            assert all(p[(x+y)//2]+p[41+(x-y)//2]+p[55+x]+p[83+y]>=0
                       for x in range(28) for y in range(x%2,28,2))
        data[i] = calls, list(map(str,[depth,extra,mode])), src.read_bytes()
    assert data
    left = sorted(set(range(64))-prior-set(data))
    print('Remaining rectangle IDs',left,flush=True)
    offsets = set()
    baseline = tuple([0]*3+[2]*21+[1,0,0])
    assert len(baseline) == 27 and sum(baseline) == 43
    assert left == [] and len(data) == 20 and 63 in data
    outside = 0
    for i in [63]:
        t = profiles[i]
        u, v = tuple(t[1:28]), tuple(t[29:][::-1])
        assert u == v == baseline
        assert sum((j-13)*k for j,k in enumerate(u)) == 11
        assert tuple(u[13-j]+u[13+j]+v[13-j]+v[13+j] for j in (8,9,10,11)) == (8,8,8,2)
        choices = [x for x in range(-10,11) if abs(x-11)<=13 and -13 <= x+11 <= 14]
        assert choices == list(range(-2,4))
        outside = comb(len(choices)+1,2)
        a,b = (sum((2*j-26)*k for j,k in enumerate(w)) for w in (u,v))
        dx,dy = a-b,a+b-43
        assert (dx,dy) == (0,1)
        offsets.add((abs(dx),abs(dy)))
    print('Final excluded case, absolute centroid offsets times 86', sorted(offsets), flush=True)
    print('Final excluded case, exterior choices at most',outside,flush=True)
    if args.inputs_only:
        print('Inputs checked. Searches skipped.')
        return
    if args.case is not None and args.case not in data:
        parser.error('Choose an ID from cases.txt')
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'check'
        subprocess.run(['g++','-O3','-march=native','-std=c++17','-DNARROW',
                        parent.parent/'guided28'/'exact.cpp','-o',exe],check=True)
        for i,(n,options,src) in data.items():
            if args.case is not None and args.case!=i:
                continue
            result = subprocess.run([exe,*options],input=src,stdout=subprocess.PIPE)
            sys.stdout.buffer.write(result.stdout)
            sys.stdout.buffer.flush()
            result.check_returncode()
            assert result.stdout == f'{i} {n}\n'.encode()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
