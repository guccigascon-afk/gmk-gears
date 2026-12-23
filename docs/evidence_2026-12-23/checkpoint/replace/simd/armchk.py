import subprocess,numpy as np,os
os.chdir('/tmp/claude-0/s/965460109556/scratchpad/replace/simd'); Q='../dl/qemu_deb/x/usr/bin/qemu-aarch64-static'
for p in (('0','1000','-18'),('0','15000','0'),('5','15000','0')):
    f={}
    for n,c in (('truth',['./h_truth']),('x86v2',['./x_g++_hand']),('armv2',[Q,'./h_arm_v2']),('armbase',[Q,'./h_arm_base'])):
        e=subprocess.run(c+[*p,'6000','/tmp/o.f32','sine','0.5','1','2'],capture_output=True,text=True).stderr.strip(); f[n]=np.fromfile('/tmp/o.f32','<f4').reshape(-1,2)[4800:].copy(); print(p,n,e)
    T=f['truth']
    for n in ('x86v2','armv2','armbase'): print('   null vs truth',n,'%.1f dB'%max(20*np.log10(np.linalg.norm(f[n][:,c]-T[:,c])/np.linalg.norm(T[:,c])+1e-15) for c in (0,1)))
