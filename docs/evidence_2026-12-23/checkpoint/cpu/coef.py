import numpy as np
L=np.longdouble
def fit(fun,a,b,deg,w):
    # near-minimax weighted LS w/ Lawson iteration
    n=4001; x=(L(a)+L(b))/2+(L(b)-L(a))/2*np.cos(np.pi*np.arange(n,dtype=L)/(n-1))
    y=fun(x); W=w(x); lam=np.ones(n)
    c0=(L(a)+L(b))/2;h=(L(b)-L(a))/2;u=((x-c0)/h).astype(float)
    V=np.polynomial.chebyshev.chebvander(u,deg)
    for it in range(60):
        sw=np.sqrt(lam)*W.astype(float)
        c=np.linalg.lstsq(V*sw[:,None],y.astype(float)*sw,rcond=None)[0]
        e=np.abs((V@c-y.astype(float))*W.astype(float)); lam=lam*(e/e.max()+1e-9); lam/=lam.sum()
    p=np.polynomial.chebyshev.cheb2poly(c)
    P=np.poly1d([0.0]); 
    u_=np.poly1d([1/float(h),-float(c0)/float(h)])
    for k in range(deg,-1,-1): P=P*u_+p[k]
    co=P.coeffs[::-1]; co=np.concatenate([co,np.zeros(deg+1-len(co))])
    err=np.abs((sum(L(co[k])*x**k for k in range(deg+1))-y)*W).max()
    return co,float(err)
l2=np.log(L(2))/2*L(1.0001)
def g(x):
    s=np.zeros_like(x); t=L(1)/2*np.ones_like(x)
    for k in range(3,30): s=s+t; t=t*x/k
    return s
for d in (5,6,7): c,e=fit(g,-l2,l2,d,lambda x:x*x); print('exp',d+2,e,[float(v).hex() for v in c],list(map(repr,map(float,c))))
zm=((np.sqrt(L(2))-1)/(np.sqrt(L(2))+1))**2*L(1.0001)
def lg(z): 
    s=0*z; 
    for k in range(40,0,-1): s=s*z+L(2)/(2*k+1)
    return s
for d in (3,4,5): c,e=fit(lg,0,zm,d,lambda z:z**1.5+1e-9); print('log',d,e,list(map(repr,map(float,c))))
za=(np.sqrt(L(2))-1)**2*L(1.0001)
def at(z):
    s=0*z
    for k in range(60,0,-1): s=s*z+L((-1)**k)/(2*k+1)
    return s
for d in (5,6,7,8): c,e=fit(at,0,za,d,lambda z:z**1.5+1e-9); print('atan',d,e,list(map(repr,map(float,c))))
