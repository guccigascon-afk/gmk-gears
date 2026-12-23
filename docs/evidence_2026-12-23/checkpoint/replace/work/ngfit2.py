"""Generic fitter v2: ngspice is the device model, scipy moves the .MODEL parameters. diode|zener|bjt|jfet, N|P."""
import os,re,subprocess,sys,tempfile,numpy as np
from scipy.optimize import least_squares
SPEC={'diode':(('D','D'),'D1 c 0 M',[('IS',1e-9,1e-16,1e-2,1),('N',1.5,.5,5,0),('RS',.5,1e-6,100,0)]),
'zener':(('D','D'),'D1 c 0 M',[('IS',1e-11,1e-16,1e-4,1),('N',1.5,.5,5,0),('RS',1,1e-6,100,0),('BV',5,.8,200,0),('IBV',3e-3,1e-6,1,1)]),
'bjt':(('NPN','PNP'),'Q1 c b 0 M',[('IS',1e-14,1e-18,1e-9,1),('BF',200,10,2000,0),('IKF',.1,1e-4,20,1),('NF',1,.98,2,0),('RB',10,.05,500,0),('RE',.5,.005,20,0),('ISE',1e-13,1e-18,1e-8,1),('NE',1.5,1.1,3,0),('VAF',100,20,1000,0)]),
'jfet':(('NJF','PJF'),'J1 c b 0 M',[('VTO',-2,-12,-.1,0),('BETA',1e-3,1e-6,.1,1),('LAMBDA',.01,0,.2,0)])}
def fit(kind,d,pol='N',t=27.0):
    typ,dev,P=SPEC[kind]; typ=typ[pol=='P']; two=kind in('diode','zener')
    vb,vc,cur=(0*d[:,0],d[:,0],d[:,1:2]) if two else (d[:,0],d[:,1],d[:,2:])
    cur=np.maximum(abs(cur),1e-18)
    if pol=='P' and vc.max()>0: vb,vc=(-abs(vb) if kind=='bjt' else abs(vb)),-abs(vc)
    P=[(n,float(-np.median(vc[vc<0])) if n=='BV' else x,lo,hi,l) for n,x,lo,hi,l in P]
    fixed=''
    if not two and np.ptp(vc)<.5: fixed=' '.join(f'{p[0]}={p[1]}' for p in P if p[0] in('VAF','LAMBDA')); P=[p for p in P if p[0] not in('VAF','LAMBDA')]
    L=lambda v,p: np.log10(v) if p[4] else v
    vals=lambda x:' '.join(f'{p[0]}={10**q if p[4] else q:.8g}' for q,p in zip(x,P))+' '+fixed
    with tempfile.TemporaryDirectory() as td:
        def sim(x):
            s=['*',f'.model M {typ} ({vals(x)})',dev,'VC c 0 0','VB b 0 0','RB b 0 1e9',f'.options tnom={t} temp={t} reltol=1e-6 abstol=1e-15','.control']
            for a,b in zip(vb,vc): s+=[f'alter VB={a:.8g}',f'alter VC={b:.8g}','op','print i(vc) i(vb)']
            f=os.path.join(td,'a.cir'); open(f,'w').write('\n'.join(s+['.endc','.end','']))
            o=subprocess.run(['ngspice','-b',f],capture_output=True,text=True,timeout=60).stdout
            v=np.array([float(z) for z in re.findall(r'^i\(v[cb]\) = (\S+)',o,re.M)]).reshape(-1,2)
            if len(v)!=len(vc): raise SystemExit('FAIL ngspice gave no value at some points')
            return np.maximum(abs(v[:,:cur.shape[1]]),1e-18)
        r=least_squares(lambda x:np.log10(sim(x)/cur).ravel(),[L(p[1],p) for p in P],bounds=([L(p[2],p) for p in P],[L(p[3],p) for p in P]),x_scale='jac',diff_step=1e-3)
        e=abs(sim(r.x)/cur-1)[:,0]*100
    return f'{typ} ({vals(r.x).strip()})',float(np.median(e)),float(e.max())
if __name__=='__main__':
    d=np.loadtxt([l for l in open(sys.argv[2]) if l[0].isdigit() or l[0]=='-'],delimiter=',')
    c,m,x=fit(sys.argv[1],d,*sys.argv[4:5]); print(f'* median {m:.2f} max {x:.2f}\n.MODEL {sys.argv[3]} {c}')
