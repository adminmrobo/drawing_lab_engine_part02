# 머리카락 얹은 그림(full)과 머리카락만 그린 그림(only)을 함께 옮겨 보며, (밑그림 윤곽 + 머리카락 윤곽)이 얹은 그림 윤곽과 가장 잘 겹치는 자리를 찾는다.
# 밝기나 눈·코·입 선으로 재는 방법은 앞머리에 가리면 틀렸다. 윤곽 겹침은 자른 뒤에 보는 값(restack_overlap)과 같은 것이라 그대로 믿을 수 있다.
# 쓰는 법: python3 -I build/align_sil.py <폴더> <이름 앞부분(sf_haru_hm_)>   2px 넘게 어긋났고 겹침이 0.004 넘게 좋아지면 옮겨서 저장
import sys,glob,re,os,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import load,fg
d,pre=sys.argv[1],sys.argv[2];fB=fg(load(f'{d}/{pre}B.png'))
def sh(m,dx,dy):
    o=np.zeros_like(m);H,W=m.shape;ys=slice(max(0,-dy),min(H,H-dy));xs=slice(max(0,-dx),min(W,W-dx))
    o[ys,xs]=m[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)];return o   # o(y,x)=m(y+dy,x+dx): 그림을 (-dx,-dy)만큼 옮긴 것
def iou(fF,fO,dx,dy,s=1):
    a=sh(fF,dx,dy);st=fB[::s,::s]|sh(fO,dx,dy);return (st&a).sum()/max(1,(st|a).sum())
for f in sorted(glob.glob(f'{d}/{pre}*_full.png')):
    h=re.search(pre+r'(\w+)_full',f).group(1);fF=fg(load(f));fO=fg(load(f.replace('_full','_only')),small=4000)
    a,b=fF[::4,::4],fO[::4,::4];base=iou(fF,fO,0,0)
    c=max(((iou(a,b,x,y,4),x,y) for y in range(-14,15) for x in range(-8,9)))
    r=max(((iou(fF,fO,x,y),x,y) for y in range(c[2]*4-4,c[2]*4+5,2) for x in range(c[1]*4-4,c[1]*4+5,2)))
    mv=(abs(r[1])>2 or abs(r[2])>2) and r[0]-base>0.004
    print(h,'겹침',round(base,3),'→',round(r[0],3),'dx,dy',r[1],r[2],'옮김' if mv else '그대로')
    if mv:
        for n in ('_full','_only'):
            p=f'{d}/{pre}{h}{n}.png';im=Image.open(p).convert('RGB');k=im.width/1024;o=Image.new('RGB',im.size,'white');o.paste(im,(int(-r[1]*k),int(-r[2]*k)));o.save(p)
