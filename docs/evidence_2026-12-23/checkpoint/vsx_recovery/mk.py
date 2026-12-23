import sys,re
hot,x,step=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
t=open('deck.cir').read()
print([l for l in t.splitlines() if 'P1' in l][:8],file=sys.stderr)
nom=13.794*10**-.6;h=13.794*10**(hot/20);t1,t2,t3=2048/48e3,6144/48e3,10240/48e3
amp=f"(time<{t1:.9f}?0.013794:(time<{t2:.9f}?{nom:.8f}:(time<{t3:.9f}?{h:.8f}:{nom:.8f})))"
for n,p,s in(('V_IN0','IN_P','0.5'),('V_IN1','IN_N','-0.5')):
    t=re.sub(rf'(?m)^{n} (\S+) (\S+) 0$',lambda m:f'B{n[2:]} {m[1]} {m[2]} V={s}*{amp}*sin(6.283185307179586*1000*time)',t)
o=f'ng{int(hot)}_{step}.txt'
t=t.replace('.op\n.end',f'.options method=trap\n.control\ntran {step} {t3+1.2} 0 {step}\nlinearize\nset wr_singlescale\nset numdgt=8\nwrdata {o} v(OUT_P,OUT_N)\nquit 0\n.endc\n.end')
open(f'r{int(hot)}_{step}.cir','w').write(t)
