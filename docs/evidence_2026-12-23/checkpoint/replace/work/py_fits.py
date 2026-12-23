import sys,ast,numpy as np
D,csv,lmdir,gleb=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
d=np.loadtxt(csv,delimiter=',',skiprows=sum(1 for l in open(csv) if not (l[0].isdigit() or l[0]=='-')))
vg,va,ia=d.T
def card(n,mu,ex,kg,kp,kvb): print(f'.MODEL {n} TRIODE (MU={mu:.8g} EX={ex:.8g} KG1={kg:.8g} KP={kp:.8g} KVB={kvb:.8g})')
# Gleb: only the two maths functions, no GUI imports
import numpy as np; from scipy.optimize import curve_fit
src=ast.parse(open(gleb).read()); ns={'np':np,'curve_fit':curve_fit}
exec(compile(ast.Module([f for f in src.body if isinstance(f,ast.FunctionDef) and f.name in('Koren_eq','fit_Koren')],[]),'g','exec'),ns)
import warnings; warnings.filterwarnings('ignore')
try:
    p,_=ns['fit_Koren'](np.vstack((vg,va)),ia); print('* gleb raw',p); 
    pr=ns['Koren_eq'](np.vstack((vg,va)),*p); r=abs(pr/ia-1)*100; print(f'* GLEB (VCT kept, own equation) median {np.nanmedian(r):.2f} max {np.nanmax(r):.2f} nan {np.isnan(pr).sum()}')
except Exception as e: print('* GLEB FAIL',type(e).__name__,e)
# lmfit recipe
from lmfit import Model
def koren(vg,va,MU,EX,KG1,KP,KVB): return 2/KG1*(va/KP*np.logaddexp(0,KP*(1/MU+vg/np.sqrt(KVB+va*va))))**EX
m=Model(koren,independent_vars=['vg','va']); pa=m.make_params(MU=dict(value=90,min=5,max=200),EX=dict(value=1.4,min=1,max=2.5),KG1=dict(value=1000,min=10,max=5e4),KP=dict(value=600,min=50,max=5000),KVB=dict(value=300,min=10,max=6e4))
for meth in('least_squares','leastsq'):
    r=m.fit(ia,pa,vg=vg,va=va,weights=1/np.maximum(ia,1e-5),method=meth); b=r.best_values; card('LMFIT_'+meth[:6],b['MU'],b['EX'],b['KG1'],b['KP'],b['KVB']); print('* lmfit',meth,'stderr',{k:(None if v.stderr is None else round(v.stderr,3)) for k,v in r.params.items()})
sys.path.insert(0,lmdir)
pts=[dict(ua=b,ug1=a,ug2=0.0,ia=c*1000,ig2=0.0) for a,b,c in d]
from lm19.tube_sim import fit_koren
r=fit_koren(pts,'triode'); k=r.model.koren; card('AVT_KOREN',k.mu,k.ex,k.kg1,k.kp,k.kvb); print('* AVT koren n_points',r.n_points)
from lm19.dempwolf import fit_dempwolf
r=fit_dempwolf(pts,'triode'); pr=np.array([r.model.ia(b,a) for a,b,_ in d]); s=1000 if np.median(pr/ia)>50 else 1; e=abs(pr/s/ia-1)*100; print(f'* AVT_DEMPWOLF (other equation) median {np.median(e):.2f} max {e.max():.2f}')
