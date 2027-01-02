# 손짓 조각 자르기: 밑그림(B)과 달라진 곳(아래팔과 손)만 잘라 머리카락 위에 얹는 조각으로 만든다.
# 쓰는 법: python3 -I build/cut_gesture.py <결과 out 폴더> <밑그림 png> <파츠 폴더> <이름(haru)>
import sys,json,re,glob,os,numpy as np
from PIL import Image
from scipy import ndimage as ND
src,Bp,dst,who=sys.argv[1:5]
b=np.array(Image.open(Bp).convert('RGB').resize((1024,1024),Image.LANCZOS)).astype(int)
meta=json.load(open(f'{dst}/meta.json',encoding='utf-8'));G={}
for f in sorted(glob.glob(f'{src}/sf_{who}_G*.png')):
    k=re.search(r'_(G\d+)_(\w+)\.png$',f);im=Image.open(f).convert('RGB').resize((1024,1024),Image.LANCZOS);a=np.array(im).astype(int)
    d=ND.binary_opening(np.abs(a-b).max(2)>26,iterations=1)
    # 팔과 손 = 새 그림에서 살색이면서, 달라진 곳과 가장 많이 겹치는 한 덩어리. 소매(연보라)와 다른 곳의 작은 차이는 빠진다
    R,Gc,Bc=a[...,0],a[...,1],a[...,2];skin=(R>195)&(Gc>140)&(Bc>110)&(R-Bc>22)&(R-Bc<110)
    lab,n=ND.label(ND.binary_opening(skin,iterations=1));ov=ND.sum(d,lab,range(1,n+1));m=ND.binary_fill_holes(lab==int(np.argmax(ov))+1)
    dark=(a.max(2)<150)&(Bc-R<12);cand=(skin|dark)&ND.binary_dilation(d|m,iterations=4);lab,n=ND.label(cand);c=lab==int(np.argmax(ND.sum(m,lab,range(1,n+1))))+1
    # 손가락은 검은 윤곽선으로 손바닥과 나뉘므로, 윤곽선을 거쳐 이어진 살색까지 한 덩어리로 본다. 가는 선만 남은 곳은 지운다
    core=ND.binary_opening(ND.binary_fill_holes(c),iterations=3);m=ND.binary_dilation(core,iterations=3)&(c|ND.binary_fill_holes(c));m=ND.binary_closing(m,iterations=2);m=ND.binary_fill_holes(np.pad(m,((0,1),(0,0)),constant_values=True))[:1024]
    # 손이 머리에 닿으면 머리 살색까지 딸려 온다. 밑그림과 달라진 곳을 메운 범위 안으로만 남긴다
    near=np.pad(ND.binary_closing(np.pad(ND.binary_dilation(d,iterations=3),30),iterations=12)[30:-30,30:-30],((0,1),(0,0)));xs=np.where(near[960:1024].any(0))[0];near[-1,xs.min():xs.max()+1]=True;near=ND.binary_fill_holes(near)[:1024];m&=near;core=ND.binary_opening(m,iterations=7);m&=ND.binary_dilation(core,iterations=8)
    lab,n=ND.label(m);m=lab==int(np.argmax(ND.sum(m,lab,range(1,n+1))))+1
    al=np.clip(ND.gaussian_filter(m.astype(float),0.8)*1.6-0.3,0,1)
    out=np.dstack([a.astype(np.uint8),(al*255).astype(np.uint8)]);Image.fromarray(out,'RGBA').save(f'{dst}/g_{k.group(1)}.webp',quality=92,method=6)
    ys,xs=np.where(m);rest=np.abs(a-b).max(2)>40;rest&=~ND.binary_dilation(m,iterations=6)
    G[k.group(1)]=dict(slug=k.group(2),bbox=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],pivot=[int(np.where(m[1015])[0].mean()),1024],changed_elsewhere=int(ND.binary_opening(rest,iterations=2).sum()))
    print(k.group(1),G[k.group(1)])
meta['gesture']=G;json.dump(meta,open(f'{dst}/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
