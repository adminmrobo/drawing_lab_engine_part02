# 머리카락만 그린 그림(only)이 얹은 그림(full)의 머리카락과 같은 자리에 있는지 잰다. GPT가 머리카락만 남길 때 통째로 옆으로 옮겨 그리는 일이 있다.
# 얹은 그림에서 머리카락인 곳(밑그림과 다르거나 몸 윤곽 밖)과 only의 윤곽이 가장 잘 겹치는 자리를 찾아, 4px 넘게 어긋났고 겹침이 0.02 넘게 좋아지면 only만 옮겨 저장한다.
# 쓰는 법: python3 -I build/align_only.py <폴더> <이름 앞부분(sf_haru_lm_)>
import sys,glob,re,os,numpy as np
from PIL import Image
from scipy import ndimage as ND
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import load,fg
d,pre=sys.argv[1],sys.argv[2];B=load(f'{d}/{pre}B.png');fB=fg(B)
def sh(m,dx,dy):
    o=np.zeros_like(m);H,W=m.shape;o[max(0,-dy):min(H,H-dy),max(0,-dx):min(W,W-dx)]=m[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)];return o
def iou(a,b):return (a&b).sum()/max(1,(a|b).sum())
for f in sorted(glob.glob(f'{d}/{pre}*_full.png')):
    h=re.search(pre+r'(\w+)_full',f).group(1);F=load(f);fF=fg(F);po=f.replace('_full','_only');fO=fg(load(po),small=4000)
    hm=ND.binary_opening(fF&((np.abs(F.astype(int)-B.astype(int)).sum(2)>90)|~fB),iterations=2)
    # only에는 몸 뒤에 가려졌던 머리카락도 있으므로, 얹은 그림의 머리카락이 only 안에 드는 비율로 잰다
    cov=lambda o,m:(o&m).sum()/max(1,m.sum())-0.25*(o&~m&~fB).sum()/max(1,m.sum())
    a,b=hm[::4,::4],fO[::4,::4];fb4=fB[::4,::4];c4=lambda o:(o&a).sum()/max(1,a.sum())-0.25*(o&~a&~fb4).sum()/max(1,a.sum())
    base=cov(fO,hm);c=max(((c4(sh(b,x,y)),x,y) for y in range(-40,41,2) for x in range(-40,41,2)))
    r=max(((cov(sh(fO,x,y),hm),x,y) for y in range(c[2]*4-6,c[2]*4+7,2) for x in range(c[1]*4-6,c[1]*4+7,2)))
    mv=(abs(r[1])>4 or abs(r[2])>4) and r[0]-base>0.02
    print(h,'덮음',round(base,3),'→',round(r[0],3),'dx,dy',r[1],r[2],'옮김' if mv else '그대로')
    if mv:
        im=Image.open(po).convert('RGB');k=im.width/1024;o=Image.new('RGB',im.size,'white');o.paste(im,(int(-r[1]*k),int(-r[2]*k)));o.save(po)
