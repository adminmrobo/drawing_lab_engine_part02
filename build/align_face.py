# 눈·코·입이 있는 가운데 기둥에서, 어두운 선(눈·입)의 자리를 맞춰 어긋남을 잰다
import sys,numpy as np
from PIL import Image
from scipy import ndimage as ND
def L(p):return np.array(Image.open(p).convert('RGB').resize((1024,1024),Image.LANCZOS)).astype(float)
B=L(sys.argv[1]);F=L(sys.argv[2])
def skin(a):r,g,b=a[...,0],a[...,1],a[...,2];return (r>200)&(g>150)&(b>120)&(r-b>25)
def feat(a):  # 살색 위의 어두운 선 = 눈·입·코
    s=ND.binary_closing(skin(a),iterations=6);return ((a.max(2)<120)&ND.binary_dilation(s,iterations=3)).astype(float)
fb,ff=feat(B),feat(F)
ys,xs=np.where(fb[:,330:694]>0);y0,y1=int(np.percentile(ys,2))-10,int(np.percentile(ys,98))+10
a=ND.gaussian_filter(fb[y0:y1,330:694],3);best=(-1,0,0)
for dy in range(-70,71,2):
    for dx in range(-40,41,2):
        if y0+dy<0:continue
        b=ND.gaussian_filter(ff[y0+dy:y1+dy,330+dx:694+dx],3)
        if b.shape!=a.shape:continue
        c=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9)
        if c>best[0]:best=(c,dx,dy)
print(sys.argv[2].split('/')[-1],'dx,dy',best[1],best[2],'corr',round(best[0],3))
