"""Rebuild profiles and check the integer prices before searching."""
from profiles import build

for p in (0, 1):
    I, C, t, a, d, P = build(p)
    with open(f'profiles{p}.txt', 'w') as f:
        print(len(I), d, len(P), file=f)
        print(*(a(i) for i in range(-12, 13)), file=f)
        print(*(t[i] for i in I), file=f)
        for i, (b, m, n) in enumerate(P):
            print(i, b, m, n, file=f)
    with open(f'weights{p}.txt') as f:
        for i, (_, m, n) in enumerate(P):
            j, cap, *w = map(int, next(f).split())
            assert i == j and len(w) == 50 + 2*len(I)
            assert all(-1000000 <= k <= 1000000 for k in w)
            assert min(w[:50]) >= 0
            counts = [2]*50 + list(map(int, m+n))
            assert 0 <= cap < 25000 and cap == sum(v*f for v, f in zip(w, counts))
            for x, y in C:
                lines = [x+12, y+37, 50+I.index(x+y), 50+len(I)+I.index(x-y)]
                if all(counts[l] for l in lines):
                    assert sum(w[l] for l in lines) >= 0
        assert not f.read().strip()
    print(f'Parity {p} passed all {len(P)} integer price checks.')
