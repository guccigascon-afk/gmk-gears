import numpy as np, csv
from scipy.optimize import least_squares, brentq
P=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','curves','EF86_curves.csv')
r=[l for l in open(P) if not l.startswith('#')]; D=[d for d in csv.DictReader(r)]
g=lambda q:np.array([[float(d['vg1_v']),float(d['vg2_v']),float(d['va_v']),float(d['current_ma'])*1e-3] for d in D if d['quantity']==q and float(d['current_ma'])>0])
A=g('Ia'); S=g('Ig2')
Sp=lambda x:np.logaddexp(0,np.clip(x,-600,600))
ia=lambda p,v1,v2,va:(v2/p[4]*Sp(p[4]*(1/p[0]+v1/v2)))**p[1]/p[2]*np.arctan(np.maximum(va,0)/p[5])
i2=lambda p,v1,v2:np.maximum(v2/p[0]+v1,0)**p[1]/p[3]
# datasheet p.2/p.3 pentode RC tables: Vb, Ra, Rg2, Rk, RL, Ik(mA), gain
T=[(b,100e3,390e3,1e3,330e3,i,G) for b,i,G in zip((400,350,300,250,200,150),(3.2,2.75,2.4,2.0,1.55,1.05),(140,134,129,123,117,110))]+[(b,220e3,1e6,2.2e3,680e3,i,G) for b,i,G in zip((400,350,300,250,200,150),(1.45,1.3,1.1,.9,.75,.5),(210,205,194,185,173,147))]
def sol(p,t):
    b,ra,rg,rk,rl,_,_=t
    x=np.array([b*.35,b*.4,2.])
    f=lambda x:np.array([(b-x[0])/ra-ia(p,-x[2],max(x[1]-x[2],1),x[0]-x[2]),(b-x[1])/rg-i2(p,-x[2],max(x[1]-x[2],1)),x[2]/rk-ia(p,-x[2],max(x[1]-x[2],1),x[0]-x[2])-i2(p,-x[2],max(x[1]-x[2],1))])*1e3
    x=least_squares(f,x,bounds=([1,1,0],[b,b,20]),x_scale=[100,100,1]).x
    v1,v2,va=-x[2],x[1]-x[2],x[0]-x[2]; h=1e-3
    gm=(ia(p,v1+h,v2,va)-ia(p,v1-h,v2,va))/2/h; gp=(ia(p,v1,v2,va+h)-ia(p,v1,v2,va-h))/2/h
    return x[2]/rk*1e3, gm/(1/ra+1/rl+gp), x
def rep(n,p):
    print(n,np.round(p,3)); a=abs(ia(p,*A[:,:3].T)/A[:,3]-1)*100; s=abs(i2(p,*S[:,:2].T)/S[:,3]-1)*100
    print(f'  curves Ia max {a.max():.1f} med {np.median(a):.2f} | Ig2 max {s.max():.1f} med {np.median(s):.2f}')
    q=[sol(p,t) for t in T]; print('  Ik err % ',[round((x[0]/t[5]-1)*100,1) for x,t in zip(q,T)]); print('  gain err dB',[round(20*np.log10(x[1]/t[6]),2) for x,t in zip(q,T)]); print('  op250',np.round(q[3][2],1))
    print('  typ point Va250 Vg2 140 Vg1-2.2: Ia %.2f mA (3.0), Ig2 %.2f (0.6), S %.2f (2.2)'%(ia(p,-2.2,140,250)*1e3,i2(p,-2.2,140)*1e3,(ia(p,-2.19,140,250)-ia(p,-2.21,140,250))/.02*1e3))
if __name__=='__main__':
    cur=np.array([41.06,1.07,647.3,2469,216.3,12.15]); rep('current card',cur)
    def res(z,wA,wT):
        p=np.exp(z); o=[wA*np.log(np.maximum(ia(p,*A[:,:3].T),1e-9)/A[:,3])/np.sqrt(len(A)),wA*np.log(np.maximum(i2(p,*S[:,:2].T),1e-9)/S[:,3])/np.sqrt(len(S))]
        if wT:
            q=[sol(p,t) for t in T]; o+=[wT*np.log([x[0]/t[5] for x,t in zip(q,T)])/np.sqrt(12),wT*np.log([max(x[1],1)/t[6] for x,t in zip(q,T)])/np.sqrt(12)]
        return np.concatenate(o)
    for w in (0,1):
        s=least_squares(res,np.log(cur),args=(1,w),max_nfev=40,diff_step=1e-4); rep(f'refit curves + op-table weight {w}',np.exp(s.x))
