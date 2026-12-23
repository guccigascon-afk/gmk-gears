import sys; sys.path.insert(0,'/tmp/claude-0/s/965460109556/scratchpad/replace/work')
import ngfit2 as g, numpy as np, time
src=open(g.__file__).read()
for step in ('1e-4','1e-3','1e-2'):
  for tol in ('reltol=1e-6','reltol=1e-9 vntol=1e-9'):
    ns={'__name__':'x'}; exec(src.replace('diff_step=1e-4','diff_step='+step).replace('reltol=1e-6',tol),ns)
    for m in ('BC547B','2N5089','2N4401','2N3904'):
        d=np.loadtxt([l for l in open(f'/tmp/claude-0/s/965460109556/scratchpad/replace/kc/a/models/curves/{m}_vbe_hfe.csv') if l[0].isdigit()],delimiter=','); t=time.time(); c,a,b=ns['fit']('bjt',d); print(step,tol,m,'%.2f/%.2f %.1fs'%(b,a,time.time()-t))
