"""작화선생의 연필은 왼쪽 귀에 꽂혀 있다. 카메라가 캐릭터의 오른쪽에 있는 자리(y60·y90·y135)에서는 왼쪽 귀가 보이지 않으므로 연필도 보이면 안 된다.
로컬 그림은 그 자리에서도 보이는 귀(오른쪽 귀)에 연필을 그렸다. 머리카락 조각에서 연필 색(노랑)을 찾아 지우고, 둘레의 머리카락 색으로 메운다.
  python3 -I build/remove_pencil.py <파츠 폴더> <묶음 이름> [left]
30도 자리(y30)는 왼쪽 귀가 그림 오른쪽에 조금 보이므로, 그림 왼쪽(가까운 오른쪽 귀)에 그려진 연필만 지운다(left)."""
import sys,glob,json,cv2,numpy as np
from PIL import Image
from scipy import ndimage as ND
odir,s=sys.argv[1:3];side=sys.argv[3] if len(sys.argv)>3 else 'all';d=f'{odir}/{s}';tot=0;CX=json.load(open(f'{d}/meta.json',encoding='utf-8'))['cx']
HEAD=np.array(Image.open(f'{d}/B.webp').convert('RGBA'))[...,3]>40
for p in sorted(glob.glob(f'{d}/hair_*_front.webp'))+sorted(glob.glob(f'{d}/hair_*_back.webp')):
    A=np.array(Image.open(p).convert('RGBA'));r,g,b,a=[A[...,i].astype(int) for i in range(4)]
    lum=(r*3+g*6+b)//10
    # 작화선생의 머리카락은 남색(파랑이 빨강보다 세다). 머리카락 조각 안의 따뜻한 색(노랑 몸통, 나무색 끝, 살색으로 그려진 연필)은 모두 연필이다
    yel=(a>40)&(r>b+15)&(lum>105)
    if yel.sum()<60:continue
    lab,n=ND.label(ND.binary_closing(yel,iterations=2));idx=range(1,n+1);sz=ND.sum(yel,lab,idx);cxs=[c[1] for c in ND.center_of_mass(yel,lab,idx)]
    # side='left'이면 그림 왼쪽(가까운 쪽 귀)에 있는 연필만 지운다
    m=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>=60 and (side=='all' or cxs[i]<CX)])
    if not m.any():continue
    m=ND.binary_dilation(m,iterations=11)&(a>0)             # 윤곽선과 심까지
    # 지운 자리는 둘레 머리카락의 가운데 색으로 칠하고 가장자리만 흐리게 섞는다(둘레 색을 끌어오는 방식은 노란 얼룩이 남았다)
    ring=ND.binary_dilation(m,iterations=16)&~m&(a>40)&(b>=r)
    col=np.median(A[...,:3][ring],axis=0) if ring.sum()>50 else np.median(A[...,:3][(a>40)&(b>=r)],axis=0)
    w=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None];rgb=(A[...,:3]*(1-w)+col*w).astype(np.uint8);rgb[m]=col.astype(np.uint8)
    near=ND.binary_dilation(m,iterations=8)&(a>0)&(lum>135);rgb[near]=col.astype(np.uint8);m=m|near  # 연필 둘레에 남은 밝은 부스러기
    hair=(a>40)&~m&(b>=r);keep=ND.binary_closing(hair,iterations=12)|hair|HEAD  # 머리(밑그림) 위에 있던 연필 자리는 머리카락으로 덮고, 머리 밖으로 나와 있던 자리만 비운다
    A[...,:3]=rgb;A[...,3]=np.where(m&~keep,0,A[...,3])
    # 연필 자리에 뚫려 있던 구멍(살색으로 그려진 연필은 머리카락 조각에서 빠져 밑그림의 맨머리가 비쳤다)을 머리카락 색으로 막는다
    hole=ND.binary_closing(m,iterations=5)&HEAD&(A[...,3]<200)
    A[hole,:3]=col.astype(np.uint8);A[hole,3]=255;tot+=int(m.sum())
    Image.fromarray(A).save(p,lossless=True)
M=json.load(open(f'{d}/meta.json',encoding='utf-8'));M['pencil_removed']=tot;json.dump(M,open(f'{d}/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(s,'removed px',tot)
