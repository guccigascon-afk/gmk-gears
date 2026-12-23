# joint.py: EF86 Koren pentode card (kit law) fitted to Ia only, then to Ia + the Mullard RC-stage table (gain + Ik). scipy.
import csv,numpy as np,sys
from scipy.optimize import least_squares,brentq
C='/home/user/kit-ref/gearmodkit/fixtures/ef86_curve/EF86_curves.csv'
R=[r for r in csv.DictReader(l for l in open(C) if l[0]!='#')]
g=lambda q:np.array([[float(r['vg2_v']),float(r['vg1_v']),float(r['va_v'] or 'nan'),float(r['current_ma'])] for r in R if r['quantity']==q]); IA=g('Ia'); IA=IA[IA[:,3]>.05]; I2=g('Ig2')
RC=np.array([[400,100,3.3,.39,1,124,330],[350,100,2.85,.39,1,120,330],[300,100,2.45,.39,1,116,330],[250,100,2.05,.39,1,112,330],[200,100,1.65,.39,1,106,330],[150,100,1.0,.47,1.5,95,330],[400,220,1.55,1,2.2,200,680],[350,220,1.4,1,2.2,196,680],[300,220,1.1,1,2.2,188,680],[250,220,.9,1,2.2,180,680],[200,220,.75,1,2.2,170,680],[150,220,.55,1,2.7,150,680]])
def ia(p,g2,g1,a): mu,ex,k1,k2,kp,kv=p; x=kp*(1/mu+g1/g2); e=g2/kp*np.logaddexp(0,x); return e**ex/k1*np.arctan(a/kv)
def ig(p,g2,g1): mu,ex,k1,k2,kp,kv=p; return np.maximum(g2/mu+g1,0)**ex/k2
def stage(p,r):   # DC solve (V, A), then small-signal gain: Rk bypassed, Rg2 decoupled, Ra || next grid resistor || rp
    vb,ra,_,rg,rk,_,rn=r; ra,rk,rn=ra*1e3,rk*1e3,rn*1e3; rg*=1e6
    def g2k(vk): # screen voltage to cathode for cathode at vk
        f=lambda v: vb-rg*ig(p,v,-vk)-vk-v
        return brentq(f,1e-3,vb)
    def aa(vk,g2):
        f=lambda v: vb-ra*ia(p,g2,-vk,v)-vk-v
        return brentq(f,-1e-9,vb) if f(0)>0 else 0
    h=lambda vk: (lambda s: ia(p,s,-vk,aa(vk,s))+ig(p,s,-vk)-vk/rk)(g2k(vk))
    vk=brentq(h,1e-4,vb*.2); s=g2k(vk); a=aa(vk,s); d=1e-3; gm=(ia(p,s,-vk+d,a)-ia(p,s,-vk-d,a))/2/d; go=(ia(p,s,-vk,a+d)-ia(p,s,-vk,a-d))/2/d
    return gm/(1/ra+1/rn+go),vk/rk*1e3,s,a,vk
P0=np.array([41.06,1.07,647.3,2469,216.3,12.15])
def rep(n,p):
    e=np.abs(ia(p,*IA[:,:3].T)*1e3/IA[:,3]-1)*100; e2=np.abs(ig(p,I2[:,0],I2[:,1])*1e3/I2[:,3]-1)*100; S=[stage(p,r) for r in RC]; G=np.array([20*np.log10(s[0]/r[5]) for s,r in zip(S,RC)]); K=np.array([(s[1]/r[2]-1)*100 for s,r in zip(S,RC)])
    print(f'{n}: Ia median {np.median(e):.2f} max {e.max():.1f} % | Ig2 median {np.median(e2):.1f} % | gain error {G.min():+.2f}..{G.max():+.2f} dB rms {np.sqrt((G**2).mean()):.2f} | Ik error {K.min():+.0f}..{K.max():+.0f} %'); print('   ',' '.join(f'{x:.5g}' for x in p)); return S
def fit(wg,wk,rows=range(12),w2=.3):
    def f(q):
        p=np.exp(q); o=[ia(p,*IA[:,:3].T)*1e3/IA[:,3]-1, w2*(np.log(ig(p,I2[:,0],I2[:,1])*1e3+.02)-np.log(I2[:,3]+.02))]
        if wg:
            try: S=[stage(p,RC[i]) for i in rows]; o+=[wg*np.log([s[0]/RC[i][5] for s,i in zip(S,rows)]),wk*np.log([s[1]/RC[i][2] for s,i in zip(S,rows)])]
            except Exception: o+=[np.full(2*len(rows),3.)]
        return np.concatenate(o)
    best=None
    for s in (P0,np.array([38,1.35,750,4500,120,20.]),np.array([34,1.5,1250,8000,60,10.])):
        r=least_squares(f,np.log(s),loss='soft_l1',f_scale=.05,max_nfev=120)
        if best is None or r.cost<best.cost: best=r
    return np.exp(best.x)
if __name__=='__main__':
    print('points',len(IA),len(I2)); rep('fixture card',P0); a=fit(0,0); rep('fit Ia+Ig2',a)
    for w in (.5,2,6): S=rep(f'joint, gain weight {w}',fit(w,w/3))
    h=fit(2,.7,rows=range(6)); G=[20*np.log10(stage(h,r)[0]/r[5]) for r in RC]; print('held-out test: fitted on the 100k rows only; error on the 220k rows dB',np.round(G[6:],2))
