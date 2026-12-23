# BOM compare: kit s1_check bom-diff vs emreeoz/BOMDiff compare.js (MIT) on the current Rude Tube netlist + planted faults.
import sys,csv,subprocess,json,os
W='/tmp/claude-0/s/965460109556/scratchpad/replace';K='/home/user/kit-ref/gearmodkit/kit';D=W+'/work/bom/'
NET='/home/user/gmk-gears/rude_tube_proj_src/netlist/RUDETUBE_R7.net'
sys.path[:0]=[K+'/tools']
import audit_netlist
rows,_=audit_netlist.read(NET); base=[[r,v[1],'1','fitted'] for (b,r),v in rows.items()]
import re; NONSTD=[x[0] for x in base if not re.fullmatch(r"[A-Z_]+\d+[A-Z]*",x[0])]
open(D+'run.js','w').write("const {parse,compare}=require('%s/dl/emreeoz_BOMDiff/compare.js');const fs=require('fs');const g=f=>parse(JSON.parse(fs.readFileSync(f)));try{const r=compare(g(process.argv[2]),g(process.argv[3])).rows.filter(x=>x.status!='Unchanged');console.log(r.length+' '+r.slice(0,3).map(x=>x.ref+' '+x.status).join(', '))}catch(e){console.log('ERR '+e.message)}"%W)
def run(name,f):
    r=[list(x) for x in base]; r=f(r) or r
    with open(D+'b.csv','w',newline='') as o: w=csv.writer(o); w.writerow(['ref','value','qty','status']); w.writerows(r)
    k=subprocess.run([sys.executable,'-I',K+'/tools/extra/s1_check.py','bom-diff',NET,D+'b.csv'],capture_output=True,text=True); kl=[l for l in (k.stdout+k.stderr).splitlines() if 'FAIL' in l]
    J=lambda q,p:json.dump([['ref','value','qty','status']]+q,open(p,'w'))
    ok=lambda q:[y for y in q if y[0] not in NONSTD]; J(ok(base),D+'a.json');J(ok(r),D+'b.json'); j=subprocess.run(['node',D+'run.js',D+'a.json',D+'b.json'],capture_output=True,text=True)
    print(f'{name:16} kit rc={k.returncode} {(kl or ["ok"])[0][:75]:76}| BOMDiff {(j.stdout+j.stderr).strip()[:90]}')
R=[i for i,x in enumerate(base) if x[0].startswith('R')][:3]; i=R[0]
print(len(base),'parts; victim',base[i])
run('clean',lambda r:None)
def s(c,v):
    def f(r): r[i][c]=v
    return f
run('value changed',s(1,'123k')); run('part missing',lambda r:r[:i]+r[i+1:]); run('part extra',lambda r:r+[['R999','1k','1','fitted']])
run('duplicate ref',lambda r:r+[r[i]]); run('DNP but in net',lambda r:(r[i].__setitem__(3,'DNP'),r[i].__setitem__(2,'0'))and None); run('qty wrong',s(2,'3'))
