# joint2.py: joint card into the kit's own spice ac (12 datasheet stages); optuna TPE on the same cost
import sys,subprocess,time,csv,glob,os; sys.path.insert(0,'/tmp/claude-0/s/965460109556/scratchpad/replace/work/ef')
from joint import *
rep('fixture card',P0); a=fit(0,0); rep('Ia+Ig2 only',a); t=time.time(); j=fit(2,.7); tj=time.time()-t; rep('joint',j); print('scipy joint %.1f s'%tj)
D='/tmp/claude-0/s/965460109556/scratchpad/replace/work/ef/'
def card(n,p): open(D+n+'.lib','w').write('* gmk: UNVERIFIED src=trial\n.MODEL EF86 PENTODE ('+' '.join(f'{k}={v:.6g}' for k,v in zip(('MU','EX','KG1','KG2','KP','KVB'),p))+')\n')
card('ia',a); card('joint',j)
h=fit(2,.7,rows=range(0,12,2)); print('fitted on every 2nd table row, error on the others dB',np.round([20*np.log10(stage(h,r)[0]/r[5]) for r in RC[1::2]],2))
h=fit(2,.7,rows=range(6)); print('fitted on the 100k block, error on the 220k block dB',np.round([20*np.log10(stage(h,r)[0]/r[5]) for r in RC[6:]],2))
import optuna; optuna.logging.set_verbosity(40)
def cost(p):
    e=np.abs(ia(p,*IA[:,:3].T)*1e3/IA[:,3]-1); G=[20*np.log10(stage(p,r)[0]/r[5]) for r in RC]; return np.median(e)*100+3*np.sqrt(np.mean(np.square(G)))
def ob(tr):
    p=[tr.suggest_float(n,l,h,log=True) for n,l,h in (('MU',25,50),('EX',1,1.7),('KG1',300,3000),('KG2',1000,10000),('KP',40,500),('KVB',3,40))]
    try: return cost(np.array(p))
    except Exception: return 1e3
t=time.time(); s=optuna.create_study(sampler=optuna.samplers.TPESampler(seed=0,multivariate=True)); s.optimize(ob,n_trials=1500,timeout=60); print('optuna %d trials %.0f s cost %.2f; scipy joint cost %.2f'%(len(s.trials),time.time()-t,s.best_value,cost(j))); rep('optuna best',np.array(list(s.best_params.values())))
