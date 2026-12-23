# unl_erc.py: kit .net -> Universal Netlist JSON -> run_erc, on the same faulted netlists as SKiDL
import json,sys,os,subprocess,re
W='/tmp/claude-0/s/965460109556/scratchpad/replace'; D=W+'/work/unl/'; TK=sys.argv[1] if len(sys.argv)>1 else 'type'
def conv(f):
    comp,nets,bd,dup={}, {}, None,[]
    for l in open(f):
        l=l.split('#')[0].strip()
        if l.startswith('.section'): bd=l.split()[1]; continue
        q=l.split()
        if not q or l[0]=='.': continue
        r=f'{bd}_{q[0]}'; op=q[1].startswith(('OPA','TL0')); pins={}
        if r in comp: dup.append(r)
        for x in q[2:]:
            if '=' not in x: continue
            a,n=x.split('=',1); e={'name':a,'net':'' if n in('','-') or n[0]=='?' else n}
            e[TK]='output' if op and a in('1','7') else 'power_in' if op and a in('4','8') else 'passive'
            pins[a]=e
            if e['net']: nets.setdefault(n,{}).setdefault(r,[]).append(a)
        comp[r]={'value':q[2],'pins':pins}
    j={'universalNetlistSchemaVersion':4,'metadata':{'netlistHash':'sha256:'+'0'*64,'generatedAt':'2026-12-23T00:00:00.000Z','origin':{'type':'native'}},'nets':nets,'components':comp}
    o=D+os.path.basename(f).replace('.net','.netlist.json'); open(o,'w').write(json.dumps(j)); subprocess.run(['node',W+'/work/unl_hash.mjs',o],check=True); return o
def erc(o):
    r=subprocess.run(['node',D+'node_modules/@intelligentelectron/universal-netlist/dist/index.js','run_erc',o],capture_output=True,text=True,env={**os.environ,'OTEL_SDK_DISABLED':'true'}); return r.stdout+r.stderr
if __name__=='__main__':
    for n in 'clean dup_ref floating value_chg pin_swap_net part_removed opamp_supply_open two_outputs_short bad_value no_value dup_pin no_net'.split():
        j=json.loads(erc(conv(f'{W}/work/nl/{n}.net'))); print(f'{n:18}', j.get('error') or json.dumps({k:j[k] for k in ('totals','findings','errors','warnings') if k in j})[:400])
