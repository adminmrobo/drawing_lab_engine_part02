# 머리카락 얹은 그림(full)의 얼굴이 밑그림(B)과 같은 자리에 있는지 잰다. 어긋났으면 full과 only를 그만큼 옮긴 사본을 쓴다.
import sys,numpy as np
from PIL import Image
d,pre=sys.argv[1],sys.argv[2]   # 폴더, 이름 앞부분(sf_haru_hi_)
def L(n):return np.array(Image.open(f'{d}/{pre}{n}.png').convert('L').resize((1024,1024),Image.LANCZOS)).astype(float)
B=L('B')
# 얼굴 아래쪽(눈~턱): 머리카락에 덜 가리는 곳. B에서 어두운 선(눈·입)이 있는 가운데 상자
ys,xs=np.where(B[:, 300:724]<110);y0,y1=int(np.percentile(ys,5)),int(np.percentile(ys,60))
import glob,re
for f in sorted(glob.glob(f'{d}/{pre}*_full.png')):
    h=re.search(pre+r'(\w+)_full',f).group(1);F=L(h+'_full');best=(1e18,0,0)
    a=B[y0+60:y1+120,400:624]   # 눈 아래~입·턱 언저리
    for dy in range(-48,49,2):
        for dx in range(-24,25,2):
            b=F[y0+60+dy:y1+120+dy,400+dx:624+dx]
            if b.shape!=a.shape:continue
            e=((a-b)**2).mean()
            if e<best[0]:best=(e,dx,dy)
    print(h,'shift dx,dy =',best[1],best[2],'err',round(best[0],1))
    if abs(best[1])>2 or abs(best[2])>2:
        for n in ('_full','_only'):
            im=Image.open(f'{d}/{pre}{h}{n}.png').convert('RGB');sc=im.width/1024;out=Image.new('RGB',im.size,'white');out.paste(im,(int(-best[1]*sc),int(-best[2]*sc)));out.save(f'{d}/{pre}{h}{n}.png')
        print('  → 옮겨서 저장')
