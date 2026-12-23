# S4 trial: cwalo audio-dsp dsp_harness.py (MIT) on the real RudeTube.vst3, hosted by pedalboard.
import sys,os,json,subprocess,numpy as np
from pedalboard import load_plugin
from pedalboard.io import AudioFile
W='/tmp/claude-0/s/965460109556/scratchpad/replace'; D=W+'/work/hs/'
H=W+'/dl/cwalo__audio-dsp-skills/skills/audio-dsp/scripts/dsp_harness.py'
P='/home/user/gmk-gears/rude_tube_proj_src/dsp/build/plugin/VDLComp_artefacts/Release/VST3/RudeTube.vst3'
def h(*a): 
    r=subprocess.run([sys.executable,'-I',H,*map(str,a)],capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr)
def rd(f):
    with AudioFile(f) as i: return i.read(i.frames),int(i.samplerate)
def wr(f,x,sr):
    with AudioFile(f,'w',sr,x.shape[0],bit_depth=32) as o: o.write(x.astype(np.float32))
def ren(x,sr,bs=512,sched=None,fault=None):
    p=load_plugin(P); x=np.repeat(x[:1],2,0).astype(np.float32)
    if sched is None: y=p(x,sr,buffer_size=bs,reset=True)
    else:
        out=[];i=0;first=True;k=0
        while i<x.shape[1]:
            n=sched[k%len(sched)];k+=1
            out.append(p(x[:,i:i+n],sr,buffer_size=max(sched),reset=first));first=False;i+=n
        y=np.concatenate(out,1)
    y=np.array(y)
    if fault=='click': y[:,y.shape[1]//2]+=0.2
    if fault=='nan': y[:,1000]=np.nan
    return y
if __name__=='__main__':
    p=load_plugin(P); print({k:str(v) for k,v in p.parameters.items()}.keys())
    for sr in (48000,96000):
        for k in ('alias','steps','sine','chaos','broadband'):
            f=f'{D}{k}.wav'; print(h('gen',k,f,'--sr',sr)[0],end=' ')
            x,s=rd(f); wr(f'{D}{k}_o.wav',ren(x,s),s)
        print()
        for k in ('alias','sine','chaos'):
            m={'sine':'clicks'}.get(k,k); a=['measure',m,f'{D}{k}_o.wav']+(['--meta',f'{D}{k}.wav.json'] if k=='alias' else [])
            rc,o=h(*a); print(f'== {sr} {m} rc={rc}\n'+o[:900])
        x,s=rd(D+'broadband.wav'); a=ren(x,s,4096); b=ren(x,s,sched=[61,127,251,509,31,97]); n=min(a.shape[1],b.shape[1])
        wr(D+'b1.wav',a[:,:n],s); wr(D+'b2.wav',b[:,:n],s); rc,o=h('measure','blocksize',D+'b1.wav',D+'b2.wav'); print(f'== {sr} blocksize rc={rc}\n'+o[:600])
    for fl,g,m in (('click','sine','clicks'),('nan','chaos','chaos')):
        x,s=rd(f'{D}{g}.wav'); wr(D+'f.wav',ren(x,s,fault=fl),s); rc,o=h('measure',m,D+'f.wav'); print(f'== planted {fl}: rc={rc} '+o[:300])
