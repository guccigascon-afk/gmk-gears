# stm.py: ivanshyu/safe-tube-model-fit on the kit's 12AX7 CSVs and the project's pentode CSVs
import sys,importlib.util,numpy as np,time
W='/tmp/claude-0/s/965460109556/scratchpad/replace'; K='/home/user/kit-ref/gearmodkit/kit/models/curves/'; C='/home/user/gmk-gears/rude_tube_variants/rude_tube_proj_p1/sources/curves/'
s=importlib.util.spec_from_file_location('f',W+'/dl/ivanshyu_safe-tube-model-fit/fit_utd_model.py'); f=importlib.util.module_from_spec(s); s.loader.exec_module(f)
def rd(p):
    o=[]
    for l in open(p):
        try: o.append([float(x) for x in l.split('#')[0].split(',') if x.strip()])
        except ValueError: pass
    return [x for x in o if x]
d=rd(K+'12AX7_ia_va.csv'); t=time.time(); r=f.fit_koren_triode([(x[2]*1e3,0,x[0],x[1],0) for x in d]); print('triode',{k:v if isinstance(v,str) else round(v,3) for k,v in r.items()},f'{time.time()-t:.1f}s')
print(f".MODEL STM TRIODE (MU={r['mu']:.8g} EX={r['ex']:.8g} KG1={2*r['kg1']:.8g} KP={r['kp']:.8g} KVB={r['kvb']:.8g})",file=open(W+'/work/stm.lib','w'))
from collections import defaultdict
def kp(x,p,q): # kit pentode law, for the shipped card
    return None
for n in ('EF86_curves','6AS6_curves'):
    G=defaultdict(lambda:defaultdict(list))
    for l in open(C+n+'.csv'):
        a=l.split(',')
        if a[0] in('Ia','Ig2') and float(a[3])==0: G[tuple(map(float,a[1:3]))][a[0]].append((float(a[4]),float(a[5])))
    D=[]
    for (vs,vg),q in G.items():
        if len(q['Ig2'])<2 or not q['Ia']: continue
        z=np.array(sorted(q['Ig2']))
        D+=[(i,float(np.interp(v,z[:,0],z[:,1])),vg,v,vs) for v,i in q['Ia'] if z[0,0]<=v<=z[-1,0] and i>0]
    print(n,'paired points',len(D),'curves',len({x[2:3]+x[4:] for x in D}))
    if len(D)<12: continue
    open(W+'/work/stm_pairs.csv','w').write('vg1_v,vg2_v,vg3_v,va_v,ia_a\n'+''.join(f'{x[2]},{x[4]},0,{x[3]},{x[0]/1e3:.6g}\n' for x in D))
    for m,g in (('derk',f.derk_pentode_ia_is),('derke',f.derke_pentode_ia_is)):
        t=time.time(); r=f.fit_derk_pentode(D,m,False); p=[r[k] for k in('mu','ex','kg1','kg2','kp','kvb','A','alpha_s','beta')]
        e=np.array([[abs(q/o-1)*100 for q,o in zip(g(x[3],x[4],x[2],*p,safe=True),x[:2])] for x in D]); print(n,m,'Ia median/max %.2f/%.2f  Ig2 %.2f/%.2f'%(np.median(e[:,0]),e[:,0].max(),np.median(e[:,1]),e[:,1].max()),f'{time.time()-t:.0f}s')
