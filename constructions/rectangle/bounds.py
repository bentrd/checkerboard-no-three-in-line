"""Finite two-sided bounds. No asymptotic threshold is assumed."""
import argparse
if __package__:
    from .threshold.formula import prediction
    from .perimeter import upper as perimeter_bound
    from .construction import first_odd_prime, gap, moment_slack
else:
    from threshold.formula import prediction
    from perimeter import upper as perimeter_bound
    from construction import first_odd_prime, gap, moment_slack


def passes(m,n,k):
    """16 k f(k) <= k times the sum of the two axial bounds."""
    assert 1 <= k <= 2*m <= 2*n
    a,b = divmod(k,2)
    s = a*(a-1)+a*b
    ss = (a-1)*a*(2*a-1)//3+a*a*b
    def top(length):
        u,v = divmod(k,4)
        w = length-1
        return (4*(u*w*w-2*w*u*(u-1)+2*u*(u-1)*(2*u-1)//3)
                +v*(w-2*u)**2)
    return 16*(k*ss-s*s) <= k*(top(m)+top(n))


def bounds(m,n,e):
    if n < m:
        m,n = n,m
    if m < 1 or e not in (0,1):
        raise ValueError('Positive dimensions and color 0 or 1 required')
    capacity = (m*n + (m*n % 2)*(1-2*e))//2
    p = first_odd_prime(m)
    h,_ = gap(p)
    if n >= 4*p-h:
        return 2*m,2*m
    lower = sum(((m+1-i)//2)*min(2*p,(n+1-((i+e)%2))//2) for i in range(2))
    lower = max(min(2,capacity),(lower+p-1)//p)
    upper = min(capacity,perimeter_bound(m,n))
    while upper > 0 and not passes(m,n,upper):
        upper -= 1
    if m >= 2 and n < prediction(m)[-1]:
        upper = min(upper, 2*m-1)
    assert lower <= upper
    return lower,upper


def check():
    for m in range(1,51):
        for n in range(m,3*m+1):
            assert passes(m,n,2*m) == (moment_slack(m,n) >= 0)
            for e in range(2):
                bounds(m,n,e)
        for k in range(1,2*m+1):
            a = [j//2 for j in range(k)]
            for n in (m,m+1,2*m):
                rhs = sum(sum(sorted([(2*x+1-l)**2 for x in range(l)]*2,reverse=True)[:k])
                          for l in (m,n))
                lhs = 16*(k*sum(x*x for x in a)-sum(a)**2)
                assert passes(m,n,k) == (lhs <= k*rhs)
    print('Finite formulas checked.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sides',type=int,nargs='*')
    args = parser.parse_args()
    if not args.sides:
        check()
    elif len(args.sides) == 2:
        for e in range(2):
            lo,hi = bounds(*args.sides,e)
            print(f'Color {e}: {lo} <= maximum <= {hi}')
    else:
        parser.error('Supply two sides, or omit both for self-checks.')
