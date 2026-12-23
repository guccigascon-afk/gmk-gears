import sys,time,numpy as np
from pedalboard import load_plugin
t=time.time(); p=load_plugin(sys.argv[1]); print('loaded',p.name,'%.1fs'%(time.time()-t),len(p.parameters),'params',list(p.parameters)[:12])
fs=48000; n=fs*2; f=1000; x=(10**(-12/20)*np.sin(2*np.pi*f*np.arange(n)/fs)).astype('f4'); y=p.process(np.vstack((x,x)),fs,buffer_size=512,reset=True)
s=y[0][fs//2:fs//2+fs].astype(float); w=np.hanning(len(s)); X=abs(np.fft.rfft(s*w)); H=[X[f*k-2:f*k+3].max() for k in range(1,10)]
print('out rms dB %.3f'%(20*np.log10(np.sqrt((s**2).mean()))),'H2..H5 dBc',np.round(20*np.log10(np.array(H[1:5])/H[0]),1))
import scipy.io.wavfile as wv; wv.write('pb_in.wav',fs,x); wv.write('pb_out.wav',fs,y[0].astype('f4'))
