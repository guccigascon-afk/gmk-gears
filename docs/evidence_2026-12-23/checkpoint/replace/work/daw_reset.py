# daw_reset.py: same question in DawDreamer: render noise, loud square, noise with the SAME plugin instance
import sys,numpy as np,dawdreamer as d
s=48000; r=np.random.default_rng(0); x=(.4*r.uniform(-1,1,(1,s))).astype(np.float32).repeat(2,0)
def go(g):
    e=d.RenderEngine(s,512); p=e.make_plugin_processor('p',sys.argv[1]); b=e.make_playback_processor('i',x); e.load_graph([(b,[]),(p,['i'])]); e.render(1.); a=e.get_audio().copy()
    q=np.ones((2,s),np.float32)*np.float32(g)*np.sign(np.sin(np.arange(s)*.05)).astype(np.float32); b.set_data(q); e.render(1.); b.set_data(x); e.render(1.); c=e.get_audio()[0]; a=a[0]
    L=min(range(-170,171),key=lambda L: float(np.abs(a[20000:30000]-c[20000+L:30000+L]).max())); D=np.abs(a[200:40000]-c[200+L:40000+L]); print('dawdreamer square',g,'lag',L,{t:float('%.2g'%D[int(t*s):int(t*s)+2400].max()) for t in (0,.05,.1,.3,.6)})
for g in (0.,.4,.9): go(g)
