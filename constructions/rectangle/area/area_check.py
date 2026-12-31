"""Rational check of the area bound over a continuum of aspect ratios."""
from verify import F, SCALE, Path, risk, accumulate, floor
from math import isqrt


def run(f,start,end,goal,B):
    n=len(f)
    assert all(v>=w>0 for v,w in zip(f,f[1:]))
    mass=F(sum(f),n*SCALE)
    assert f[0]**2 < 4*start*SCALE**2 and mass**2*end<4
    risk_bound,_=risk(f,F(1))
    seq=list(accumulate(f,initial=0))
    def primitive(t):
        if t<=0:return F(0)
        if t>=1:return mass
        j=floor(t*n)
        return (seq[j]+(t*n-j)*f[j])/(n*SCALE)
    top_e,top_i,bottom,count=F(0),F(0),F(2),0
    def certify(l,h,depth):
        nonlocal top_e,top_i,bottom,count
        den=10**14
        k=F(isqrt(den**2*h.denominator//h.numerator),den)
        assert k*k*h<=1
        zmax=F(1,5)
        def upper(z):
            return max(F(0),primitive((1+z)/l)-primitive(z/h)-k)
        points=sorted({F(0),-zmax,zmax}|{l*i/n-1 for i in range(n+1)}
                      |{h*i/n for i in range(n+1)})
        values=list(map(upper,points))
        E=max(values)
        I=sum((v+w)*(b-a) for a,b,v,w in zip(points,points[1:],values,values[1:]))/2
        lb=mass-2*I+B*I*I
        ok=(all(not v for z,v in zip(points,values) if abs(z)>=zmax)
            and B*I<1 and lb>goal and
            2*E*F(5,4)<F(f[-1],SCALE)/h and
            2*E*F(5,4)+2*B*E*E<F(f[floor(F(7,10)*n/l)],SCALE)/h)
        if not ok:
            assert depth<22,(l,h,float(E),float(I),float(lb))
            mid=(l+h)/2
            certify(l,mid,depth+1)
            certify(mid,h,depth+1)
            return
        count+=1
        top_e=max(top_e,E)
        top_i=max(top_i,I)
        bottom=min(bottom,lb)
    certify(start,end,0)
    print(start,end,goal,B,count,*[float(v) for v in [mass,risk_bound,top_e,top_i,bottom]],flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    goals = {F(1):F('1.051'), F('1.18'):F('1.056'), F('1.3'):F('1.058')}
    assert F('1.1481')**2>F('1.18')*F('1.056')**2
    print('Start, end, factor, B, intervals, mass, relative risk, max excess, max integral, guaranteed factor')
    for line in Path(__file__).with_name('area.txt').read_text().splitlines():
        a,c,B,*data=line.split()
        a,c,B=F(a),F(c),int(B)
        assert goals.pop(a)==c and B>0
        run(list(map(int,data)),a,F('3.44'),c,B)
    assert not goals
