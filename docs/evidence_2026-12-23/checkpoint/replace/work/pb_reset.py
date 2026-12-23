# pb_reset.py: does stop/start at the same sample rate clear RudeTube's state?
import sys,numpy as np; from pedalboard import load_plugin
s=48000; r=np.random.default_rng(0); x=(.4*r.uniform(-1,1,(1,s))).astype(np.float32).repeat(2,0); loud=np.ones((2,s),np.float32)*np.float32(.9)*np.sign(np.sin(np.arange(s)*.05)).astype(np.float32)
def m(a,b): return float(abs(a-b).max())
p=load_plugin(sys.argv[1]); a=p(x,s,reset=True); p(loud,s,reset=True); b=p(x,s,reset=True); print('fresh vs after loud signal + release/prepare, same rate: %.3g'%m(a,b),' after 100 ms: %.3g'%m(a[:,4800:],b[:,4800:]))
p(loud,s,reset=True); p(x[:,:4410],44100,reset=True); c=p(x,s,reset=True); print('same, but the rate changed to 44100 and back: %.3g'%m(a,c))
