"""Reproduce the symmetric 30-by-30 result. Python 3.10+ and the standard library."""
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path
import json
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SOURCES = {'half': 'exact30', 'odd': 'odd30', 'even': 'ref30', 'fixed': 'r45'}
TOTALS = {
    'half': (422, 774736352), 'odd': (78, 10164485),
    'even': (2453, 85009851), 'fixed': (1221, 87310986),
}
D = 178
A = [65, 54, 44, 35, 27, 20, 14, 9, 5, 2, 0, 0, 0, 0, 0]
P = [-60, -38, -18, 0, 16, 30, 42, 52, 60, 69, 79, 87, 93, 97, 99]
Q = [-40, -19, 0, 17, 32, 45, 56, 65, 74, 83, 92, 99, 104, 107, 108]


def check_witness():
    w = json.loads((ROOT / 'witness.json').read_text())
    points = set(map(tuple, w['points']))
    assert len(points) == len(w['points']) == w['size'] == 44
    assert w['side'] == 30 and w['colour'] == w['origin'] == 0
    assert all(0 <= x < 30 and 0 <= y < 30 and (x+y)%2 == 0 for x,y in points)
    assert all((29-x,29-y) in points for x,y in points)
    tests = [abs((u-x)*(b-y) - (a-x)*(v-y))
             for (x,y),(u,v),(a,b) in combinations(points,3)]
    assert len(tests) == 13244 and min(tests) == 2


def check_prices():
    for x in range(30):
        for y in range(30):
            # Labels above the halfway point reflect to labels below it.
            r = min(x,29-x)
            s = min(y,29-y)
            i = min(x+y,58-x-y)//2
            j = 14-abs(x-y)//2
            a,b = (P,Q) if (x+y)%2==0 else (Q,P)
            assert A[r]+A[s]+a[i]+b[j] >= D
    # In either color the 30 sum/difference slots of one parity and 29 of
    # the other have these prices with each label reflected about the center.
    total = 8*sum(A) + 4*sum(max(w,0) for w in P+Q) - 2*Q[-1]
    assert total-46*D == 220
    assert total-45*D == 398


def rows(prices, cap, target, budget):
    """Generate exact counts. Deduct each level's lower bound on its vacancy charge."""
    if target < 0 or budget < 0 or target > sum(cap):
        return
    if not prices:
        yield budget, ()
        return
    w, h = prices[0], cap[0]
    for k in range(h+1):
        loss = h*max(0,w)-k*w
        for slack, suffix in rows(prices[1:], cap[1:], target-k, budget-loss):
            yield slack, (k,)+suffix


def profiles():
    p = [(110-b, v) for b,v in rows(P,[2]*15,23,110)]
    q = [(110-b, v) for b,v in rows(Q,[2]*14+[1],23,110)]
    header = (D,*P,*Q,*A)
    yield 'half', sorted(((110-x-y,*header,*u,*v) for x,u in p for y,v in q
                          if x+y <= 110), reverse=True)
    yield 'odd', [(110-b,*v) for b,v in sorted(p)]
    # One diagonal point s consumes both one slot on its sum diagonal
    # and one of the two central difference-diagonal slots. Its sum
    # diagonal can hold no reflected pair, so pay for the unused slot now.
    def fixed_cost(s):
        i = min(s,29-s)
        return 2*A[i] + 2*max(0,P[i]) + Q[-1] - D
    even = []
    for r,s in [(-1,-1), *combinations(range(30),2)]:
        if r+s > 29:
            continue
        if r < 0:
            limit, target = 220-2*Q[-1], 23
        else:
            limit, target = 220-fixed_cost(r)-fixed_cost(s), 22
        assert limit%2 == 0
        even.extend((b,r,s,*v) for b,v in rows(Q[:-1],[2]*14,target,limit//2))
    yield 'even', sorted(even, reverse=True)
    fixed = []
    for r in range(15):
        limit = 398-Q[-1]-fixed_cost(r)
        assert limit%2 == 0
        fixed.extend((b,r,-1,*v) for b,v in rows(Q[:-1],[2]*14,22,limit//2))
    yield 'fixed', sorted(fixed, reverse=True)


def format_rows(data):
    return ''.join(' '.join(map(str,row))+'\n' for row in data)


def audit(name, data):
    raw = (ROOT / 'records' / (name+'.txt')).read_text().splitlines()
    assert len(raw) == len(data) == len(set(data)) == TOTALS[name][0]
    answer = []
    total = 0
    for i,(line,row) in enumerate(zip(raw,data),1):
        j,b,k,cumulative,hits,_ = line.split()
        assert int(j) == i and int(b) == row[0] and int(k) > 0 and int(hits)==0
        total += int(k)
        assert int(cumulative) == total
        answer.append(int(k))
    assert total == TOTALS[name][1]
    return answer


def replay(name, data, counts, folder, smoke):
    exe = folder / name
    cmd = [os.environ.get('CXX','g++'), '-O3', '-std=c++17', '-march=native',
           str(ROOT / 'raw' / (SOURCES[name]+'.cpp')), '-o', str(exe)]
    subprocess.run(cmd, check=True)
    start, end = (len(data), len(data)) if smoke else (1, len(data))
    r = subprocess.run([str(exe), str(start), str(end)], input=format_rows(data),
                       text=True, capture_output=True, check=True)
    if r.stdout:
        raise RuntimeError(r.stdout)
    got = r.stderr.splitlines()
    assert len(got)==end-start+1
    total=0
    for i,line in enumerate(got,start):
        j,b,k,cumulative,hits,_ = line.split()
        assert int(j)==i and int(b)==data[i-1][0] and int(hits)==0
        total+=int(k)
        assert int(k)==counts[i-1] and int(cumulative)==total
    print(name, 'replayed', len(got), 'profiles and', total, 'calls', flush=True)


def main():
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    p = ArgumentParser()
    p.add_argument('--case',choices=SOURCES)
    p.add_argument('--smoke',action='store_true',help='compile and replay only the last profile per case')
    p.add_argument('--full',action='store_true',help='compile and replay every selected profile')
    p.add_argument('--write',type=Path,help='write the exact solver inputs to this directory')
    args=p.parse_args()
    check_witness()
    check_prices()
    print('Witness, all 13,244 triple determinants, and line prices checked.')
    with tempfile.TemporaryDirectory() as folder:
        for name,data in profiles():
            if args.case and args.case!=name:
                continue
            calls=audit(name,data)
            print(name, 'ledger checked for',len(data),'profiles and',sum(calls),'calls',flush=True)
            if args.write:
                args.write.mkdir(parents=True,exist_ok=True)
                (args.write / (name+'.in')).write_text(format_rows(data))
            if args.full or args.smoke:
                replay(name,data,calls,Path(folder),not args.full)
    if not args.full:
        print('A complete exclusion requires the full searches.')

if __name__=='__main__':
    main()
