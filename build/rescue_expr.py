"""로컬 옆모습 표정 그림 살리기: 표정 그림은 그림 전체가 다시 그려져 밑그림과 겹치지 않는다.
표정 그림마다 제 머리(위 끝·목·가운데)를 재서 밑그림의 머리에 크기와 자리를 맞춘 뒤, 목 위(머리)만 밑그림의 몸에 얹는다.
  python3 -I build/rescue_expr.py <out_21 폴더> <파츠 폴더> <묶음 이름>
머리 윤곽이 밑그림과 0.94 넘게 겹치고 목 이음새가 35px 안에서 맞는 것만 남긴다(손이 얼굴을 가리거나 머리 방향이 달라진 그림은 뺀다)."""
import sys,glob,os,re,json,cv2,numpy as np
from PIL import Image,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import fg,soft,save
from scipy import ndimage as ND
# 눈으로 보고 뺀 것: 손이 얼굴을 가리거나 얼굴이 뭉개진 그림
DROP={'haru_y90': ('E22',), 'haru_yl60': ('E06', 'E16', 'E18', 'E21'), 'sia_y90': ('E21', 'E24'), 'moa_yl60': ('E21',), 'moa_yl90': ('E17', 'E21'), 'teacher_y90': ('E17',), 'haru_yl90': ('E17', 'E21'), 'teacher_y60': ('E09',), 'sia_yl60': ('E21',), 'haru_y30': ('E06',), 'haru_y60': ('E16', 'E22', 'E24'), 'sia_yl90': ('E17', 'E22'), 'teacher_yl90': ('E07', 'E09', 'E13', 'E24')}  # 작화선생 왼쪽 90도는 로컬 표정을 모두 뺐었다(턱 이음새). GPT가 밑그림을 지키며 그린 표정으로 다시 채운다
# 눈으로 보고 살린 것: 이음새 수치는 컸지만(목 높이 줄이 어깨에 걸려 잘못 잰 자리) 얹은 그림에는 이음새가 보이지 않았다
KEEP={'moa_yl60': ('E04', 'E12'), 'moa_yl90': ('E01', 'E04', 'E07', 'E14', 'E24'), 'sia_y60': ('E02', 'E05', 'E07', 'E21'), 'haru_y60': ('E07',), 'haru_yl60': ('E12', 'E24'), 'moa_y30': ('E05',), 'moa_y60': ('E12',), 'sia_yl90': ('E24',), 'teacher_y60': ('E05', 'E12', 'E17', 'E18', 'E21', 'E24'), 'teacher_yl60': ('E21',), 'teacher_yl90': ('E14', 'E19')}
src,odir,s=sys.argv[1:4];d=f'{odir}/{s}';M=json.load(open(f'{d}/meta.json',encoding='utf-8'));T,N,CX=M['top'],M['neck'],M['cx']
def rgb(p):
    im=Image.open(p).convert('RGBA');bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);return np.array(bg.convert('RGB'))
B=rgb(f'{d}/B.webp');fB=fg(B)  # 밑그림은 바탕이 투명한 그림이다. 흰 바탕에 얹어 읽는다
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
    # 잰 값으로 맞춘 뒤, 머리 윤곽 겹침이 가장 커지는 크기·자리를 가까이에서 더 찾는다(목 높이를 잘못 잰 자리 보정). 1/4 크기 윤곽으로 넓게 → 좁게.
    fA=fg(A).astype(np.uint8)[::4,::4];hb=fB[::4,::4][bt//4:bn//4]
    def score(kk,cx,cy):
        m=cv2.warpAffine(fA,np.float32([[1/kk,0,cx/4],[0,1/kk,cy/4]]),(256,256),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)[bt//4:bn//4]>0
        return (m&hb).sum()/max(1,(m|hb).sum())
    best=(score(k,x-bx/k,t-bt/k),k,0,0)
    for rng,st,ks in ((72,12,(0.92,1.0,1.08)),(10,4,(0.97,1.0,1.03))):
        k0,ax0,ay0=best[1:]
        for f in ks:
            kk=k0*f
            for ax in range(ax0-rng,ax0+rng+1,st):
                for ay in range(ay0-rng,ay0+rng+1,st):
                    sc=score(kk,x-bx/kk+ax,t-bt/kk+ay)
                    if sc>best[0]:best=(sc,kk,ax,ay)
    _,k,ax,ay=best
    W=np.array(im.transform((1024,1024),Image.AFFINE,(1/k,0,x-bx/k+ax,0,1/k,t-bt/k+ay),resample=Image.BICUBIC,fillcolor='white'));fW=fg(W)
    h=slice(bt,bn);iou=(fW[h]&fB[h]).sum()/max(1,(fW[h]|fB[h]).sum())
    # 목 이음새: 목 높이에서 윤곽 가로 자리가 밑그림과 얼마나 어긋나는지
    r=lambda m:(np.where(m[bn])[0].min(),np.where(m[bn])[0].max()) if m[bn].any() else (0,0)
    off=max(abs(r(fW)[0]-r(fB)[0]),abs(r(fW)[1]-r(fB)[1]))
    ok=iou>0.94 and (off<=35 or key in KEEP.get(s,()));ok=ok and key not in DROP.get(s,());rep.append((key,round(float(iou),3),int(off),'ok' if ok else 'drop'))
    # 머리 위쪽 절반에서 밑그림 머리 밖으로 나온 것은 지우고, 이마 위는 밑그림을 쓴다: 머리카락 조각은 밑그림 머리에 맞춰 잘랐으므로 그 밖의 살은 머리카락 위로 비친다
    W[~ND.binary_dilation(fB,iterations=2)&(yy<bt+(bn-bt)//2)]=255
    top_a=np.clip((yy-(bt+0.28*(bn-bt)))/(0.10*(bn-bt)),0,1)[...,None];W=(W*top_a+B*(1-top_a)).astype(np.uint8)  # 머리 맨 위 30%는 밑그림 그대로(맨머리 윤곽이 머리카락 밖으로 나오지 않게)
    C=(W*a+B*(1-a)).astype(np.uint8);C[~ND.binary_dilation(fg(C),iterations=2)]=255;out[key]=(C,ok and key not in DROP.get(s,()))
for key,(C,ok) in out.items():
    p=f'{d}/{key}.webp'
    if ok:save(C,soft(ND.binary_fill_holes(fg(C)),1.2),p,90);M['expr'][key]={'rescued':True}  # 바탕은 투명하게(머리 뒤 조각이 가려지지 않게)
    elif os.path.exists(p):os.remove(p);M['expr'].pop(key,None)  # 빠진 표정은 목록에서도 지운다(없는 파일을 부르지 않게)
    else:M['expr'].pop(key,None) if M['expr'].get(key,{}).get('rescued') else None
    if not ok:Image.fromarray(C).save(f'/tmp/resc_{s}_{key}.png')
json.dump(M,open(f'{d}/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for r in rep:print(*r)
print(s,'kept',sum(1 for v in out.values() if v[1]),'of',len(glob.glob(f'{src}/ang_{s}_E*.png')))
