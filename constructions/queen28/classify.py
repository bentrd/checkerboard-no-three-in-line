"""Recheck all candidate families of the minimum cardinality."""
import subprocess
import tempfile
from pathlib import Path
from check import HERE,P,T,U,V,lower

def images(lines):
    for flip in range(2):
        for turn in range(2):
            def image(i):
                if i<28:
                    return 27-i if turn else i
                if i<55:
                    return 82-i if turn!=flip else i
                x,j = divmod(i-55,28)
                return 55+28*(x^flip)+(27-j if turn else j)
            yield frozenset(image(i) for i in lines)

def data(lines):
    cap = [1 if i in lines else 2 for i in range(111)]
    budget = sum(max(0,t)*c for t,c in zip(T,cap))-694*22
    assert 0<=budget<1200
    su = list(P['words'](U,cap[:28],22,budget))
    sv = list(P['words'](V,cap[28:55],22,budget))
    profiles = [[budget-a-b,*x,*y] for a,x in su for b,y in sv if a+b<=budget]
    rows = [T,cap]+sorted(profiles,reverse=True)
    return ''.join(' '.join(map(str,row))+'\n' for row in rows).encode()

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    sets = {frozenset(c) for c in lower()}
    assert all(v in sets for s in sets for v in images(s))
    reps = sorted({min(tuple(sorted(v)) for v in images(s)) for s in sets})
    assert len(sets)==19 and len(reps)==7
    expected = [tuple(map(int,row.split())) for row in
                (HERE/'records.txt').read_text().splitlines()]
    assert len(expected)==len(reps)
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'search'
        subprocess.run(['g++','-std=c++17','-O3','-march=native',HERE/'search.cpp','-o',exe],check=True)
        for k,r in enumerate(reps):
            test = subprocess.run([exe],input=data(r),stdout=subprocess.PIPE)
            if test.returncode:
                print(test.stdout.decode().splitlines()[-1],flush=True)
                test.check_returncode()
            rows = test.stdout.decode().splitlines()
            result = (k,len(set(images(r))),len(rows),
                      sum(int(t.split()[2]) for t in rows),
                      sum(int(t.split()[3]) for t in rows))
            print(*result,flush=True)
            assert result==expected[k]
