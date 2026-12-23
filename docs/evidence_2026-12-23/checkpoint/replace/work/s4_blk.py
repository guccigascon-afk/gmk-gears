import sys; sys.path.insert(0,'/tmp/claude-0/s/965460109556/scratchpad/replace/work')
from s4_harness import *
sr=48000; x,s=rd(D+'broadband.wav') if False else (None,None)
h('gen','broadband',D+'bb.wav','--sr',sr); x,s=rd(D+'bb.wav'); x=x[:,:96000]
ref=ren(x,s,4096); rep=ren(x,s,4096)
db=lambda a,b:20*np.log10(np.abs(a-b).max()+1e-12)
print('repeat same size',db(ref,rep))
for bs in (32,61,64,127,512,1024): y=ren(x,s,bs); print('one call, buffer',bs,y.shape,round(db(ref,y),1),'dBFS')
p=load_plugin(P); print('latency',getattr(p,'reported_latency_samples',None))
o=[p(np.repeat(x[:1],2,0)[:,i:i+512],s,buffer_size=512,reset=(i==0)) for i in range(0,4096*4,512)]
print('chunk calls return lengths',[a.shape[1] for a in o][:6]); y=np.concatenate(o,1); 
for L in range(0,1200): 
    pass
n=y.shape[1]; print('chunked calls vs ref, best lag', min((db(ref[:,300:n-1300],y[:,300+L:n-1300+L]),L) for L in range(-300,1200)) )
