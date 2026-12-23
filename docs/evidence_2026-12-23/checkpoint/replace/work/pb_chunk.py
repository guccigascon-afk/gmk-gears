# pb_chunk.py: pedalboard: is the chunk difference the 79 samples of silence it feeds to flush latency when reset=True?
import sys,numpy as np; from pedalboard import load_plugin
s=48000; r=np.random.default_rng(0); t=np.arange(s)/s; x=(.4*np.sin(2*np.pi*220*t)*(np.sin(2*np.pi*3*t)>0)+.05*r.standard_normal(s)).astype(np.float32); x=np.stack([x,x])
def ch(sizes,first,sig=x):
    p=load_plugin(sys.argv[1]); o=[];i=k=0
    while i<sig.shape[1]: n=sizes[k%len(sizes)]; k+=1; o.append(p(sig[:,i:i+n],s,buffer_size=8192,reset=first and i==0)); i+=n
    return np.concatenate(o,1)
one=ch([s],True)
def cmp(n,b,ref=one):
    m,L=min((float(abs(ref[0,3000:40000]-b[0,3000+L:40000+L]).max()),L) for L in (0,79)); print(f'{n:44} lag {L} max diff {m:.3g}')
for z in (512,1024): cmp(f'chunks {z}, first reset=True',ch([z],True)); cmp(f'chunks {z}, all reset=False',ch([z],False))
cmp('growing chunks 61/127/251, all reset=False',ch([61,127,251],False)); cmp('shrinking chunks 251/127/61, all reset=False',ch([251,127,61],False))
z=np.insert(x,[512]*79,0,axis=1); cmp('one call, 79 zeros inserted at sample 512, vs chunks 512 reset=True',ch([z.shape[1]],True,z),np.pad(ch([512],True),((0,0),(0,200))))
