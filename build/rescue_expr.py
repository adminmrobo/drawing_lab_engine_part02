"""로컬 옆모습 표정 그림 살리기: 표정 그림은 그림 전체가 다시 그려져 밑그림과 겹치지 않는다.
표정 그림마다 제 머리(위 끝·목·가운데)를 재서 밑그림의 머리에 크기와 자리를 맞춘 뒤, 목 위(머리)만 밑그림의 몸에 얹는다.
  python3 -I build/rescue_expr.py <out_21 폴더> <파츠 폴더> <묶음 이름>
머리 윤곽이 밑그림과 0.94 넘게 겹치고 목 이음새가 35px 안에서 맞는 것만 남긴다(손이 얼굴을 가리거나 머리 방향이 달라진 그림은 뺀다)."""
import sys,glob,os,re,json,numpy as np
from PIL import Image,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import fg
from scipy import ndimage as ND
# 눈으로 보고 뺀 것: 손이 얼굴을 가리거나 얼굴이 뭉개진 그림
DROP={'sia_y90':('E24',),'haru_yl90':('E17','E21')}
src,odir,s=sys.argv[1:4];d=f'{odir}/{s}';M=json.load(open(f'{d}/meta.json',encoding='utf-8'));T,N,CX=M['top'],M['neck'],M['cx']
B=np.array(Image.open(f'{d}/B.webp').convert('RGB'));fB=fg(B)
def meas(f):
    ys=np.where(f)[0];top=int(ys.min());wid=f.sum(1);hw=int(np.argmax(wid[top:top+400]))+top;neck=int(np.argmin(wid[hw:hw+300]))+hw;xs=np.where(f[top:neck])[1];return top,neck,(xs.min()+xs.max())/2
bt,bn,bx=meas(fB);yy=np.arange(1024)[:,None];a=np.clip((bn+6-yy)/24,0,1)  # 목 언저리에서 24px에 걸쳐 섞는다
a=np.repeat(a,1024,1)[...,None];out={};rep=[]
for f in sorted(glob.glob(f'{src}/ang_{s}_E*.png')):
    key=re.search(r'_(E\d\d)_',f).group(1);im=Image.open(f).convert('RGB').resize((1024,1024),Image.LANCZOS);A=np.array(im)
    try:t,n,x=meas(fg(A))
    except Exception:rep.append((key,'measure failed'));continue
    k=(bn-bt)/(n-t)
    if not 0.7<k<1.6:rep.append((key,f'scale {k:.2f}'));continue
    W=np.array(im.transform((1024,1024),Image.AFFINE,(1/k,0,x-bx/k,0,1/k,t-bt/k),resample=Image.BICUBIC,fillcolor='white'));fW=fg(W)
    h=slice(bt,bn);iou=(fW[h]&fB[h]).sum()/max(1,(fW[h]|fB[h]).sum())
    # 목 이음새: 목 높이에서 윤곽 가로 자리가 밑그림과 얼마나 어긋나는지
    r=lambda m:(np.where(m[bn])[0].min(),np.where(m[bn])[0].max()) if m[bn].any() else (0,0)
    off=max(abs(r(fW)[0]-r(fB)[0]),abs(r(fW)[1]-r(fB)[1]))
    ok=iou>0.94 and off<=35;ok=ok and key not in DROP.get(s,());rep.append((key,round(float(iou),3),int(off),'ok' if ok else 'drop'))
    # 머리 위쪽 절반에서 밑그림 머리 밖으로 나온 것은 지우고, 이마 위는 밑그림을 쓴다: 머리카락 조각은 밑그림 머리에 맞춰 잘랐으므로 그 밖의 살은 머리카락 위로 비친다
    W[~ND.binary_dilation(fB,iterations=2)&(yy<bt+(bn-bt)//2)]=255
    top_a=np.clip((yy-(bt+0.28*(bn-bt)))/(0.10*(bn-bt)),0,1)[...,None];W=(W*top_a+B*(1-top_a)).astype(np.uint8)  # 머리 맨 위 30%는 밑그림 그대로(맨머리 윤곽이 머리카락 밖으로 나오지 않게)
    C=(W*a+B*(1-a)).astype(np.uint8);C[~ND.binary_dilation(fg(C),iterations=2)]=255;out[key]=(C,ok and key not in DROP.get(s,()))
for key,(C,ok) in out.items():
    p=f'{d}/{key}.webp'
    if ok:Image.fromarray(C).save(p,quality=90);M['expr'][key]={'rescued':True}
    elif os.path.exists(p):os.remove(p)
    if not ok:Image.fromarray(C).save(f'/tmp/resc_{s}_{key}.png')
json.dump(M,open(f'{d}/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for r in rep:print(*r)
print(s,'kept',sum(1 for v in out.values() if v[1]),'of',len(glob.glob(f'{src}/ang_{s}_E*.png')))
