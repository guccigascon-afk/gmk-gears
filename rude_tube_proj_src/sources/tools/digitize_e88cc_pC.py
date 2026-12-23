import numpy as np, glob
from PIL import Image, ImageDraw
from scipy import ndimage as nd
f=__import__('sys').argv[1];   # pdftoppm -r 300 -gray -f 28 -l 28 -png E88CC_Philips.pdf pc
 im=np.array(Image.open(f).convert('L')); h,w=im.shape; b=im<128
# grid: strongest long rows/cols
cols=b[int(h*.2):int(h*.8)].mean(0); rows=b[:,int(w*.2):int(w*.8)].mean(1)
pk=lambda v,t:[int(round(np.mean(g))) for g in np.split(np.where(v>t)[0],np.where(np.diff(np.where(v>t)[0])>1)[0]+1) if len(g)]
cx=pk(cols,.55); ry=pk(rows,.55); print('cols',len(cx),cx[:3],cx[-3:],'rows',len(ry),ry[:3],ry[-3:])
print('dx',np.diff(cx)); print('dy',np.diff(ry))



pts=[]; ov=Image.open(f).convert('RGB'); dr=ImageDraw.Draw(ov)
for k in range(40):
    ia=20-(k+.5)*.5; x=(cx[k]+cx[k+1])/2; hits=[]
    xs=[int(x)-3,int(x),int(x)+3]; per=[]
    for xx in xs:
        c=b[ry[0]:ry[-1]+1,xx]; lab,n=nd.label(c); R=[(s[0].start,s[0].stop) for s in nd.find_objects(lab)]
        per.append([ (a+z-1)/2+ry[0] for a,z in R if z-a>=5])
    base=per[1]; good=[]
    for y in base:
        m=[min(p,key=lambda q:abs(q-y),default=1e9) for p in (per[0],per[2])]
        if all(abs(q-y)<14 for q in m): good.append((y+sum(m))/3)
    for j,y in enumerate(sorted(good,reverse=True)):
        va=300-np.interp(y,ry,np.arange(61)*5.0); pts.append((-j,va,ia)); dr.ellipse((x-4,y-4,x+4,y+4),outline=(255,0,0),width=2)
P=np.array(pts); 
for v in range(0,-11,-1):
    q=P[P[:,0]==v]; q=q[q[:,2].argsort()]; 
    if len(q): print(v,len(q),'Va@Ia', [(round(float(i),2),round(float(a),1)) for _,a,i in q[::5]],'mono',bool((np.diff(q[:,1])>0).all()))

