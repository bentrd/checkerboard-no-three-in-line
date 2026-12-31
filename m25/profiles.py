from itertools import product, combinations_with_replacement
from collections import Counter
certificates = [
    ([0,0,0,0,0,3,8,15,24,35,48,63,80], [138,136,130,120,106,93,80,66,48,26,0,0,0], 234),
    ([0,0,0,0,0,2,3,6,8,12,15,20,24], [35,34,32,29,25,22,18,13,7,0,0,0], 62)
]
R=range(-12,13)
def build(p):
    A,B,d=certificates[p]
    a=lambda x:A[abs(x)]
    I=list(range(-24+p,25,2))
    t={k:B[abs(k)//2] for k in I}
    C=[(x,y) for x,y in product(R,repeat=2) if (x+y)%2==p]
    for i in sorted(I,key=abs,reverse=True):
        t[i]=max(d-a(x)-a(y)-t[x-y] for x,y in C if x+y==i)
    assert all(t[x+y]+t[x-y]+a(x)+a(y)>=d for x,y in C)
    rem=4*(sum(map(a,R))+sum(max(0,v) for v in t.values()))-39*d
    def words(i=0,w='',n=39,b=rem):
        if b<0 or n<0 or n>2*(len(I)-i):return
        if i==len(I):
            if w<=w[::-1]:yield (rem-b,w)
            return
        k=I[i]
        for j in range(2 if abs(k)==24 else 3):
            yield from words(i+1,w+str(j),n-j,b-2*max(0,t[k])+j*t[k])
    W=sorted(words())
    P=[(rem-u-v,m,n) for (u,m),(v,n) in combinations_with_replacement(W,2) if u+v<=rem]
    print(p,[t[i] for i in I if i>=0],rem,len(W),len(P),Counter(q[0] for q in P))
    return I,C,t,a,d,P
if __name__=='__main__':
    for p in (0,1): build(p)
