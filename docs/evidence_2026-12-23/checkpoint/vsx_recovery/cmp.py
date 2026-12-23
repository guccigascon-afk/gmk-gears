import numpy as np,sys
t3=10240/48e3
fs=[np.loadtxt(f) for f in sys.argv[1:]]
print('ms after overload |',' | '.join(sys.argv[1:]),'  (AC rms V)')
for a in(-90,-40,-5,20,45,80,120,170,250,350,450,550,650,800,1100):
    r=[]
    for d in fs:
        m=(d[:,0]>=t3+a/1e3-.005)&(d[:,0]<t3+a/1e3+.005);y=d[m,1];r.append(f'{y.std():9.5f}')
    print(f'{a:6d}',' '.join(r))
