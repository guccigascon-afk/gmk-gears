# symcse.py: plate + screen current of the kit's PENTODE law, SymPy cse Jacobian vs the hand-derived code in gmk_dk_runtime.h (normal branch); emits cse.h
import sympy as sp
va,v2,v1,mu,ex,kg1,kg2,kp,kvb,g=sp.symbols('va v2 v1 mu ex kg1 kg2 kp kvb g',positive=True)
e1=v2/kp*sp.log(1+sp.exp(kp*(1/mu+v1/v2))); u=v2/mu+v1
I=sp.Matrix([e1**ex/kg1*sp.atan(va/kvb)+g*va,u**ex/kg2+g*v2]); J=I.jacobian([va,v2,v1])
out=list(I)+[J[0,0],J[0,1],J[0,2],J[1,1],J[1,2]]
for nm,opt in (('plain',None),('basic','basic')):
    r,e=sp.cse(out,optimizations=opt); cnt=lambda f:sum(x.count(f) for _,x in r)+sum(x.count(f) for x in e)
    print(nm,'ops',sp.count_ops([x for _,x in r]+e),'exp',cnt(sp.exp),'log',cnt(sp.log),'pow',sum(1 for x in [y for _,y in r]+e for q in x.atoms(sp.Pow) if not q.exp.is_number),'atan',cnt(sp.atan))
    if opt is None: open('cse.h','w').write('inline void cse(double va,double v2,double v1,const double*p,double g,double*o){const double mu=p[0],ex=p[1],kg1=p[2],kg2=p[3],kp=p[4],kvb=p[5];\n'+''.join(f'const double {a}={sp.ccode(b)};\n' for a,b in r)+''.join(f'o[{i}]={sp.ccode(b)};\n' for i,b in enumerate(e))+'}\n')
