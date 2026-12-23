import sys; sys.path.insert(0,'/tmp/claude-0/s/965460109556/scratchpad/replace/work')
from s4_harness import *
s=48000; x,_=rd(D+'bb.wav'); x=np.repeat(x[:1,:48000],2,0)
def calls(sizes,first_reset=True):
    p=load_plugin(P); o=[];i=0;k=0
    while i<x.shape[1]:
        n=sizes[k%len(sizes)];k+=1; o.append(p(x[:,i:i+n],s,buffer_size=8192,reset=(first_reset and i==0))); i+=n
    return np.concatenate(o,1)
A=calls([48000]); 
def best(a,b):
    n=min(a.shape[1],b.shape[1]); return min((float(np.abs(a[0,2000:n-2000]-b[0,2000+L:n-2000+L]).max()),L) for L in range(-200,200))
B=calls([512]); C=calls([512]); print('chunk 512 twice',best(B,C)); print('one vs 512',best(A,B)); print('512 vs 1024',best(B,calls([1024]))); print('512 vs 61/127/251',best(B,calls([61,127,251])))
L=best(A,B)[1]; e=np.abs(A[0,2000:46000]-B[0,2000+L:46000+L]); print('err per 512 block',[round(float(e[i:i+512].max()),4) for i in range(0,8192,512)]); print('worst offset in block', np.bincount((2000+L+np.argsort(e)[-200:])%512,minlength=512).argsort()[-5:])
