# t.py: JAmodel_Python (MIT) on the Altair B-H loop with known truth that jafit did not converge on; also its own demo data time
import sys,time; sys.path.insert(0,sys.argv[1]); import numpy as np, ja_model as m
from scipy.optimize import differential_evolution,least_squares
d=np.genfromtxt(sys.argv[2],delimiter=',',skip_header=1); d=d[~np.isnan(d).any(1)]; H,B=d[:,0],d[:,1]; print('points',len(H),'Hmax %.0f Bmax %.2f'%(abs(H).max(),abs(B).max()))
k=max(1,len(H)//120); H,B=H[::k],B[::k]
def sim(p,cyc=2,n=100):
    a,kk,c,Ms,al=p; r=m.single_loop(a,kk,c,Ms,al,H,M0=B[0]/(4e-7*np.pi)-H[0],n_cycles=1,n_steps=n); return np.asarray(r[1]).ravel()
truth=(108.694943,177.625645,.2107788,1306755.22,.000294224757); mu0=4e-7*np.pi
def err(p):
    b=sim(p); return np.sqrt(np.mean((b-B)**2))/abs(B).max()*100
t=time.time(); print('its model at the known truth: RMS error %.2f %% of Bmax, %.3f s a loop'%(err(truth),time.time()-t))
bd=[(1,4),(1,4),(.0,.95),(5.7,6.6),(-6,-2.5)]; un=lambda q:(10**q[0],10**q[1],q[2],10**q[3],10**q[4])
def c(q):
    try: e=err(un(q)); return e if np.isfinite(e) else 1e3
    except Exception: return 1e3
t=time.time(); r=differential_evolution(c,bd,maxiter=25,popsize=8,seed=1,polish=False,callback=lambda *a,**k: bool(time.time()-t>75)); print("DE %.0f s, %d loops, error %.2f %%"%(time.time()-t,r.nfev,r.fun),[float("%.4g"%x) for x in un(r.x)])
