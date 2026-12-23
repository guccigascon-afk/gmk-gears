# bench.py BIN...: interleaved wall time (best of R rounds), null against h_truth
import subprocess,sys,re,numpy as np,os
os.chdir('/tmp/claude-0/s/965460109556/scratchpad/replace/simd'); B=sys.argv[1:]; P=[('0','1000','-18'),('0','15000','0'),('5','15000','0')]; N='12000'; R=5
def run(b,p,out='-',reps='2'):
    e=subprocess.run(['./'+b,*p,N,out,'sine','0.5',reps,'2'],capture_output=True,text=True).stderr; m=re.search(r'spl ([\d.]+).*solve ([\d.]+) fails (\d+)',e); return float(m[1]),m[2],m[3]
t={(b,p):1e9 for b in B for p in P}; inf={}
for r in range(R):
    for p in P:
        for b in B: a=run(b,p); t[b,p]=min(t[b,p],a[0]); inf[b,p]=a[1:]
null={}
for p in P:
    run('h_truth',p,'/tmp/t.f32','1'); T=np.fromfile('/tmp/t.f32','<f4').reshape(-1,2)[4800:]
    for b in B: run(b,p,'/tmp/b.f32','1'); X=np.fromfile('/tmp/b.f32','<f4').reshape(-1,2)[4800:]; null[b,p]=max(20*np.log10(np.sqrt(np.mean((X[:,c]-T[:,c])**2))/np.sqrt(np.mean(T[:,c]**2))+1e-15) for c in (0,1))
print('load',open('/proc/loadavg').read()[:14]); print('bin'.ljust(16),*['cfg%s %sHz %sdB'%p for p in P],sep=' | ')
for b in B: print(b.ljust(16),*['%6.2f us null %7.1f it %s f%s'%(t[b,p],null[b,p],*inf[b,p]) for p in P],sep=' | ')
