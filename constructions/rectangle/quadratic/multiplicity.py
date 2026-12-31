from check import F, S, Path, risk, verify_pi

def estimate(q,p,r):
    n=len(q)
    costs=[]
    for e in [0,1]:
        means=[]
        risk(r,q,p,e,means)
        costs.append(means)
        assert len(means)==n and max(means)<1
    m=F(sum(q),S*n)
    a=sum((F(u,3)+F(4*v,45))*y+(F(2*u,3)-F(4*v,45))*x
          for u,v,x,y in zip(q,p,*costs))/(S*n)
    print(float(m),float(a),float(m-a),float(a/m**3),flush=True)
    return m,a

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    verify_pi()
    caps=iter(map(F,['.342191','.334855','.222679','.705807','.714231','.723525','.734541','.758763']))
    for flag in [False,True]:
        for row in Path(__file__).with_name('ranges.txt' if flag else 'data.txt').read_text().splitlines():
            r,*z=map(F,row.split())
            y=z[1+flag:]
            assert all(x.denominator==1 for x in y)
            n=len(y)//2
            m,a=estimate(list(map(int,y[:n])),list(map(int,y[n:])),F(1) if flag else r)

            assert a/m**3<next(caps)
    assert next(caps,None) is None
    def poly(t):
        return 401*t**3-1744*t**2+2240*t-768
    x,y=F('1.57682339687'),F('1.57682339688')
    assert poly(x)>0>poly(y)
    for k,target in [('.342191','.23523'),('.334855','.264'),('.222679','.70379')]:
        assert x-F(k)*y**3>F(target)
    print('All eight cubic coefficient bounds and three target exponents passed.')
