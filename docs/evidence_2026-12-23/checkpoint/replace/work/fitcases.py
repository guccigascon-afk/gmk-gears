# fitcases.py: the fit cases of the kit selftest + every bundled curve + zener + 0-current row + odd names, on kit copies a (original) and b (patched)
import subprocess,sys,os,re,tempfile,time
W='/tmp/claude-0/s/965460109556/scratchpad/replace/kc/'; t=tempfile.mkdtemp(); C=[]
def csv(n,s): open(f'{t}/{n}','w').write(s); return f'{t}/{n}'
C+=[('bjt1 VAF lock','bjt',csv('bjt1.csv','vbe_v,vce_v,ic_a,ib_a\n0.6,4.0,0.1,1e-3\n0.7,4.0,1.0,1e-2\n1.0,4.0,5.0,0.15\n'),'N',lambda o:'VAF=100' in o),
('jfet1 LAMBDA lock','jfet',csv('j1.csv','vgs_v,vds_v,id_a\n0,15,10e-3\n-1,15,4.4e-3\n-2,15,1.1e-3\n'),'N',lambda o:'LAMBDA=0.01' in o),
('pnp positive','bjt',csv('pn.csv','vbe_v,vce_v,ic_a\n0.65,5,1e-3\n0.72,5,1e-2\n0.79,5,1e-1\n'),'P',lambda o:'PNP' in o and 'max_rel_err' in o),
('pjf positive','jfet',csv('pj.csv','vgs_v,vds_v,id_a\n0,15,7.1875e-3\n0.5,15,4.6e-3\n1,15,2.5875e-3\n1.5,15,1.15e-3\n0,10,6.875e-3\n0.5,10,4.4e-3\n'),'P',lambda o:float(re.search(r'max_err=([\d.]+)',o)[1])<1),
('zero-current row','diode',csv('z0.csv','v,i\n0,0\n0.5,1e-4\n0.6,1e-3\n0.7,1e-2\n'),'N',lambda o:'.MODEL' in o),
('zener synthetic','zener','/tmp/claude-0/s/965460109556/scratchpad/replace/work/zener.csv','N',lambda o:'BV=' in o)]
K={'if_vf':'diode','vbe_hfe':'bjt','id_vgs':'jfet'}; cd=W+'a/models/curves/'; lib=open(W+'a/models/audio_std.lib').read()
for f in sorted(os.listdir(cd)):
    m,_,s=f[:-4].partition('_')
    if s in K: C.append((m,K[s],cd+f,'P' if re.search(r'(?im)^\.model\s+'+re.escape(m)+r'\s+(PNP|PJF)',lib) else 'N',lambda o:'.MODEL' in o))
print('case | original: ok, ngspice max/median, s | patched')
for n,k,f,p,chk in C:
    r=[]
    for v in 'ab':
        t0=time.time(); q=subprocess.run([sys.executable,'-I',W+v+'/tools/fit_curve.py',k,f.replace('/kc/a/','/kc/'+v+'/'),'--name','X1','--src','t','--pol',p,'--verify-spice'],capture_output=True,text=True); o=q.stdout+q.stderr
        g=re.search(r'# max_rel_err = ([\d.]+)% \| median_rel_err = ([\d.]+)',o); 
        try: good=q.returncode==0 and chk(o)
        except Exception as e: good=False
        r.append(f"{'PASS' if good else 'FAIL'} {g[1]+'/'+g[2] if g else o.strip()[-90:]} {time.time()-t0:.1f}s")
    print(n,'|',' | '.join(r),flush=True)
