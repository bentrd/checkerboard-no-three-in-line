"""Rational margins used in annulus.md, conditional on the cited price parameters."""
from fractions import Fraction as F


def check():
    budget = F('1.607')
    fee = F('0.79646')
    j0, j1 = F('0.077'), F('0.078')
    k0, k1 = F('0.070'), F('0.071')
    a0, a1 = F('0.79554'), F('0.79555')
    h0, h1 = F('0.06350'), F('0.06351')
    p0, p1 = F('0.21158'), F('0.21159')
    c0, c1 = (1+p0)/2-h1, (1+p1)/2-h0
    d1 = (1+p1)/2+h1
    assert 2*fee+F(4,300) < budget
    assert ((a0-F('0.1'))**2-k1**2)/2 > F('0.239')
    assert 7*F('.239') > budget
    assert 1-a0-k0 < F('0.135')
    assert 1-c1-F('0.135') > F('0.322')
    assert 1-c1-F('0.1335') > 0
    assert 2*(1-c1-F('0.1335'))**2 > (1-c1)**2
    delta = F('0.1335')-2*h0
    assert delta*(delta+j1) < F('0.0007')
    for b in (0,F('0.135')):
        y = F('0.1335')-b/2
        loss = ((1-a0-b)**2-k0**2)/2
        assert y*(y+j0-F('0.065'))-F('0.0007')-loss > F('0.00027')
    y = F('0.322')
    assert 2*h0*(2*h0+j0)+(4*h0+2*j0)*(y-2*h1)-F('.065')*y > F('.042') > (1-a0)**2
    assert 25*(1-d1)**2 > 2
    assert 2*F('.46')-F(2,25)-fee == F('.04354')
    assert 37*F('.04354') > budget
    assert 2*(a0-p1) >= F('1.1679')
    assert 8*budget < F('.065')*198
    assert 8*budget < F('1.1679')*F('11.01')
    assert max(2*p1,c1) < F('.72490')
    assert min(p0,c0-p1) > h1/2
    assert 1-p1 > d1
    print('Annulus arithmetic passed.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
