import subprocess,re
def run(card,dev,pts):
    s=['*',card,dev,'VC c 0 0','VB b 0 0','RX b 0 1e9','.options tnom=27 temp=27','.control']
    for a,b in pts: s+=[f'alter VB={a}',f'alter VC={b}','op','print i(vc) i(vb)']
    open('syn.cir','w').write('\n'.join(s+['.endc','.end','']))
    o=subprocess.run(['ngspice','-b','syn.cir'],capture_output=True,text=True).stdout
    return [float(z) for z in re.findall(r'^i\(v[cb]\) = (\S+)',o,re.M)]
vs=[.5,.6,.65,.7,.75,.8,-5.0,-5.3,-5.5,-5.6,-5.65,-5.7]
r=run('.model M D (IS=1e-14 N=1.05 RS=3 BV=5.6 IBV=5e-3)','D1 c 0 M',[(0,v) for v in vs])[::2]
open('zener.csv','w').write('# method=table\nv_v,i_a\n'+''.join(f'{v},{-i:.6e}\n' for v,i in zip(vs,r)))
p=[(b,c) for c in(1,5,20) for b in(.58,.62,.66,.70,.74)]
r=run('.model M NPN (IS=2e-14 BF=250 VAF=60 IKF=0.2 NF=1.01 RB=20 RE=.3 ISE=3e-14 NE=1.6)','Q1 c b 0 M',p)
open('bjtm.csv','w').write('# method=table\nvbe_v,vce_v,ic_a,ib_a\n'+''.join(f'{b},{c},{-r[2*i]:.6e},{-r[2*i+1]:.6e}\n' for i,(b,c) in enumerate(p)))
