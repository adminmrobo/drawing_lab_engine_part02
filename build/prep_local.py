"""로컬(Qwen) 옆모습 그림을 가슴 위 그림의 틀에 맞춘다: 머리 크기를 정면 묶음에 맞춰 키우고, 머리 가운데를 가로 가운데로, 그림 아래 끝을 화면 아래 끝으로 옮긴다.
한 묶음의 모든 그림에 밑그림(B)에서 잰 같은 변환을 쓴다.  python3 -I build/prep_local.py <out_21 폴더> <나갈 폴더> <묶음 이름(haru_y30)> <정면 머리 높이> [키(쉼표)]"""
import sys,glob,os,re,json,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import load,fg
src,dst,s,fh=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]);keys=sys.argv[5].split(',') if len(sys.argv)>5 else None
B=load(f'{src}/ang_{s}_B.png');fB=fg(B);ys=np.where(fB)[0];top,bot=int(ys.min()),int(ys.max());wid=fB.sum(1);hw=int(np.argmax(wid[top:top+400]))+top;neck=int(np.argmin(wid[hw:hw+300]))+hw
xs=np.where(fB[top:neck])[1];hx=(xs.min()+xs.max())/2;k=min(1.5,max(1.0,fh/(neck-top)))
os.makedirs(f'{dst}/{s}',exist_ok=True)
for f in sorted(glob.glob(f'{src}/ang_{s}_*.png')):
    key=os.path.basename(f)[len('ang_'+s)+1:-4]
    if keys and not any(key.startswith(p) for p in keys):continue
    im=Image.open(f).convert('RGB').resize((1024,1024),Image.LANCZOS)
    # 나갈 그림 (x',y') ← 원본 (x,y):  x = (x'-512)/k + hx,  y = (y'-1024)/k + bot+1
    im.transform((1024,1024),Image.AFFINE,(1/k,0,hx-512/k,0,1/k,bot+1-1024/k),resample=Image.BICUBIC,fillcolor='white').save(f'{dst}/{s}/sf_{s}_{key}.png')
print(s,'scale',round(k,3),'top',top,'neck',neck,'bot',bot,'head x',round(hx))
