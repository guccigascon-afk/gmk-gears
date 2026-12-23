# closedloop.py: known .MODEL -> ngspice -> noise -> fit -> compare with the noise-free truth (idea: ilo-love7/mosfet-spice-extraction, MIT; no code copied)
import sys,subprocess,re,os,numpy as np
W='/tmp/claude-0/s/965460109556/scratchpad/replace'; D=W+'/work/cl/'; os.makedirs(D,exist_ok=True)
K='/home/user/kit-ref/gearmodkit/kit/tools/fit_curve.py'; N=W+'/kc/d/tools/fit_curve.py'
G=lambda a,b:[(x,y) for x in a for y in b]; v=np.linspace
T={'diode':('D',dict(IS=2.5e-9,N=1.75,RS=.6),[(x,) for x in v(.35,.9,24)]),
'zener':('D',dict(IS=1e-11,N=1.4,RS=2,BV=5.1,IBV=5e-3),[(x,) for x in v(-5.3,-5.0,24)]),
'bjt':('NPN',dict(IS=2e-14,BF=180,IKF=.08,NF=1,RB=20,RE=.3,ISE=5e-14,NE=1.6,VAF=70),G(v(.5,.75,10),(1,5,20))),
'jfet':('NJF',dict(VTO=-2.3,BETA=1.1e-3,LAMBDA=.012),G(v(-1.8,0,8),(5,10,20)))}
def sim(k,typ,par,X):
    two=len(X[0])==1; dev='D1 c 0 M' if two else 'Q1 c b 0 M' if k=='bjt' else 'J1 c b 0 M'
    s=['*',f'.model M {typ} ({par})',dev,'VC c 0 0','VB b 0 0','RB b 0 1e9','.options tnom=27 temp=27 reltol=1e-6 abstol=1e-15','.control']
    for x in X: s+=[f'alter VC={x[-1]:.9g}',f'alter VB={0 if two else x[0]:.9g}','op','print i(vc) i(vb)']
    open(D+'t.cir','w').write('\n'.join(s+['.endc','.end',''])); o=subprocess.run(['ngspice','-b',D+'t.cir'],capture_output=True,text=True).stdout
    return -np.array([float(z) for z in re.findall(r'^i\(v[cb]\) = (\S+)',o,re.M)]).reshape(-1,2)
for k,(typ,p,X) in T.items():
    Y=sim(k,typ,' '.join(f'{a}={b}' for a,b in p.items()),X); nc=2 if k=='bjt' else 1; Y=Y[:,:nc]
    for noise in (0,.015):
        out={'kit':[], 'ngfit2':[]}
        for seed in range(1 if noise==0 else 5):
            rng=np.random.default_rng(seed); Z=Y*(1+noise*rng.standard_normal(Y.shape)); f=D+f'{k}.csv'; np.savetxt(f,np.c_[np.array(X),Z],delimiter=',',fmt='%.9g')
            for nm,prog in (('kit',K),('ngfit2',N)):
                o=subprocess.run([sys.executable,'-I',prog,k,f,'--name','M','--src','synthetic'],capture_output=True,text=True).stdout
                m=re.search(r'\.MODEL M (\w+) \((.*)\)',o,re.I)
                if not m: out[nm].append(None); continue
                q=dict(re.findall(r'(\w+)=(\S+)',m[2])); F=sim(k,typ,m[2],X)[:,:nc]; e=100*abs(F/Y-1)
                out[nm].append((np.median(e),e.max(),{a:100*(float(q[a])/b-1) for a,b in p.items() if a in q and b}))
        for nm,r in out.items():
            g=[x for x in r if x]; 
            if not g: print(k,noise,nm,'NO CARD'); continue
            print(f'{k:6} noise {noise*100:3.1f}% {nm:6} fits {len(g)}/{len(r)} curve err vs truth: median {np.median([x[0] for x in g]):6.2f}% worst {max(x[1] for x in g):7.2f}% | worst param err % '+' '.join(f'{a} {max((x[2][a] for x in g),key=abs):+.1f}' for a in g[0][2]))
