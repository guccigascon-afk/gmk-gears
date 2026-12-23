import subprocess,sys,os
G,sys_py=sys.argv[1],sys.argv[2]
base=open('clip/targets.tsv').read().split('\n')
def m(i,c,v): 
    b=[l.split('\t') for l in base]; b[i][c]=v; return '\n'.join('\t'.join(x) for x in b)
M={'clean':'\n'.join(base),'dup id':m(2,0,'T1'),'bad metric':m(1,1,'thd'),'bad role':m(1,2,'x'),'bad grade':m(1,8,'x'),'nan target':m(1,5,'nan'),'text target':m(1,5,'abc'),'gr positive':m(1,1,'gr_db'),'neg tol':m(1,6,'-3'),'in_dbu missing':m(1,4,'-'),'cond f=0':m(1,3,'f=0'),'cond f=abc':m(1,3,'f=abc'),'unknown src':m(1,7,'zz'),'wav not capture':m(1,1,'wav_null_db'),'no holdout':'\n'.join(base).replace('holdout','fit'),'9 columns':'\n'.join(base).replace('T1\tthd_pct','T1thd_pct'),'inf in_dbu':m(1,4,'inf')}
import re
for k,t in M.items():
    open('clip/m.tsv','w').write(t)
    a=subprocess.run([sys.executable,'fl.py','clip/m.tsv','clip/sources/manifest.tsv'],capture_output=True,text=True)
    b=subprocess.run(['python3','-I',G+'/tools/gmk.py','anchor','clip/CLIP.net','--targets','clip/m.tsv','--root','clip','--models',G+'/models/audio_std.lib','--map','clip/map.tsv','--in','IN','--out','OUT'],capture_output=True,text=True)
    sch=bool([l for l in b.stdout.splitlines() if l.startswith('FAIL ') and not re.match(r'FAIL T\d',l) or re.match(r'FAIL T\d+:',l)]) or b.returncode not in(0,1)
    print(f'{k:16s} kit={"reject" if sch else "ok":7s} frictionless={(a.stdout.strip() or a.stderr.strip()[-120:])[:110]}')
