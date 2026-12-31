"""Exhaust 22-site placements avoiding selected pairs on 73 lines."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import gcd
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
BASE = next(p for p in (HERE.parent, *(p/'checkerboard-lower' for p in HERE.parents))
            if (p/'prices.py').is_file())
P = runpy.run_path(str(BASE/'prices.py'))
A, U, V = P['AXIS'], P['SUM'], P['DIF']
T = U + V + A + A
M = [int(abs(2*i-27)<=20) for i in range(28)]
M += [int(abs(2*i-26)<=20) for i in range(27)]
M += [int(i<8 or i>=20) for i in range(28)]*2
cap = [2-k for k in M]
points = [(x,y) for x in range(28) for y in range(x%2,28,2)]
inc = [((x+y)//2,41+(x-y)//2,55+x,83+y) for x,y in points]
fee = [sum(T[i] for i in r)-694 for r in inc]
budget = sum(max(0,t)*c for t,c in zip(T,cap))-694*22


def geometry():
    line = [0]*111
    for i, labels in enumerate(inc):
        for j in labels:
            line[j] |= 1<<i
    cheap = [sum(1<<j for j,t in enumerate(fee) if t<=b) for b in range(budget+1)]
    secant = []
    for i,(x,y) in enumerate(points):
        key = []
        groups = defaultdict(int)
        for j,(u,v) in enumerate(points):
            a,b = u-x,v-y
            d = gcd(a,b) or 1
            if a<0 or a==0 and b<0:
                d = -d
            key.append((a//d,b//d))
            groups[key[-1]] |= 1<<j
        secant.append([groups[k] for k in key])
    return line,cheap,secant


def profiles():
    def gen(prices,caps):
        return [(v,row) for v,row in P['words'](prices,caps,22,budget)
                if row<=row[::-1]]
    su = gen(U,cap[:28])
    sv = gen(V,cap[28:55])
    return [(budget-a-b,u,v) for a,u in su for b,v in sv if a+b<=budget]


@lru_cache(None)
def axial(total,budget_left):
    order = sorted(range(28),key=lambda j:-abs(2*j-27))
    left = [0]*29
    for i in range(27,-1,-1):
        left[i] = left[i+1]+cap[55+order[i]]
    table = defaultdict(list)
    row = [0]*28

    def visit(i,k,s,z,odd,cost):
        if k<0 or k>left[i] or cost>budget_left:
            return
        if i==28:
            if s==0:
                table[z,odd].append((cost,row.copy()))
            return
        j = order[i]
        t = 2*j-27
        if abs(s)>k*abs(t):
            return
        r = cap[55+j]
        for a in range(r+1):
            row[j] = a
            visit(i+1,k-a,s-a*t,z+a*t*t,odd+a*(j%2),cost+(r-a)*A[j])

    visit(0,22,total,0,0,0)
    return table


def complete(balance,u,v):
    s = [2*i-27 for i,d in enumerate(u) for _ in range(d)]
    h = [2*i-26 for i,d in enumerate(v) for _ in range(d)]
    target = 2*sum(j*j for j in s+h)
    cols = axial(sum(s)+sum(h),balance)
    rows = axial(sum(s)-sum(h),balance)
    for (z,k),left in cols.items():
        right = rows.get((target-z,k),())
        for a,x in left:
            for b,y in right:
                if a+b<=balance:
                    yield balance-a-b,u+v+x+y


def verify_upper():
    assert min(fee)>=0 and budget==258 and sum(M)==73
    line,cheap,secant = geometry()
    visits = 0

    def search(pool,need,credit,path):
        nonlocal visits
        visits += 1
        if len(path)==22:
            raise RuntimeError([points[i] for i in path])
        pool &= cheap[credit]
        best = 1000
        for h,k in enumerate(need):
            if k:
                opts = pool & line[h]
                n = opts.bit_count()
                if n<k:
                    return
                if 2*n-3*k<best:
                    best,branch,ways = 2*n-3*k,opts,n-k+1
        for _ in range(ways):
            bit = branch & -branch
            i = bit.bit_length()-1
            branch ^= bit
            pool ^= bit
            banned = 0
            for h in inc[i]:
                need[h] -= 1
                if not need[h]:
                    banned |= line[h]
            for j in path:
                banned |= secant[i][j]
            search(pool & ~banned,need,credit-fee[i],path+(i,))
            for h in inc[i]:
                need[h] += 1

    diag = profiles()
    counts = 0
    for b,u,v in diag:
        for credit,need in complete(b,u,v):
            pool = (1<<392)-1
            for h,k in enumerate(need):
                if not k:
                    pool &= ~line[h]
            counts += 1
            search(pool,need,credit,())
    print('Diagonal profiles, complete margins, search calls',len(diag),counts,visits)
    assert (len(diag),counts,visits)==(23,1129,55735)


def lower():
    # A test family has to meet every one of these sets of repeated lines.
    tests = []
    for row in (HERE/'witnesses.txt').read_text().splitlines():
        board = list(map(int,row.split()))
        assert len(board)==len(set(board))==22 and 0<=min(board)<=max(board)<392
        for (x,y),(a,b),(c,d) in combinations((points[j] for j in board),3):
            assert (x-a)*(y-d)!=(y-b)*(x-c)
        n = [0]*111
        for j in board:
            for h in inc[j]:
                n[h] += 1
        attack = frozenset(h for h,k in enumerate(n) if k==2)
        assert attack and any(M[h] for h in attack)
        tests.append(attack)

    forced = {next(iter(e)) for e in tests if len(e)==1}
    edges = [e for e in tests if not e & forced]

    def covers(todo,selected,forbid):
        if not todo:
            yield selected
            return
        used = set()
        lower = len(selected)
        for e in todo:
            options = e-forbid
            if not options:
                return
            if not options & used:
                used.update(options)
                lower += 1
                if lower>73:
                    return
        pivot = min(todo,key=lambda e:len(e-forbid))
        for i in sorted(pivot-forbid):
            yield from covers([e for e in todo if i not in e],selected|{i},forbid)
            forbid = forbid|{i}

    result = list(covers(edges,forced,set()))
    assert result and min(map(len,result))==73
    common = set.intersection(*result)
    print('Witnesses, forced singletons, covers, common lines',
          len(tests),len(forced),len(result),len(common))
    assert len(forced)==57
    assert {h for h in range(55) if M[h]}<=common
    assert {55+j+i for j in (0,28) for i in (*range(6),*range(22,28))}<=common
    return result


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    verify_upper()
    lower()
