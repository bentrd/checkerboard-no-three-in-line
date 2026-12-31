"""Rational checks for shells.md. Supply dm5.dat as in prefix/check.py."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")

data = Path(sys.argv[1]).read_bytes().replace(b"\r\n", b"\n")
assert sha256(data).hexdigest() == "92a4bc6344045651bc026908f15fe31462e3a17cde3b8bacbd018c07d6b39721"
header, A, B, *rows = [list(map(int, line.split())) for line in data.splitlines()]
J, K, N, scale = header
assert (J, K, N, scale) == (72, 270, 186, 10**6)
assert len(A)==N+1 and min(A)>=0 and len(B)==N+1 and min(B)>=0
max_A = Q(180581, 10**6)
gamma = Q(21, 100)
assert Q(max(A), scale) == max_A
half = Q(1,2)
for i in range(N):
    value = Q(max(A[i:i+2]), scale)
    if value:
        t = Q(i+1, N)
        assert t < half and value <= gamma*(half-t)/(half+t)
FA, FB = [Q(2*(sum(L[1:])+sum(L[:-1])), N*scale) for L in (A,B)]
assert FA < Q(".10628") and FB < Q(".127622")
print("Charge bound verified.")

# Only the two projection inequalities from prefix.tex are inputs here.
Z, F, G = Q("2.841300"), Q(3625461,15500000), Q("2.669247")
mass = Q("1.35")
lam = Q("0.7356")
tails = [Q(t,1000) for t in (918, 436, 291)]
weights = [Q(t,1000) for t in (1000, 1066, 1157, 1273)]
changes = [y-x for x,y in zip(weights,weights[1:])]

def shell(x):
    return 4*sum((x/4)**k/k for k in range(1,14))

def moment(k):
    return mass+sum((y**k-x**k)*t for x,y,t in zip(weights,weights[1:],tails))

M1, M3 = moment(1), moment(3)
penalty = sum(c*(FB+(FA if i==0 else max_A*tails[i])) for i,c in enumerate(changes))
dual = 24*lam**2*(Z*M1-F-penalty)-32*lam**3*G
mixed = Q(0)
for i,t in enumerate(tails):
    a = mass-t
    s,r = weights[i:i+2]
    u = r*t + sum(c*b for c,b in zip(changes[i+1:],tails[i+1:]))
    v = r*shell(t)+sum(c*shell(b) for c,b in zip(changes[i+1:],tails[i+1:]))
    ratio = (s+r)*r*shell(a)**2/(8*lam**2)
    assert i==0 or ratio > gamma
    mixed += 3*((r*r-s*s)*shell(a)**2*u+(r-s)*v*v*a)
    print("Charge multiplier at cut", i+1, "above", int(10**5*ratio), "/ 100000")
budget = Q(355,113)**2*(M3+weights[-1]**3*Q(1, 10**5))
assert dual > Q("17.0063") and mixed > Q("1.1719")
assert budget < Q("18.1679")
assert dual + mixed - budget > Q(1,1000)
print("Dual and mixed lower bounds", float(dual), float(mixed))
print("Budget upper bound", float(budget))
print("Contradiction margin above 0.001.")
