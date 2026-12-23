"""Generic fitter: ngspice itself is the device model; scipy moves the .MODEL parameters."""
import sys,subprocess,tempfile,os,re,time,numpy as np
from scipy.optimize import least_squares
SPEC={ # kind: (card type, device line, [(param,x0,lo,hi,log)])
'diode':('D','D1 c 0 M',[('IS',1e-9,1e-16,1e-2,1),('N',1.5,.5,5,0),('RS',.5,1e-6,100,0)]),
'bjt':('NPN','Q1 c b 0 M',[('IS',1e-14,1e-18,1e-9,1),('BF',200,10,2000,0),('IKF',.1,1e-4,20,1),('NF',1,.98,2,0),('RB',10,.05,500,0),('RE',.5,.005,20,0),('ISE',1e-13,1e-18,1e-8,1),('NE',1.5,1.1,3,0)]),
'jfet':('NJF','J1 c b 0 M',[('VTO',-2,-12,-.1,0),('BETA',1e-3,1e-6,.1,1)])}
def main(kind,csv,pol='N'):
    typ,dev,P=SPEC[kind]; d=np.loadtxt([l for l in open(csv) if l[0].isdigit() or l[0]=='-'],delimiter=',')
    if kind=='diode': vb,vc,cur=0*d[:,0],d[:,0],d[:,1:2]
    else: vb,vc,cur=d[:,0],d[:,1],d[:,2:]
    if pol=='P': vb,vc,typ=-vb if vb.max()>0 and vc.max()<0 else vb,vc,{'NPN':'PNP','NJF':'PJF'}[typ]
    cur=abs(cur); td=tempfile.mkdtemp(); n=[0]
    val=lambda x:[10**q if p[4] else q for q,p in zip(x,P)]
    def sim(x):
        n[0]+=1
        c=' '.join(f'{p[0]}={v:.10g}' for p,v in zip(P,val(x)))
        s=['*',f'.model M {typ} ({c} {"VAF=100" if kind=="bjt" else ""})',dev,'VC c 0 0','VB b 0 0','.option tnom=27 temp=27 reltol=1e-6 abstol=1e-15','.control']
        for a,b in zip(vb,vc): s+=[f'alter VB={a:.8g}',f'alter VC={b:.8g}','op','print i(vc) i(vb)']
        open(td+'/a.cir','w').write('\n'.join(s+['.endc','.end','']))
        o=subprocess.run(['ngspice','-b',td+'/a.cir'],capture_output=True,text=True,timeout=60).stdout
        v=np.array([float(z) for z in re.findall(r'^i\(v[cb]\) = (\S+)',o,re.M)]).reshape(-1,2)
        return np.maximum(abs(v[:,:cur.shape[1]]),1e-18)
    r=least_squares(lambda x:np.log10(sim(x)/cur).ravel(),[np.log10(p[1]) if p[4] else p[1] for p in P],bounds=([np.log10(p[2]) if p[4] else p[2] for p in P],[np.log10(p[3]) if p[4] else p[3] for p in P]),x_scale='jac',diff_step=1e-4)
    e=abs(sim(r.x)/cur-1)[:,0]*100
    print(f'* ngfit median {np.median(e):.2f} max {e.max():.2f} sims {n[0]}')
    print(f'.MODEL {sys.argv[3]} {typ} ('+' '.join(f'{p[0]}={v:.5g}' for p,v in zip(P,val(r.x)))+(' VAF=100' if kind=='bjt' else '')+')')
t=time.time(); main(sys.argv[1],sys.argv[2],*(sys.argv[4:5])); print(f'* {time.time()-t:.1f}s')
