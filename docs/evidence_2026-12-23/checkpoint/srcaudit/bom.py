import re,sys
S=sys.argv[1]
exec(open(S+'/mine/lvs.py').read().split('def mine')[0].split('# polarity')[1].split('\n',1)[1])
for g,f in(('mp573','mp573.txt'),('ts500','ts500.txt')):
    B={}
    txt=open(f'{S}/txt/{g}-partslist-04.txt').read().split('Meter\n')[0]
    pend=[]
    for l in txt.splitlines():
        rs=re.findall(r'\b([RCDQP]\d+)\b',l.split('  ')[0] if l[:1] in 'RCDQP' else '')
        m=re.match(r'\s*((?:[RCDQP]\d+[ ,]*)+)\s*(.*)',l)
        if m:
            refs=re.findall(r'[RCDQP]\d+',m[1]); rest=m[2].split()
            if not rest: pend+=refs; continue
            v=rest[0].split('-')[0].replace('BP','').replace('uF','u').replace('nF','n').replace('pF','p')
            if l.rstrip().endswith(','): pend+=refs;continue
            for r in pend+refs: B[r]=val(v)
            pend=[]
        elif pend and l.split() :
            v=l.split()[0].replace('uF','u').replace('nF','n')
            v=v.split('-')[0]
            for r in pend: B[r]=val(v)
            if pend[0][0]=='C' : last=list(pend)
            pend=[]
    n=0
    for l in open(S+'/mine/'+f):
        t=l.split('#')[0].split()
        if not t or not re.fullmatch(r'[RCDQP]\d+',t[0]):continue
        n+=1
        if B.get(t[0])!=val(t[1]): print(g,t[0],'sch',t[1],'bom',B.get(t[0]))
    print(g,'checked',n,'bom refs',len(B))
