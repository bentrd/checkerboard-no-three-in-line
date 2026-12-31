# Numerical suggestions only. C++ checks all coefficients exactly.
from profiles import build
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction
from math import lcm,gcd
from functools import reduce
from scipy.sparse import csr_matrix
for p in (0,1):
    I,C,T,a,d,P=build(p)
    with open('weights'+str(p)+'.txt','w') as fout:
        for i,(b,m,n) in enumerate(P):
            B=np.array([2]*50+list(map(int,m+n)))
            J=[[x+12,37+y,50+I.index(x+y),50+len(I)+I.index(x-y)] for x,y in C]
            J=[j for j in J if min(B[j])]+[[x] for x in range(50)]
            w,h=len(B),len(J)
            A=np.zeros((h,w))
            for z,j in enumerate(J):A[z,j]=1
            X=np.zeros((h+1,w+h))
            X[0,:w]=B
            X[1:,:w]=-A
            X[1:,w:]=np.eye(h)
            obj=np.r_[np.zeros(w),-np.ones(h)]
            r=linprog(obj,A_ub=csr_matrix(X),b_ub=np.r_[1,np.zeros(h)],bounds=[(-100,100)]*w+[(0,1.1)]*h)
            assert r.success
            F=[Fraction(float(x)).limit_denominator(5000) for x in r.x[:w]]
            L=lcm(*(x.denominator for x in F))
            if L>100000:L=5000
            W=np.array([round(x*L) for x in F])
            W[:50]=np.maximum(W[:50],0)
            for x1,x2,u,v in J[:-50]:
                W[u]=max(W[u],-W[x1]-W[x2]-W[v])
            W//=reduce(gcd,W)
            vals=A@W
            assert min(vals)>=0
            cap=int(B@W)
            print(p,i,cap,sum(vals[:-50]<=cap),sum(vals[-50:]>cap),flush=True)
            print(i,cap,*W,file=fout,flush=True)
