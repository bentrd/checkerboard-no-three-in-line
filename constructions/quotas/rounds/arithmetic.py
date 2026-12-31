"""Small rational checks for constants in the repeated-trial notes.

No floating-point input and no geometric replay. The probability argument,
Möbius summation and angular transfer remain mathematical dependencies.
"""
from fractions import Fraction as Q


def atan_inv_bounds(q, depth=20):
    values = [Q((-1) ** i, (2*i+1)*q**(2*i+1)) for i in range(2*depth+1)]
    return sum(values[:-1]), sum(values)


a, b = atan_inv_bounds(5)
c, d = atan_inv_bounds(239)
pi_min, pi_max = 16*a - 4*d, 16*b - 4*c
assert 3 < pi_min < pi_max < Q("3.141593")
assert Q(6*4*15**2)/pi_min**2 < 548
assert 548*Q(2, 5000) + 3*Q(1, 4) < 1

angular = Q("4.9995")
for u, v, loss in [(Q(1, 20), Q(1, 20), Q(1, 6)),
                   (Q(1, 10), 0, Q(1, 6)),
                   (Q(1, 5), 0, Q(1, 40000))]:
    cost = angular*(u+v)+3*loss
    assert cost < 1
    print("u v d slack",u, v, loss, 1-cost)


def share(D, pi):
    def p(k):
        return 1-6/pi**2*sum(Q(1,j*j) for j in range(1,k+1))
    return (2*p(D)+p(D//2))/3


upper = Q("0.16973")
assert Q("0.16972") < share(4, pi_min) < share(4, Q("3.141593")) < upper
cost = angular*(upper + (1-upper)*Q(2,10000))+3*Q(1,20)
assert cost < Q("0.9995")
print("step gcd <=4, u=v=1/10000, d=1/20, slack above",1-cost)
