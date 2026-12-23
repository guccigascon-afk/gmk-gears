# lc.py: lcapy H(s) from a small linear netlist against ngspice ac, clean and with planted faults
import sympy,sys,subprocess,numpy as np,time
from lcapy import Circuit,jw
BASE=[('R1','in','a','10k'),('C1','a','0','10n'),('R2','a','b','47k'),('C2','b','0','1n'),('R3','b','out','100k'),('C3','out','0','220p'),('R4','out','0','1meg')]
val=lambda v: float(v.replace('meg','e6').replace('k','e3').replace('n','e-9').replace('p','e-12'))
def spice(n):
    d='* t\nV1 in 0 ac 1\n'+'\n'.join(' '.join(x) for x in n)+'\n.control\nac dec 10 10 100k\nwrdata %s vdb(out)\n.endc\n.end\n'%(sys.argv[1]+'/o.txt'); open(sys.argv[1]+'/d.cir','w').write(d)
    r=subprocess.run(['ngspice','-b',sys.argv[1]+'/d.cir'],capture_output=True,text=True); a=np.loadtxt(sys.argv[1]+'/o.txt'); return a[:,0],a[:,1]
def lc(n,f):
    c=Circuit('\n'.join(['V1 in 0 {s}']+[f'{a} {b} {c} {val(v):.12g}' for a,b,c,v in n])); H=(Circuit('\n'.join(f'{a} {b} {c} {val(v):.12g}' for a,b,c,v in n)).transfer('in','0','out','0')); return H,20*np.log10(abs(sympy.lambdify(sympy.Symbol('S'),H.sympy.subs(list(H.sympy.free_symbols)[0],sympy.Symbol('S')))(2j*np.pi*f)))
def sub(n,k,new): return [new if x[0]==k else x for x in n]
f,db=spice(BASE); t=time.time(); H,L=lc(BASE,f); print('same netlist: max |lcapy-ngspice| dB %.2g'%abs(L-db).max(),'lcapy time %.1f s'%(time.time()-t))
for nm,n in (('C2 value 1n to 10n',sub(BASE,'C2',('C2','b','0','10n'))),('C2 on the wrong node',sub(BASE,'C2',('C2','a','0','1n'))),('R4 missing',BASE[:-1])):
    f2,d2=spice(n); H2,L2=lc(n,f2); print(f'{nm}: both tools read the faulty netlist: difference {abs(L2-d2).max():.2g} dB; faulty against the right H(s): {abs(d2-L).max():.3g} dB')
