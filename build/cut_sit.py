"""의자에 앉은 온몸 그림(GPT 결과, 세로 1024×1536)을 파츠로 자른다.  python3 -I build/cut_sit.py <out 폴더> <파츠 폴더> <이름...>
B(의자에 앉은 밑그림, 머리카락 없음) · chair(빈 의자) · P(눈·입 조각: B와 달라진 곳만) · 머리카락 back(머리카락만 그린 그림) / front(얹은 그림에서 머리카락이 보이는 자리)
쌓는 순서: hair back → B → 눈·입 조각 → hair front."""
import sys,glob,json,os,re,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ND
W,H=1024,1536
def load(p):return np.array(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS))
def fg(a,small=None):
    w=(a.min(2)>238);lab,n=ND.label(w);edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0};bg=np.isin(lab,list(edge))
    if small:
        sz=ND.sum(w,lab,range(1,n+1))
        for i in range(1,n+1):
            if i not in edge and sz[i-1]>=small:bg|=lab==i
    return ~bg
def soft(m,r):return np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)))
def save(img,m,p,q=None):
    a=(m*255).astype(np.uint8) if m.dtype==bool else m;im=Image.fromarray(np.dstack([img.astype(np.uint8),a]))
    im.save(p,lossless=True) if q is None else im.save(p,quality=q,method=6)
def keep(m,mn):
    lab,n=ND.label(m)
    if not n:return m
    sz=ND.sum(m,lab,range(1,n+1));return np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=mn])
def run(src,odir,who):
    d=f'{odir}/{who}';os.makedirs(d,exist_ok=True);pre=f'{src}/sit_{who}_'
    B=load(pre+'B.png');fB=fg(B,small=400);Bi=B.astype(int)
    ys=np.where(fB)[0];top=int(ys.min());feet=int(ys.max());wid=fB.sum(1);hw=int(np.argmax(wid[top:top+int(H*0.1)]))+top   # 머리가 가장 넓은 줄
    neck=int(np.argmin(wid[hw:hw+int(H*0.08)]))+hw;xs=np.where(fB[hw])[0];cx=int((xs.min()+xs.max())//2)
    M=dict(size=[W,H],top=top,neck=neck,feet=feet,cx=cx,head_w=int(xs.max()-xs.min()),patch={},hair={})
    save(B,soft(fB,0.8),f'{d}/B.webp',92)
    C=load(pre+'chair.png');fC=fg(C,small=400);cy,cxs=np.where(fC);M['chair']=dict(bbox=[int(cxs.min()),int(cy.min()),int(cxs.max()),int(cy.max())]);save(C,soft(fC,0.8),f'{d}/chair.webp',92)
    # 빈 의자가 앉은 그림의 의자와 같은 자리인지: 앉은 그림에서 의자 색(옅은 회색)인 곳이 빈 의자 윤곽 안에 드는 비율
    grey=fB&(B.max(2).astype(int)-B.min(2)<18)&(B.min(2)>110)&(B.max(2)<215);M['chair']['same_place']=round(float((grey&fC).sum()/max(1,grey.sum())),3)
    # 눈 조각은 얼굴 위쪽, 입 조각은 얼굴 아래쪽에서만 자른다. 입 그림에서 눈이 조금 달라져도 눈 조각을 덮지 않게 한다
    hh=neck-top;band={'eyes':(top+int(hh*.38),top+int(hh*.72)),'mouth':(top+int(hh*.66),neck)}
    eyez=np.zeros_like(fB)
    for f in sorted(glob.glob(pre+'P*.png')):
        k=re.search(r'_P\d_(\w+)\.png',f).group(1);A=load(f);df=(np.abs(A.astype(int)-Bi).sum(2)>55)&ND.binary_erosion(fB,iterations=2);y0,y1=band['mouth' if 'mouth' in k else 'eyes'];df[:y0]=False;df[y1:]=False
        df=keep(ND.binary_closing(df,iterations=1),10);m=ND.binary_dilation(df,iterations=4)&fB
        if 'eyes' in k:eyez|=ND.binary_dilation(df,iterations=7)
        save(A,soft(m,1.5),f'{d}/p_{k}.webp');fa=fg(A,small=400);M['patch'][k]=dict(pieces=int(ND.label(df)[1]),outline_overlap=round(float((fa&fB).sum()/(fa|fB).sum()),3))
    for f in sorted(glob.glob(pre+'*_full.png')):
        h=re.search(rf'sit_{who}_(\w+)_full',f).group(1);F=load(f);O=load(f.replace('_full','_only'));fF=fg(F,small=60);fO=fg(O,small=600)
        # 머리카락인 곳을 색으로 가린다. 머리카락만 그린 그림에 많고 밑그림(살·옷·의자)에는 드문 색이 머리카락 색이다.
        # 머리카락만 그린 그림의 윤곽으로 가리면 안 되는 까닭: 그 그림은 얼굴 구멍이 실제 얼굴보다 크게 뚫려 있어 귀와 턱 옆의 머리카락이 빠지고,
        # 몸 뒤로 넘어간 머리카락까지 들어 있어 그 자리의 턱·목·소매 차이가 딸려 온다(턱선이 두 줄로 보이고 얼룩이 생김).
        q=lambda a:(a[...,0]>>3).astype(int)*1024+(a[...,1]>>3).astype(int)*32+(a[...,2]>>3)
        hist=lambda a,m:ND.uniform_filter(np.bincount(q(a)[m],minlength=32768).astype(float).reshape(32,32,32),3,mode='constant')/max(1,m.sum())
        hO=hist(O,fO&(O.min(2)<232));hB=hist(B,fB);hairbin=((hO>2e-5)&(hO>3*hB)).ravel()
        diff=np.abs(F.astype(int)-Bi).sum(2)>45
        hairF=ND.binary_opening(hairbin[q(F)]&fF&diff,iterations=1)
        hairF|=(F.max(2)<120)&diff&ND.binary_dilation(hairF,iterations=3)   # 머리카락에 붙은 어두운 윤곽선
        hairF&=~eyez|(ND.binary_erosion(fO,iterations=1)&(O.min(2)<232))   # 눈 자리에서는 머리카락만 그린 그림에 실제로 있는 가닥만(눈동자 색이 머리카락 색과 같아도 딸려 오지 않게)
        vis=(fF&~fB)|ND.binary_closing(hairF,iterations=2)   # 몸 윤곽 밖에 새로 생긴 것(머리카락과 장식) + 몸 윤곽 안의 머리카락 색
        vis=keep(ND.binary_opening(vis,iterations=1),150);lab,n=ND.label(~vis);sz=ND.sum(~vis,lab,range(1,n+1));vis|=np.isin(lab,[i+1 for i,s in enumerate(sz) if s<80])
        save(F,soft(ND.binary_dilation(vis,iterations=1)&fF,1.0),f'{d}/hair_{h}_front.webp');save(O,soft(fO,0.8),f'{d}/hair_{h}_back.webp')
        st=fB|fO;M['hair'][h]=dict(restack_overlap=round(float((st&fF).sum()/(st|fF).sum()),3))
    json.dump(M,open(f'{d}/meta.json','w'),ensure_ascii=False,indent=1);return M
if __name__=='__main__':
    for w in sys.argv[3:]:
        M=run(f'{sys.argv[1]}/{w}',sys.argv[2],w);print(w,{k:M[k] for k in('top','neck','feet','cx','head_w')},M['chair']);print(' patch',{k:(v['pieces'],v['outline_overlap']) for k,v in M['patch'].items()},' hair',{k:v['restack_overlap'] for k,v in M['hair'].items()})
