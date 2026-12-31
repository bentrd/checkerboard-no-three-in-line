"""From the output of lift.cpp, retain only the last improvement per side/color."""
from pathlib import Path
import sys
results={}
for line in sys.stdin:
    m,e,k,n,r,x0,y0,j,*w=map(int,line.split())
    assert k==len(w)
    results[m,e]=(k,n,r,x0,y0,j,sorted(w))
for m,e in sorted(results):
    k,n,r,x0,y0,j,w=results[m,e]
    print(m,e,k,n,r,x0,y0,j,*w)
