"""가슴 위 그림의 눈·입 조각과 머리카락 조각만 다시 자른다(밑그림·표정·손짓은 그대로 두고 meta.json의 해당 값만 고친다).
  python3 -I build/recut_parts.py <원본 폴더> <파츠 폴더> <이름>
기록 90에서 앉은 온몸에 쓴 방법을 가슴 위 그림에도 쓴다.
 1) 눈 조각은 입보다 위에서만, 입 조각은 입 높이부터 아래에서만 자른다. 입 그림에서 눈이 조금 달라져도 눈 조각을 덮지 않는다.
 2) 머리카락 앞 조각은 윤곽이 아니라 색으로 가린다: 머리카락만 그린 그림에 많고 밑그림(살·옷)에는 드문 색 + 밑그림과 달라진 곳.
    몸 윤곽 밖에 새로 생긴 것(머리띠·리본·번)은 그대로, 윤곽 안의 흰 장식은 머리카락만 그린 그림에 있는 자리만 살린다."""
import sys,glob,json,os,re,numpy as np
from scipy import ndimage as ND
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import load,fg,soft,save,keep
def run(src,odir,who):
    d=f'{odir}/{who}';M=json.load(open(f'{d}/meta.json',encoding='utf-8'));top,neck,cx=M['top'],M['neck'],M['cx']
    B=load(f'{src}/sf_{who}_B.png');fB=fg(B);Bi=B.astype(int);S=B.shape[0]
    lim=neck+(int(0.3*(neck-top)) if who.endswith('_hi') else 0);head=np.zeros_like(fB);head[top:lim]=True
    D=lambda A:ND.binary_closing((np.abs(A.astype(int)-Bi).sum(2)>55)&ND.binary_erosion(fB,iterations=4)&head,iterations=2)
    # 입 높이: 입을 크게 벌린 그림에서 달라진 곳 가운데 가장 큰 덩어리의 위 끝
    split=None;f5=glob.glob(f'{src}/sf_{who}_P5_*.png')
    if f5:
        lab,n=ND.label(D(load(f5[0])))
        if n:
            # 입은 얼굴 아래쪽에 있다: 무게중심이 머리 높이의 55%보다 아래인 덩어리 가운데 가장 큰 것(그림 전체가 조금씩 다시 그려진 묶음에서 다른 덩어리를 입으로 잡지 않게)
            idx=range(1,n+1);sz=np.array(ND.sum(np.ones_like(lab),lab,idx));cy=np.array([c[0] for c in ND.center_of_mass(np.ones_like(lab),lab,idx)]);sz[cy<top+0.55*(lim-top)]=0
            if sz.max()>0:split=int(np.where(lab==1+int(np.argmax(sz)))[0].min())-12
    M['mouth_top']=split;eyez=np.zeros_like(fB)
    for f in sorted(glob.glob(f'{src}/sf_{who}_P*.png')):
        k=re.search(r'_P\d_(\w+)\.png',f).group(1);A=load(f);df=D(A)
        if split:
            if 'mouth' in k:df[:split]=False
            else:df[split:]=False
        df=keep(df,60);m=ND.binary_dilation(df,iterations=7)&fB
        if 'mouth' not in k:eyez|=ND.binary_dilation(df,iterations=10)
        save(A,soft(m,3),f'{d}/p_{k}.webp');M['patch'].setdefault(k,{})['pieces']=int(ND.label(df)[1])
    q=lambda a:(a[...,0]>>3).astype(int)*1024+(a[...,1]>>3).astype(int)*32+(a[...,2]>>3)
    hist=lambda a,m:ND.uniform_filter(np.bincount(q(a)[m],minlength=32768).astype(float).reshape(32,32,32),3,mode='constant')/max(1,m.sum())
    hB=hist(B,fB)
    for f in sorted(glob.glob(f'{src}/sf_{who}_*_full.png')):
        h=re.search(rf'sf_{who}_(\w+)_full',f).group(1);F=load(f);O=load(f.replace('_full','_only'));fF=fg(F);fO=fg(O,small=4000)
        hO=hist(O,fO&(O.min(2)<232));hairbin=((hO>2e-5)&(hO>3*hB)).ravel();diff=np.abs(F.astype(int)-Bi).sum(2)>45
        hairF=ND.binary_opening(hairbin[q(F)]&fF&diff,iterations=2)   # 2번 깎아 가는 선(얹은 그림에서 조금 달라진 턱선 따위)은 버린다
        hairF|=(F.max(2)<120)&diff&ND.binary_dilation(hairF,iterations=4)                       # 머리카락에 붙은 어두운 윤곽선
        crown=np.zeros_like(fB);crown[:top+int((neck-top)*.4)]=True
        hairF|=(F.min(2)>225)&diff&fB&(crown|ND.binary_erosion(fO,iterations=2))                         # 윤곽 안의 흰 장식(머리띠 주름): 정수리 쪽의 흰색은 모두 장식이다(맨머리에는 흰색이 없다)
        hairF&=~eyez|(ND.binary_erosion(fO,iterations=1)&(O.min(2)<232))                          # 눈 자리: 머리카락만 그린 그림에 실제로 있는 가닥만
        vis=(fF&~fB)|ND.binary_closing(hairF,iterations=3)
        vis=keep(ND.binary_opening(vis,iterations=1),600);lab,n=ND.label(~vis);sz=ND.sum(~vis,lab,range(1,n+1));vis|=np.isin(lab,[i+1 for i,s in enumerate(sz) if s<200])
        # 정수리 쪽 마무리 두 가지. ① 머리카락으로 둘러싸인 구멍(머리끈 속 따위)은 메운다. ② 얹은 그림에서는 머리가 조금 작게 그려져
        #   맨머리 밑그림이 머리카락 밖으로 삐져나오는 곳이 있다. 그 자리는 얹은 그림이 흰 바탕이므로, 흰색 그대로 덮어 맨머리를 가린다(무대 바탕이 흰색이라 보이지 않는다)
        ce=top+int((neck-top)*.4);vis[:ce]|=ND.binary_fill_holes(vis[:ce])&fF[:ce]
        stick=np.zeros_like(vis);stick[:ce]=ND.binary_opening((fB&~fF)[:ce],iterations=2);M.setdefault('scalp_cover',{})[h]=int(stick.sum())
        save(F,soft((ND.binary_dilation(vis,iterations=1)&fF)|ND.binary_dilation(stick,iterations=2),1.2),f'{d}/hair_{h}_front.webp');save(O,soft(fO,0.8),f'{d}/hair_{h}_back.webp')
        st=fB|fO;M['hair'][h]=dict(restack_overlap=round(float((st&fF).sum()/(st|fF).sum()),3))
    json.dump(M,open(f'{d}/meta.json','w'),ensure_ascii=False,indent=1);return M
if __name__=='__main__':
    for w in sys.argv[3:]:
        M=run(sys.argv[1],sys.argv[2],w);print(w,'mouth_top',M['mouth_top'],{k:v['pieces'] for k,v in M['patch'].items()},{k:v['restack_overlap'] for k,v in M['hair'].items()})
