"""Check the ordinary-grid transfers using only integer arithmetic."""
from pathlib import Path
from math import gcd
from collections import Counter
import sys
import hashlib

BASE = Path(__file__).resolve().parent
DIGEST = '8629c5a2385097cffe2b84cbafa47fc67c190fd8de448d6a938ef78401667d75'
ALPHABET = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.'

def directed(p):
    for i,(a,b) in enumerate(p):
        seen=set()
        for x,y in p[:i]:
            u,v=x-a,y-b
            g=gcd(u,v)
            if u<0 or (u==0 and v<0):
                g=-g
            assert g
            d=(u//g,v//g)
            assert d not in seen
            seen.add(d)

def records():
    for line in (BASE/'witnesses.txt').read_text().splitlines():
        m,e,c,n,r,x0,y0,h,*w=map(int,line.split())
        yield m,e,c,n,r,x0,y0,h,[divmod(i,m) for i in w]

def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    if len(sys.argv)>1:
        data=Path(sys.argv[1]).read_bytes()
        assert hashlib.sha256(data).hexdigest()==DIGEST
        catalog=data.decode('ascii').splitlines()
    else:
        catalog=None
    sizes=set()
    rows=set()
    hist=Counter()
    for m,e,c,n,r,x0,y0,h,p in records():
        assert (m,e) not in sizes and len(p)==len(set(p))==c
        assert all(0<=x<m and 0<=y<m and (x+y)%2==e for x,y in p)
        directed(p)
        if catalog:
            word=catalog[r-1]
            assert len(word)==2*n+1
            q=[(i//2,ALPHABET.index(t))for i,t in enumerate(word[1:])]
            assert Counter(b for a,b in q)=={j:2 for j in range(n)}
            directed(q)
            z=[(a+b-x0,a-b-y0)for a,b in q]
            z=[(x,m-1-y if h else y)for x,y in z if 0<=x<m and 0<=y<m]
            assert set(p)==set(z)
        sizes.add((m,e))
        rows.add(r)
        hist[c]+=1
    print(len(sizes),"verified placements on",len({m for m,e in sizes}),"sides from",len(rows),"ordinary sources.")
    print("Largest placement",max(hist))
    if catalog:
        print("Source identities and ordinary configurations checked.")
if __name__=='__main__':
    main()
