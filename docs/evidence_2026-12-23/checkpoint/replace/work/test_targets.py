"""targets.tsv checked by pytest; numbers come from ngspice through `gmk spice`."""
import csv,io,os,subprocess,sys,math,pytest
D=os.environ['CLIP']; GMK=os.environ['GMK']; BASE=os.environ['ARGS'].split()
ROWS=[l.rstrip('\n').split('\t') for l in open(f'{D}/targets.tsv') if l.strip() and l[0]!='#']
DEF={'thd_pct':1.5,'out_dbu':.5,'fr_db':.5,'gr_db':.5}
def gmk(*a):
    r=subprocess.run([sys.executable,'-I',GMK,'spice',*a],capture_output=True,text=True); assert r.returncode==0,r.stdout+r.stderr; return r.stdout
def table(p): return list(csv.DictReader(l for l in open(p) if l[0]!='#'))
def measure(m,c,lv,tmp):
    p=str(tmp/'o.csv'); f=c.get('f','1000')
    if m in('thd_pct','thd_max_pct','out_dbu'):
        gmk('thd',f'{D}/CLIP.net',*BASE,'--f',f,'--levels',lv,'--csv',p); r=table(p)[0]
        return float(r['out_dbu']) if m=='out_dbu' else 100*math.sqrt(sum(10**(float(r[f'h{k}'])/10) for k in range(2,8)))
    if m=='tp_v':
        return float(next(l for l in gmk('op',f'{D}/CLIP.net',*BASE,'--print',c['node']).splitlines() if l.startswith(f"v({c['node'].lower()})")).split('=')[1])
    if m=='fr_db':
        def g(x): gmk('ac',f'{D}/CLIP.net',*BASE,'--f',f'{x}:{float(x)*1.01}:400','--csv',p); return float(table(p)[0]['db'])
        return g(f)-(g(c['ref_f']) if 'ref_f' in c else 0)
    pytest.fail(f'metric {m} not covered')
@pytest.mark.parametrize('r',ROWS,ids=lambda r:f'{r[0]}-{r[2]}-{r[1]}')
def test_target(r,tmp_path):
    c=dict(x.split('=') for x in r[3].split(';') if '=' in x); v=measure(r[1],c,r[4],tmp_path); t=float(r[5]); tol=r[6]
    if r[1]=='thd_max_pct': assert v<=t; return
    if r[1]=='thd_pct': assert 20*math.log10(v/t)==pytest.approx(0,abs=DEF['thd_pct'] if tol=='-' else float(tol)); return
    assert v==pytest.approx(t,abs=DEF.get(r[1],max(.1,.05*abs(t))) if tol=='-' else float(tol))
def test_holdout(): assert any(r[2]=='holdout' for r in ROWS)
