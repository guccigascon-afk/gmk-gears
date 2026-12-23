import numpy as np,sys
def sp(fn,fs):
    y=np.fromfile(fn); n=len(y); w=np.blackman(n); S=np.abs(np.fft.rfft(y*w))/w.sum()*2; return np.arange(len(S))*fs/n,S
def rep(fn,fs):
    f,S=sp(fn,fs); ref=S[np.abs(f-15000)<40].max(); d=lambda x:20*np.log10(x/ref+1e-20)
    m=(f>20)&(f<20000)&(np.abs(f-15000)>200); o=np.argsort(-S*m)[:1]
    band=np.sqrt((S[m]**2).sum()/1.7)
    nyq=(f>40000)&(f<48000)
    print(f'{fn:18s} fund {20*np.log10(ref):.3f} dBV | in 20 Hz-20 kHz without fundamental: total {d(band):.1f} dBc, worst line {d(S[o[0]]):.1f} at {f[o[0]]:.0f} Hz | 30k {d(S[np.abs(f-30000)<40].max()):.1f} 45k {d(S[np.abs(f-45000)<40].max()):.1f}')
for a in sys.argv[1:]: rep(a,float(a.split('_')[1].rstrip('b.in')))
