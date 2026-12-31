"""Exact endpoint checks for Residue pairs on a near-optimal checkerboard."""
from fractions import Fraction as F
from itertools import product


def parameters():
    t0,t1 = F(".57609234850"),F(".57609234851")
    def f(t):
        return t**3 + 12*t**2 + 24*t - 18
    assert f(t0) < 0 < f(t1)
    def get_A(t):
        return 1 - (411-252*t-34*t**2)/1203
    def get_h(t):
        return (342-438*t-40*t**2)/1203
    # A increases and h decreases between the endpoints.
    AS = (F(".7884116984"),F(".7884116985"))
    HS = (F(".0635047843"),F(".0635047844"))
    assert AS[0] < get_A(t0) < get_A(t1) < AS[1]
    assert HS[0] < get_h(t1) < get_h(t0) < HS[1]
    return tuple(product(AS,HS))


def endpoint(D, row, indices, A, h):
    # The lower bound is jointly concave in (D,A,h), since each x
    # and the mesh are affine in these three variables.
    P = D/2
    a = A/2+h
    L = 1-A+h
    d = ((1-P)/3,2*(P-a)/3,(1-P)/3,1-P)[row]
    x = (P-L,A-h/2-P,A+h/2-P,1-P,2*P-2*a,2*A-2*P)
    assert d > 0 and min(x) > 0
    assert max(x[1],x[3],x[4]) < 4*d
    def line(i,j):
        return (2*j+1)*x[i] - j*(j+1)*d
    def H(i):
        return max(line(i,j) for j in range(5))
    i,j,k = indices
    return 2*a + 2*line(0,i) - 2*H(1) + 2*line(2,j) - 2*H(3) - H(4) + line(5,k)


def main():
    corners = parameters()
    goal = F("1.0015")
    breaks = tuple(map(F,("1.20","1.27382","1.277","1.28665","1.29")))
    choices = ((2,1,2),(3,1,2),(3,1,2),(1,0,0))
    table = (("1.00674","1.00161"),("1.00165","1.00458"),
             ("1.00484","1.00163"),("1.00160","1.00495"))
    for i,indices in enumerate(choices):
        bounds = []
        for D,entry in zip(breaks[i:i+2],table[i]):
            lo = min(endpoint(D,i,indices,A,h) for A,h in corners)
            assert lo > F(entry) > goal
            bounds.append(str(lo))
        print("Row",i+1,*bounds)
    for A,h in corners:
        a,b = A/2+h,A/2-h
        L = 1-A+h
        assert A-h/2>L>2*h and 2*a<1
        assert 2*a+2*min(b,a+A-breaks[0],breaks[-1]-a-A) > goal
        assert F("1.70") > max(2*A+h,1+2*h)
        assert F("1.70")-1 > L
        assert F(".425") > b
        assert max(4-8*a,F(".30")-2*h,1-A-h/2) < F(".36")
        assert max(F(".30")-2*h,1-A-h/2) < F(".18")
        assert F(".36") + 16*h/5 < 2*A-goal
    print("All rational inequalities passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
