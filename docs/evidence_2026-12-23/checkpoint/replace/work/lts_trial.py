# lts_trial.py: ltspice-mcp-addon static_checks on an ngspice deck (circuit-codex 5F1) with planted faults, beside ngspice itself
import sys,subprocess,re
W='/tmp/claude-0/s/965460109556/scratchpad/replace'; sys.path.insert(0,W+'/dl/ksugahar_ltspice-mcp-addon/src')
from ltspice_knowhow.cli import static_checks
c=open(W+'/work/lts/clean.cir').read()
F={'clean':c,'dup_name':c.replace('R7  BP3 P1B 100k','R5  BP3 P1B 100k'),'floating':c.replace('R9  G2 0','R9  G2X 0'),'undef_subckt':c.replace('K2 6V6GT','K2 6V6XX'),'undef_model':c.replace('R9  G2 0 220k','R9  G2 0 220k\nD9 G2 0 DNONE'),'bad_value':c.replace('R8  K2 0 470','R8  K2 0 4o70'),'part_removed':re.sub(r'(?m)^R6 .*$','',c),'value_chg':c.replace('R8  K2 0 470','R8  K2 0 4700')}
for n,t in F.items():
    assert n=='clean' or t!=c,n
    open(W+'/work/codex/_t.cir','w').write(t); r=subprocess.run(['ngspice','-b','_t.cir'],cwd=W+'/work/codex',capture_output=True,text=True); o=r.stdout+r.stderr
    print(f'{n:13} addon {static_checks(t)}\n{"":13} ngspice rc {r.returncode}',[l[:90] for l in o.splitlines() if re.search('error|warn|unknown|unable|singular|no such',l,re.I)][:2])
