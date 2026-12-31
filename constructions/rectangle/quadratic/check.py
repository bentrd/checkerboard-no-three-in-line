"""Exact check for quadratic horizontal profiles. Run python3 -B check.py."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

S = 10**8
LOG = 10**16
PI = F('3.1415926')


@lru_cache(None)
def log_interval(u):
    # Enclose LOG*log(1+1/u) as in rectangle/area/verify.py.
    a,b = u.numerator+u.denominator,u.numerator
    if a>2*b:
        lo,hi = log_interval(F(1))
        x,y = log_interval(F(2*b,a-2*b))
        return lo+x,hi+y
    v,w = a-b,a+b
    assert 0<v and 3*v<=w and 3*LOG < 3**41
    t = sum(2*LOG*v**k//(k*w**k) for k in range(1,40,2))
    return t,t+21


def diagonal(r,q,p):
    n=len(q)
    def window(z):
        # Integral on the + diagonal y=z+x/r. Here 0<=x<=1.
        t=F(0)
        x=max(-1,min(1,-2*r*z-1))
        for i in range(n):
            # x is the clipped abscissa at the previous edge, normalized to [-1,1].
            y=max(-1,min(1,2*r*(F(i+1,n)-z)-1))
            if y>x:
                t+=(y-x)*q[i]+F(y**3-x**3-y+x,3)*p[i]
            x=y
        return t/(2*r*S)

    def enclose(a,b,c,d,depth=0):
        if max(a,b,c,d)<1:
            return max(a,b,c,d)
        assert depth<36 and a<1 and d<1, (depth,float(a),float(d))
        ab,bc,cd=(a+b)/2,(b+c)/2,(c+d)/2
        e,f=(ab+bc)/2,(bc+cd)/2
        g=(e+f)/2
        return max(enclose(a,ab,e,g,depth+1),enclose(g,f,cd,d,depth+1))

    cuts=sorted({F(i,n)-s for i in range(n+1) for s in [0,1/r]})
    bound=a=F(0)
    for l,h in zip(cuts,cuts[1:]):
        d=window(h)
        m=27*window((2*l+h)/3)-8*a-d
        u=27*window((l+2*h)/3)-a-8*d
        bound=max(bound,enclose(a,(2*m-u)/18,(2*u-m)/18,d))
        a=d
    return bound


def risk(r,q,p,e,means=None):
    n=len(q)
    Q=max(max(q),max(map(abs,p)))
    count=0
    bound=F(0)
    limit=(PI**2*r/12)*n*S**2
    for i in range(n):
        @lru_cache(None)
        def value(x):
            # Upper bound on n*S**2*R((i+x)/n,e), via lambda moments.
            k,m=x.numerator,x.denominator
            total=0
            s=a=b=c=0
            z=0
            for j in range(i,-1,-1):
                v=k if i==j else m
                u=z+v
                A=45*q[j]
                B=(45*e-15)*q[j]
                C=-90*e*q[j]
                D=(45*e+15)*q[j]+4*p[j]
                c0=A*q[j]+B*p[j]
                c1=C*p[j]
                c2=D*p[j]
                total+=LOG*v*(6*c0+3*c1+2*c2)
                if z:
                    H0=A*s+B*a-c0*z
                    H1=C*b-c1*z**2
                    H2=D*c-c2*z**3
                    lo,hi=log_interval(F(z,m))
                    total+=6*H0*(hi if H0>0 else lo)
                    total-=(-3*H1*LOG*m)//(z*u)
                    total-=(-H2*LOG*m*(u+z))//(z*u)**2
                s+=q[j]*v
                a+=p[j]*v
                b+=p[j]*(u**2-z**2)
                c+=p[j]*(u**3-z**3)
                z=u
            return F(total,270*m*LOG)

        B=D=0
        for k in range(i):
            for j in range(k,i):
                d=p[j]-p[i]
                a=45*q[k]*(q[j]-q[i])+4*p[k]*d
                b=(-30*q[k]-8*p[k])*d
                c=((45*e+15)*q[k]+4*p[k])*d
                B=max(B,-2*a,-2*a-3*b,-2*a-6*b-12*c)
                D=max(D,abs(a)+abs(b)+abs(c))
        area=F(0)
        def certify(l,h,depth=0):
            nonlocal count,bound,area
            if l:
                top=max(value(l),value(l+h))+B*h*h/(720*l)
            else:
                logbound=(n-1).bit_length()+depth
                top=value(l)+4*Q**2*h+F(D,45)*h*(1+logbound)
            if top<limit and (means is None or depth>=3):
                if means is not None:
                    avg=top if not l else (value(l)+value(l+h))/2+B*h*h/(720*l)
                    area+=h*avg
                bound=max(bound,top)
                count+=1
                return
            assert depth<42,(i,e,l,h,float(top/limit))
            certify(l,h/2,depth+1)
            certify(l+h/2,h/2,depth+1)

        if B==0:
            top=max(value(F(0)),value(F(1)))
            assert top<limit,(i,e,float(top/limit))
            bound=max(bound,top)
            count+=1
            if means is not None:
                area=(value(F(0))+value(F(1)))/2
        else:
            certify(F(0),F(1))
        if means is not None:
            means.append(area/limit)
    return bound/limit,count


def check(r,q,p,goal):
    assert isinstance(r,F) and r>=1
    n=len(q)
    assert n==len(p) and n>0
    m=F(sum(q),S*n)
    assert m>goal
    low=[3*a-b for a,b in zip(q,p)]
    high=[3*a+2*b for a,b in zip(q,p)]
    E=list(map(max,low,high))
    assert min(low+high)>0
    row=F(max(q),S)/r
    col=F(max(sum(low),sum(high)),3*S*n)
    assert row<2 and (col<2 if goal<2 else sum(p)==0)
    assert max(E)<9*S*r and sum(E)<9*n*S
    diag=diagonal(r,q,p)
    a,u=risk(r,q,p,0)
    b,v=risk(r,q,p,1)
    print(r,n,*[f'{float(x):.10f}' for x in (m,row,col,2*diag,max(a,b))],u+v,flush=True)


def verify_pi():
    def atan(b,k):
        return sum(F((-1)**i,(2*i+1)*b**(2*i+1)) for i in range(k))
    assert 16*atan(5,8)-4*atan(239,9)>PI


def run():
    verify_pi()
    cases={F('2.15'):F('1.577'),F('2.2'):F('1.5955'),F('3.43'):F(2)}
    for line in Path(__file__).with_name('data.txt').read_text().splitlines():
        r,g,*a=map(F,line.split())
        assert all(x.denominator==1 for x in a)
        n=len(a)//2
        assert cases.pop(r)==g
        check(r,list(map(int,a[:n])),list(map(int,a[n:])),g)
    assert not cases


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
