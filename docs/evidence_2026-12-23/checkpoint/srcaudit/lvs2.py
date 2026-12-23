import sys,re,subprocess
S=sys.argv[1]
# polarity-independent 2-pin R/C/D + Q; switches kept as open contacts (nets differ), xfmr/opamp pins become ports
def val(v):
    v=v.lower().replace('ω','')
    m=re.fullmatch(r'(\d+)([rkmunp])(\d+)',v)
    if m: v=m[1]+'.'+m[3]+m[2]
    m=re.fullmatch(r'([\d.]+)([rkmunp]?)a?b?',v)
    if not m: return v
    x=float(m[1])
    return '%g'%(x*{'':1,'r':1,'k':1e3,'m':1e6,'u':1e-6,'n':1e-9,'p':1e-12}[m[2]])
def mine(f):
    P={}
    for l in open(f):
        t=l.split('#')[0].split()
        if not t: continue
        r=t[0].upper()
        P[r]=('k' if t[1] in('xf','oa','dg','sw','s1','reg','rn') else val(t[1]),t[2:])
    return P
def net(f,main):
    P={};sec=''
    for l in open(f):
        l=re.sub(r'\s#.*','',l.strip())
        if l.startswith('.section'): sec=l; continue
        if not l or l[0]=='#': continue
        if main and 'MAIN' not in sec: continue
        t=l.split(); n=[x.split('=',1)[1] for x in t[3:]]
        k=t[1]
        d=dict(x.split('=',1) for x in t[3:])
        if k in('XFMR','OPA2134','DG412','SWITCH','REG_ADJ','BUSSED_RN'):
            if k=='XFMR': o=[q for q in ('P_TOP','P_BOTTOM','S_TOP','S_BOTTOM','P1_TOP','P1_BOTTOM','P2_TOP','P2_BOTTOM','S1_TOP','S1_BOTTOM','S2_TOP','S2_BOTTOM') if q in d]
            elif k=='SWITCH': o=[q for q in('C','HI','LO') if q in d]
            elif k=='DG412': o='1 2 3 6 7 8 9 10 11 14 15 16'.split()
            elif k=='REG_ADJ': o=['IN','OUT','ADJ']
            elif k=='BUSSED_RN': o=sorted(q for q in d if q!='COM')+['COM']
            else: o='1 2 3 4 5 6 7 8'.split()
            P[t[0].upper()]=('k',['nc' if d[q]=='-' else d[q] for q in o]); continue
        if t[0][0] in 'RCLQDP' and k not in('SOCKET','RELAY'):
            P[t[0].upper()]=(val(t[2]),n)
    return P
def spice(P,refs,f,name):
    with open(f,'w') as o:
        nets=sorted({n for r in refs for n in P[r][1]})
        o.write(f'* {name}\n.subckt top\n')
        for r in sorted(refs):
            v,n=P[r];n=['nc'+r+str(i) if x=='nc' else x for i,x in enumerate(n)]
            g=lambda x:'n_'+re.sub(r'[^A-Za-z0-9]',lambda m:'_%02x'%ord(m[0]),x)
            n=[g(x) for x in n]
            if len(n)==2 and r[0]=='R' and v!='k': o.write(f'R{r} {n[0]} {n[1]} {v}\n')
            elif len(n)==2 and r[0]=='C': o.write(f'C{r} {n[0]} {n[1]} {v}\n')
            else: o.write(f'X{r} {" ".join(n)} {r if v=='k' else r[0]}_{re.sub("[^a-z0-9]","_",v)}_{len(n)}\n')
        o.write('.ends\n')
def tie(P,m):
    return {r:(v,[m.get(x,x) for x in n]) for r,(v,n) in P.items()}
for g,m,n,main,tm,tn,skip in [
  ('mp573',S+'/mine/mp573_v2.txt',S+'/repo/mp573_gate/netlist/MP573_R2.net',0,{'CGND':'0','CHAS':'0'},{},{}),
  ('ts500',S+'/mine/ts500.txt',S+'/repo/VDLTS500_0_1_6/netlist/TS500.net',1,{},{},{})]:
    A=tie(mine(m),tm);B=tie(net(n,main),tn)
    com=sorted(set(A)&set(B))
    print('=====',g,'mine',len(A),'net',len(B),'common',len(com))
    print('only mine',sorted(set(A)-set(B)));print('only net',{k:B[k] for k in sorted(set(B)-set(A))})
    for r in com:
        if A[r][0]!=B[r][0]: print('VALUE',r,A[r],B[r])
    # name-anchored connectivity: iterative bijection of nets
    part=lambda P:{ (frozenset((r,i if len(P[r][1])>2 else 0) for r in com for i,x in enumerate(P[r][1]) if x==nn)) for nn in {x for r in com for x in P[r][1]}-{'nc'}}
    a,b=part(A),part(B)
    print('nets',len(a),len(b),'| only mine:',[sorted(x) for x in a-b],'| only net:',[sorted(x) for x in b-a])
    spice(A,com,f'{S}/mine/{g}_mine.spice',g);spice(B,com,f'{S}/mine/{g}_net.spice',g)
    subprocess.run(['netgen-lvs','-batch','lvs',f'{S}/mine/{g}_mine.spice top',f'{S}/mine/{g}_net.spice top','/dev/null',f'{S}/mine/{g}_lvs.out'],cwd=S+'/mine',stdout=open(f'{S}/mine/{g}_lvs.log','w'),stderr=subprocess.STDOUT)
    print(''.join(open(f'{S}/mine/{g}_lvs.log').readlines()[-12:]))
