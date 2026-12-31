"""Exact rational covers for the six large remaining side lengths."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import floor, ceil


def pieces(p,c,d,e,f,g):
    # Refit the two normalization equations after moving the breakpoints.
    C = -c*c+(c-d)*(e+f)/2+d*d-2*d-g*g+2*p*p+1
    D = -c-d-2*g+4*p
    E = -2*c*c+c*(e+f)-(e*f+e+f+g*g)/2+2*p*p
    H = -2*c-g+4*p-1
    K, r = (H-D)/(C*H-D*E), (C-E)/(C*H-D*E)
    ell, s = -K*(e+f)/2-r, -K*g*g/2-r*g
    a = K*p*p+2*r*p
    b = -K*c*c-2*r*c+a-ell*c
    h = ell*d+b+K*d*d-2*K*d
    # (start, end, quadratic coefficient, linear coefficient, constant)
    A = [(0,p,0,0,0), (p,c,-K,-2*r,a), (c,d,0,ell,b), (d,1,-K,2*K,h)]
    B = [(0,e,K/2,r,s), (e,f,0,-ell,s-K*e*f/2), (f,g,K/2,r,s), (g,1,0,0,0)]
    return [tuple(map(Q,row)) for row in A], [tuple(map(Q,row)) for row in B]


def nonnegative(a,b,c):
    # a*t^2+b*t+c on the unit interval
    assert min(c, a+b+c) >= 0
    if a>0 and -2*a < b < 0:
        assert 4*a*c >= b*b


def check_pieces(F):
    end = Q(0)
    value = None
    for lo,hi,a,b,c in F:
        assert end == lo < hi
        start = (a*lo+b)*lo+c
        if value is not None:
            assert start == value
        nonnegative(a*(hi-lo)**2, (2*a*lo+b)*(hi-lo), start)
        end, value = hi, (a*hi+b)*hi+c
    assert end == 1


def check_cover(A,B):
    check_pieces(A)
    check_pieces(B)
    assert A[0][-1] == 0
    # x, z, 1+x-z, x+z-1. Membership in [0,1] enforces the triangle.
    forms = [(1,0,0), (0,1,0), (1,-1,1), (1,1,-1)]
    for box in product(A,A,B,B):
        halfplanes = []
        a,b,c,d,e,f = Q(0),Q(0),Q(0),Q(0),Q(0),Q(-1)
        for (lo,hi,U,V,W),(l,m,t) in zip(box,forms):
            halfplanes.extend([(l,m,hi-t), (-l,-m,t-lo)])
            a += U*l*l
            b += 2*U*l*m
            c += U*m*m
            d += (2*U*t+V)*l
            e += (2*U*t+V)*m
            f += U*t*t+V*t+W

        def inside(x,z):
            return all(l*x+m*z <= v for l,m,v in halfplanes)

        def slack(x,z):
            return a*x*x+b*x*z+c*z*z+d*x+e*z+f

        vertices = set()
        for (l,m,v),(L,M,V) in combinations(halfplanes,2):
            det = l*M-m*L
            if det:
                x,z = (v*M-m*V)/det, (l*V-v*L)/det
                if inside(x,z):
                    vertices.add((x,z))
                    assert slack(x,z) >= 0
        # All edges are among the vertex pairs. This also covers segments.
        for (x,z),(X,Z) in combinations(vertices,2):
            h,k = X-x,Z-z
            nonnegative(a*h*h+b*h*k+c*k*k, (2*a*x+b*z+d)*h+(b*x+2*c*z+e)*k,
                        slack(x,z))
        # A singular stationary minimum continues to the boundary.
        det = 4*a*c-b*b
        if det:
            x,z = (b*e-2*c*d)/det, (b*d-2*a*e)/det
            if inside(x,z):
                assert slack(x,z) >= 0


def sum_profile(F,n,parity):
    # Sum F(1-|k|/n) for |k| < n and k of given parity.
    acc = Q(0)
    for lo,hi,a,b,c in F:
        first = max(1,ceil(n*lo))
        first += (n-parity-first) % 2
        last = n if hi==1 else ceil(n*hi)-1
        count = (last-first)//2 + 1
        if count <= 0:
            continue
        j1 = count*(count-1)//2
        j2 = count*(count-1)*(2*count-1)//6
        s1 = first*count+2*j1
        s2 = first*first*count+4*first*j1+4*j2
        acc += 2*(a*s2/(n*n)+b*s1/n+c*count)
    if parity==0:
        acc -= sum(F[-1][2:])  # k=0 has no reflected partner.
    return acc


def certify(s,n,centers):
    assert n%2==1
    def snap(t,parity):
        return Q(parity+2*floor((t*n-parity+1)/2),n)
    p = Q(n-s-1,n)
    c,d,e,f,g = centers
    A,B = pieces(p,snap(c,s%2),snap(d,s%2),snap(e,1),snap(f,1),snap(g,1))
    check_cover(A,B)
    total = 4*(sum_profile(A,n,(s-1)%2)+sum_profile(B,n,0))
    margin = n*(2*s-total)
    print(n, 'scaled margin x 1000, rounded down:',floor(1000*margin))
    assert margin > 0
