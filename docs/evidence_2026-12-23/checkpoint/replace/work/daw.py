# daw.py: RudeTube.vst3 in DawDreamer (GPL-3, run only): same input, several host block sizes, fresh engine each time
import sys,numpy as np,dawdreamer as d
V=sys.argv[1]; s=48000; r=np.random.default_rng(0); t=np.arange(s)/s; x=(.4*np.sin(2*np.pi*220*t)*(np.sin(2*np.pi*3*t)>0)+.05*r.standard_normal(s)).astype(np.float32); x=np.stack([x,x])
def run(bs,twice=False):
    e=d.RenderEngine(s,bs); p=e.make_plugin_processor('p',V); b=e.make_playback_processor('i',x); e.load_graph([(b,[]),(p,['i'])]); e.render(1.0); a=e.get_audio().copy()
    if twice: e.render(1.0); return a,e.get_audio().copy(),p.get_latency_samples()
    return a
A,A2,L=run(512,True); print('latency',L,'peak',abs(A).max()); print('second render, same engine: max diff',abs(A2-A).max())
for b in (512,1,17,32,61,64,127,257,1024,4096):
    B=run(b); n=min(A.shape[1],B.shape[1]); e=abs(A[:,:n]-B[:,:n]); print('block',b,'max diff vs 512: %.3g'%e.max(),'after 2000 samples %.3g'%e[:,2000:].max())
