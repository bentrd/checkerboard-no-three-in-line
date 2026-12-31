"""Verify examples of 45 sites with several possible numbers of opposite pairs."""
from itertools import combinations
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
folder = Path(__file__).resolve().parent


def opposite(p):
    x,y = p
    return (29-x,29-y)


def det(p,q,r):
    x,y = p
    a,b = q
    u,v = r
    return (x-a)*(v-b)-(y-b)*(u-a)


def read(e,label):
    count = 20 if label == "20b" else label
    d = json.loads((folder/f"30_{e}_45_{label}.json").read_text())
    assert (d['side'],d['colour'],d['size'],d['origin']) == (30,e,45,0)
    P = set(map(tuple,d['points']))
    assert len(P) == len(d['points']) == 45
    assert all(type(x) is int and type(y) is int and
               0 <= x < 30 and 0 <= y < 30 and (x+y)%2 == e for x,y in P)
    D = [det(*T) for T in combinations(P,3)]
    assert len(D) == 14190 and not any(d == 0 for d in D)
    assert sum(opposite(p) in P for p in P) == 2*count
    return P


def verify_core(P,singles):
    S = {p for p in P if opposite(p) in P}
    T = P-S
    assert T == singles
    free = {(x,y) for x in range(30) for y in range(x%2,30,2)
            if (x,y) not in S and all(det((x,y),p,q) for p,q in combinations(S,2))}
    assert free == T | set(map(opposite,T))
    def extensions(k):
        # Only triples containing at least two additions are left to test.
        return {frozenset(A) for A in combinations(free,k)
                if all(det(p,q,r) for p,q in combinations(A,2) for r in S)
                and all(det(*B) for B in combinations(A,3))}
    k = len(T)
    assert extensions(k) == {frozenset(T),frozenset(map(opposite,T))}
    assert not extensions(k+1)
    print(f"{len(S)}-site core with {len(free)} additions, two legal {k}-sets and no legal {k+1}-set.")


def main():
    signatures = set()
    for label in (15,20,21,"20b"):
        P = read(0,label)
        assert read(1,label) == {(29-x,y) for x,y in P}
        signatures.add(tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(P,2))))
        if label == 21:
            verify_core(P, {(4,2),(10,12),(25,11)})
        elif label == 20:
            verify_core(P, {(2,6),(6,18),(12,8),(23,15),(27,7)})
        elif label == "20b":
            verify_core(P, {(2,24),(8,26),(21,7),(25,7),(27,3)})
    assert len(signatures) == 4
    print("Verified four mutually noncongruent examples per color, each of size 45.")


if __name__ == "__main__":
    main()
