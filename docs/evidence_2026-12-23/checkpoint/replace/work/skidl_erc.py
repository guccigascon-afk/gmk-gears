import sys,os,io,contextlib
os.chdir(sys.argv[2])
import skidl
from skidl import Part,Pin,Net,Circuit,SKIDL,TEMPLATE,ERC
c=Circuit(); nets={}; board=None
T={'R':'PASSIVE','C':'PASSIVE'}
for l in open(sys.argv[1]):
    l=l.split('#')[0].strip()
    if l.startswith('.section'): board=l.split()[1]; continue
    f=l.split()
    if not f or l[0]=='.': continue
    pins=[x.split('=') for x in f[3:]]
    op=f[1].startswith('OPA') or f[1].startswith('TL0')
    P=[Pin(num=a,name=a,func=(Pin.types.OUTPUT if op and a in('1','7') else Pin.types.PWRIN if op and a in('4','8') else Pin.types.PASSIVE)) for a,_ in pins]
    p=Part(name=f[1],tool=SKIDL,pins=P,dest=TEMPLATE)(circuit=c,ref=f'{board}_{f[0]}',value=f[2])
    for a,n in pins:
        if not n or n=='-' or n.startswith('?'): continue
        nets[n]=nets[n] if n in nets else Net(n,circuit=c); nets[n]+=p[a]
for v in('V+','V-','0V'):
    if v in nets: nets[v].drive=skidl.POWER
c.ERC()
