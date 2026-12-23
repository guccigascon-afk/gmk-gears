# batchcmp.py: curve-check on a triode/diode/zener/bjt/jfet, unmodified kit vs batched copy: same numbers? how fast?
import subprocess,time,re,sys,os,numpy as np
W='/tmp/claude-0/s/965460109556/scratchpad/replace'; D=W+'/work/bt/'; os.makedirs(D,exist_ok=True)
v=lambda a,b,n:np.linspace(a,b,n)
C={'diode':(['.MODEL M D (IS=2.5n N=1.75 RS=0.6)'],[(x,2.5e-9*np.exp(x/.0453)) for x in v(.3,.8,50)],[]),
'zener':(['.MODEL M D (IS=1e-14 N=1 BV=5.1 IBV=5m RS=2)'],[(-x,-5e-3*np.exp((x-5.1)/.05)) for x in v(4.9,5.1,50)],[]),
'bjt':(['.MODEL M NPN (IS=1e-14 BF=200 VAF=80)'],[(a,b,1e-14*np.exp(a/.02585),1e-14*np.exp(a/.02585)/200) for a in v(.5,.7,10) for b in v(1,20,5)],[]),
'bjtP':(['.MODEL M PNP (IS=1e-14 BF=200 VAF=80)'],[(a,b,1e-14*np.exp(a/.02585),1e-14*np.exp(a/.02585)/200) for a in v(.5,.7,10) for b in v(1,20,5)],['--pol','P']),
'jfet':(['.MODEL M NJF (VTO=-2 BETA=1m LAMBDA=.01)'],[(a,b,1e-3*(a+2)**2) for a in v(-1.5,0,10) for b in v(3,20,5)],[]),
'triode':(['.MODEL M TRIODE (MU=100 EX=1.4 KG1=1060 KP=600 KVB=300)'],[(a,b,1e-3) for a in v(-2,0,10) for b in v(100,300,5)],[])}
def run(k,c,d,m,x):
    t=time.time(); r=subprocess.run([sys.executable,'-I',f'{W}/kc/{k}/tools/gmk.py','curve-check',c,'M',d,'--kind',m,'--max-err','1e9','--out','-',*x],capture_output=True,text=True); return r.returncode,r.stdout+r.stderr,time.time()-t
for n,(c,d,x) in C.items():
    open(D+n+'.lib','w').write(c[0]+'\n'); np.savetxt(D+n+'.csv',d,delimiter=',',fmt='%.6g'); a=run('a',D+n+'.lib',D+n+'.csv',n.replace('P',''),x); b=run('c',D+n+'.lib',D+n+'.csv',n.replace('P',''),x)
    A,B=a[1].replace('/kc/a/','/'),b[1].replace('/kc/c/','/'); pts=len(re.findall(r'%$',A,re.M)); print(f'{n:7} {pts} point lines, rc {a[0]}/{b[0]} identical text: {A==B}  {a[2]:.2f}s -> {b[2]:.2f}s', '' if A==B else [l for l in zip(A.splitlines(),B.splitlines()) if l[0]!=l[1]][:2])
