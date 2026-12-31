"""Exact checks for the ordered-fiber cubic bound. Standard library only."""
from itertools import permutations, product
from fractions import Fraction as Q
# F = x^3 + 2y^3 + xy + x + 3y + 1
def F(x,y):
    return x**3+2*y**3+x*y+x+3*y+1

def discr(x,y,u,v):
    # F(x+tu,y+tv) has coefficients c t^3 + a t^2 + b t + F(x,y).
    c=u**3+2*v**3
    a=3*x*u**2+6*y*v**2+u*v
    b=3*u*x**2+6*v*y**2+x*v+y*u+u+3*v
    return a*a-4*c*b


def interp(values,p):
    c=[0]*7
    for j,z in enumerate(values):
        t=[z%p]
        for k in range(7):
            if k!=j:
                t=[((a-k*b)*pow(j-k,-1,p))%p for a,b in zip([0]+t,t+[0])]
        c=[(a+b)%p for a,b in zip(c,t)]
    return c


def gcd(a,b,p):
    a,b=list(a),list(b)
    while b and b[-1]==0:b.pop()
    while b:
        while len(a)>=len(b):
            v=a[-1]*pow(b[-1],-1,p)
            for i,h in enumerate(reversed(b)):
                a[-1-i]=(a[-1-i]-v*h)%p
            a.pop()
        while a and a[-1]==0:a.pop()
        a,b=b,a
    return [(v*pow(a[-1],-1,p))%p for v in a]


directions = ((0,1),(1,0),(1,1),(1,-1))
def resultant(x,u,v,a,b):
    # v-direction (u,v), selected discriminant D_(a,b), fiber parameter x
    # (x,t), (t,x), (x+t,t), (x+t,-t) in the order of directions
    X,Y=(x,0) if v else (0,x)
    coeff=[u**3+2*v**3,3*u**2*X+6*v**2*Y+u*v,3*u*X**2+6*v*Y**2+u*Y+v*X+u+3*v,F(X,Y)]
    d=lambda t: discr(X+u*t,Y+v*t,a,b)
    poly=[(d(1)+d(-1))//2-d(0),(d(1)-d(-1))//2,d(0)]
    m=[coeff+[0],[0]+coeff,poly+[0,0],[0]+poly+[0],[0,0]+poly]
    det=0
    for p in permutations(range(5)):
        w=1
        for i,j in enumerate(p):
            w*=m[i][j]*(-1)**sum(h>j for h in p[:i])
        det+=w
    return det

def check(p):
    assert p>7 and all(p%q for q in range(2,p))
    for line in directions:
        prev=[]
        for w in directions:
            c=interp([resultant(i,*line,*w) for i in range(7)],p)
            print(line,w,c)
            assert c[-1] and gcd(c,[i*x for i,x in enumerate(c)][1:],p)==[1]
            assert all(gcd(c,a,p)==[1] for a in prev)
            prev.append(c)
    print("All 16 resultants have degree 6 and are squarefree.")
    print("Within each group of four they are pairwise coprime.")


def arithmetic():
    weights = (1, 2, 2, 2, 3, 3, 3, 4)
    triples = [sorted(row) for row in product(weights, repeat=3)]
    means = [sum(Q(1,row[i]) for row in triples)/len(triples) for i in (0,1)]
    assert means == [Q(1319,2048), Q(445,1024)]
    B = Q(19,12)
    total = B/16 + Q(4,6)*(B*means[0] + (2-B)*means[1])
    assert total == Q(11053,12288) < Q(9,10)
    print("Reciprocal means", *means)
    print("Coefficient",total)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check(101)
    arithmetic()
