"""Arithmetic accompanying residue_barrier.md. Requires SymPy."""
from sympy import symbols, expand, rem, Rational as Q, Poly, Matrix

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

k, X, Y, z, t, w = symbols("k X Y z t w")
cubic = k**3+12*k**2+24*k-18
assert Poly(cubic,k).is_irreducible
pk = (411-252*k-34*k**2)/1203
hk = (342-438*k-40*k**2)/1203
gk = (450+690*k+74*k**2)/1203
ellk = (26976+28050*k+2677*k**2)/55338
assert Matrix([[expand(q).coeff(k,i) for i in [0,1,2]] for q in [k**0,pk,hk]]).det() != 0
assert expand(gk+pk+hk-1)==0
low, high = Q('0.57609'), Q('0.57610')
assert cubic.subs(k,low)<0<cubic.subs(k,high)
for q,lb,ub in [(pk,'0.21158','0.21159'),(hk,'0.06350','0.06351')]:
    assert Q(lb)<q.subs(k,high)<q.subs(k,low)<Q(ub)
assert rem((1-2*hk-ellk)**2-(gk-ellk)**2-hk**2/4,cubic,k)==0

# Check linear inequalities at all corners of the containing rectangle.
for p in (Q('0.21158'),Q('0.21159')):
    for h in (Q('0.06350'),Q('0.06351')):
        A,B,a = 1-p,p+h,h/2
        L,delta = A/2-h,p-h
        F,E = A-a,A+a
        assert B<A-L<F<E<1
        assert F+B>2*(A-L) and F-B<2*L
        assert B<Q('.56')<F and E+Q('.56')>2*(A-L)
        assert 1+Q('.56')<2*A and 1-Q('.56')<2*L
        assert E<A+2*a<1 and B<2*F-(A+2*a)<2*A-(A+2*a)<F
        assert A+2*a-F<L
        assert B<1-2*L<1-(F-B)<F
        assert 2-2*L>2*(A-L) and 2-(F-B)<2*A
        assert 2*h<B and L<F/2<E/2<A-L
        assert a<delta and (delta+a)/2<L
        assert B<Q('.6')<F and 2*(A-L)<F+Q('.6')<E+Q('.6')<2*A
        assert 0<F-Q('.6')<E-Q('.6')<2*L

# Algebraic checks by polynomial identities in p,h,ell.
p,h,ell = symbols("p h ell")
A,B,a,g = 1-p,p+h,h/2,1-p-h
L,delta = A/2-h,p-h
c,d = 1-A+L,1-L
j = 1-2*h-ell
tau = 3*A-2*B
def eq(lhs,rhs):
    assert expand(lhs-rhs)==0
def Pmid(u):
    return (c-p)*(2*ell-c-p)+(ell-p)*(1-u-c)
def Pout(u):
    return Pmid(u)-(1-u-c)*(1-u-c+j)
def Pcen(u):
    return Pmid(u)-(d-1+u)*(d-1+u+j)
def Qraw(u):
    return ((1-u-ell)**2-(g-ell)**2)/2
def Qgap(u):
    return Qraw(A)+h*h/8+(p-ell)*(A-u)
T = 2*Pmid(A/2)+Qgap(A)
R,S = (X+Y)/2,(X-Y)/2
balanced_error = (j**2-(g-ell)**2-a**2)/2
eq(Pout(R)+Pcen(S)+Qraw(X)+Qraw(Y)-T,balanced_error)
eq(Pmid(R)+Pmid(S)+Qgap(X),T)
eq(2*(A-R)+A+X+Y-2*B,tau)
eq(2*A+2*L-R-S+X-B,tau+delta)
eq(2*(A-L)-R-S+X-A+a,2*h+a)
eq(X-B+A-R+2*L-S,4*L-delta)
eq(Y-B+A-R-2*L+S,-delta)
# Main move and vertical move.
R,S = A-L+(t+z)/2,L-(t-z)/2
eq(Pout(R)+Pcen(S)+Qgap(A+z)-T,j*t-(t*t+z*z)/2)
eq(tau-2*(A-R)-A-(A+z-B),t-delta)
eq((A+z)-A+a+2*h-2*h,z+a)
X,Y = A-a+w,Q('.6')
R,S = (X+Y)/2,(X-Y)/2
eq(Pout(R)+Pcen(S)+Qgap(X)+Qraw(Y)-T,balanced_error+w*(2*a-w)/2)
eq(tau-2*(A-R)-A-X-Y+2*B,0)
eq(X-A+a+2*h-2*h,w)
print("All parameter, projection, price and residue checks passed.")
