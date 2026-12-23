# pb_recover.py: what remains after stop/start at the same rate? lag search first, then difference per window
import sys,numpy as np; from pedalboard import load_plugin
s=48000; r=np.random.default_rng(0); N=6*s; x=(.4*r.uniform(-1,1,(1,N))).astype(np.float32).repeat(2,0)
def lagcmp(n,a,b):
    a,b=a[0],b[0]; m=min(len(a),len(b)); L=min(range(-170,171),key=lambda L: float(np.abs(a[200000:210000]-b[200000+L:210000+L]).max()))
    d=np.array([a[i]-b[i+L] if 0<=i+L<m else 0 for i in range(m)]); print(n,'lag',L,{t:float('%.2g'%abs(d[int(t*s):int(t*s)+2400]).max()) for t in (0,.05,.1,.3,.6,1,2,4)})
for g in (.0,.4,.9):
    loud=np.ones((2,s),np.float32)*np.float32(g)*np.sign(np.sin(np.arange(s)*.05)).astype(np.float32)
    p=load_plugin(sys.argv[1]); a=p(x,s,reset=True); p(loud,s,reset=True); b=p(x,s,reset=True); c=p(x,s,reset=True); print('latency',p.reported_latency_samples if hasattr(p,'reported_latency_samples') else '?',a.shape,b.shape); lagcmp(f'pedalboard, square {g}: run1 vs run after',a,b); lagcmp('   that run vs one more',b,c)
