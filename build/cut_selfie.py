"""셀카 크기 그림(GPT 결과)을 파츠로 자른다.  python3 -I build/cut_selfie.py <out 폴더> <파츠 폴더> <이름>
B(머리카락 없는 밑그림) · P1~P5(눈·입 조각: B와 달라진 곳만) · E01~E24(표정: 얼굴 전체를 바꿔 끼우는 그림 + 머리 밖 만화 효과 fx)
머리 모양 H: back = 머리카락만 그린 그림 전체(몸 뒤), front = 얼굴과 함께 그린 그림에서 머리카락이 보이는 자리(몸 앞)
쌓는 순서: hair back → 몸(B 또는 표정) → 눈·입 조각 → hair front → fx.  모두 1024×1024."""
import sys,glob,json,os,re,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ND
S=1024
def load(p):return np.array(Image.open(p).convert('RGB').resize((S,S),Image.LANCZOS))
def fg(a,small=None):
    w=(a.min(2)>238);lab,n=ND.label(w);edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0};bg=np.isin(lab,list(edge))
    if small:
        sz=ND.sum(w,lab,range(1,n+1))
        for i in range(1,n+1):
            if i not in edge and sz[i-1]>=small:bg|=lab==i
    return ~bg
def soft(m,r):return np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)))
def save(img,m,p,q=None):
    a=(m*255).astype(np.uint8) if m.dtype==bool else m
    im=Image.fromarray(np.dstack([img.astype(np.uint8),a]))
    im.save(p,lossless=True) if q is None else im.save(p,quality=q,method=6)
def keep(m,mn):
    lab,n=ND.label(m)
    if not n:return m
    sz=ND.sum(m,lab,range(1,n+1));return np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=mn])
def run(src,odir,who):
    d=f'{odir}/{who}';os.makedirs(d,exist_ok=True)
    B=load(f'{src}/sf_{who}_B.png');fB=fg(B);Bi=B.astype(int)
    ys=np.where(fB)[0];top=int(ys.min());wid=fB.sum(1);hw=int(np.argmax(wid[top:top+S//2]))+top   # 머리가 가장 넓은 줄
    neck=int(np.argmin(wid[hw:hw+S//3]))+hw;xs=np.where(fB[hw])[0];cx=int((xs.min()+xs.max())//2)
    M=dict(size=[S,S],top=top,neck=neck,cx=cx,head_w=int(xs.max()-xs.min()),order=['hair back','body or expression','eye/mouth patch','hair front','fx'],patch={},expr={},hair={})
    save(B,soft(fB,0.8),f'{d}/B.webp',92)
    # 위에서 본 그림은 턱이 옷깃 위로 내려와, 실루엣이 가장 좁은 줄(neck)보다 아래에 입이 있다. 그 묶음만 눈·입 조각의 범위를 아래로 넓힌다
    head=np.zeros_like(fB);head[top:neck+(int(0.3*(neck-top)) if who.endswith('_hi') else 0)]=True
    for f in sorted(glob.glob(f'{src}/sf_{who}_P*.png')):
        k=re.search(r'_P\d_(\w+)\.png',f).group(1);A=load(f);df=(np.abs(A.astype(int)-Bi).sum(2)>55)&ND.binary_erosion(fB,iterations=4)&head
        df=keep(ND.binary_closing(df,iterations=2),60);m=ND.binary_dilation(df,iterations=7)&fB
        save(A,soft(m,3),f'{d}/p_{k}.webp');fa=fg(A);M['patch'][k]=dict(pieces=int(ND.label(df)[1]),outline_overlap=round(float((fa&fB).sum()/(fa|fB).sum()),3))
    for f in sorted(glob.glob(f'{src}/sf_{who}_E*.png')):
        k=re.search(r'_(E\d\d)_(\w+)\.png',f);A=load(f);fa=fg(A)
        body=keep(fa&ND.binary_dilation(fB,iterations=10),5000);fx=keep(fa&~ND.binary_dilation(body,iterations=3),30)
        save(A,soft(body,0.8),f'{d}/{k.group(1)}.webp',92);e=dict(slug=k.group(2),head_overlap=round(float((fa&fB&head).sum()/((fa|fB)&head&ND.binary_dilation(fB,iterations=10)).sum()),3),fx=bool(fx.sum()>200))
        if e['fx']:save(A,soft(ND.binary_dilation(fx,iterations=1)&fa,1),f'{d}/{k.group(1)}_fx.webp')
        M['expr'][k.group(1)]=e
    for f in sorted(glob.glob(f'{src}/sf_{who}_*_full.png')):
        h=re.search(rf'sf_{who}_(\w+)_full',f).group(1);F=load(f);O=load(f.replace('_full','_only'));fF=fg(F);fO=fg(O,small=4000)
        vis=ND.binary_opening((np.abs(F.astype(int)-Bi).sum(2)>45)|(fF&~fB),iterations=3);vis=keep(vis,1500)&ND.binary_dilation(fO,iterations=6)
        eb=np.zeros_like(vis);eb[top+int((neck-top)*.42):top+int((neck-top)*.98)]=True;face=ND.binary_erosion(fB,iterations=6)&eb   # 얼굴 안쪽에서는 머리카락만 그린 그림에 실제로 있는 자리만
        vis&=~face|ND.binary_erosion(fO,iterations=1)
        # 머리카락만 그린 그림에서 흰 자리(머리카락 가닥 사이의 틈)인데 옷·살 위이고 밑그림과 조금만 다른 곳은 옷 주름 차이다. 머리카락이 아니므로 뺀다
        vis&=~((O.min(2)>238)&fB&(np.abs(F.astype(int)-Bi).sum(2)<130))
        # 머리카락만 그린 그림에는 몸 뒤로 넘어간 머리카락도 있다. 그 자리에서 얹은 그림이 옷 색(밝고 옅은 색)이고 밑그림과 조금만 다르면 옷 주름 차이이므로 뺀다
        vis&=~((F.min(2)>150)&(F.max(2).astype(int)-F.min(2)<45)&fB&(B.min(2)>150)&(np.abs(F.astype(int)-Bi).sum(2)<130))
        # 턱 아래 가운데(목과 옷깃)에서는, 얹은 그림의 색이 머리카락만 그린 그림의 색과 다르면 머리카락이 아니다. 얹은 그림에서 목이나 옷깃이 밑그림과 조금 다르게 그려져 겹선이 생기는 것을 막는다
        nz=np.zeros_like(vis);nz[top+int((neck-top)*.8):neck+int((neck-top)*.45),cx-int(M['head_w']*.42):cx+int(M['head_w']*.42)]=True
        vis&=~(nz&ND.binary_erosion(fB,iterations=3)&(np.abs(F.astype(int)-O.astype(int)).sum(2)>100))
        vis=ND.binary_closing(vis,iterations=1);lab,n=ND.label(~vis);sz=ND.sum(~vis,lab,range(1,n+1));vis|=np.isin(lab,[i+1 for i,s in enumerate(sz) if s<150])
        save(F,soft(ND.binary_dilation(vis,iterations=1)&fF,1.2),f'{d}/hair_{h}_front.webp');save(O,soft(fO,0.8),f'{d}/hair_{h}_back.webp')
        st=fB|fO;M['hair'][h]=dict(restack_overlap=round(float((st&fF).sum()/(st|fF).sum()),3))
    json.dump(M,open(f'{d}/meta.json','w'),ensure_ascii=False,indent=1);return M
if __name__=='__main__':
    for w in sys.argv[3:]:
        M=run(sys.argv[1],sys.argv[2],w);print(w,{k:M[k] for k in('top','neck','cx','head_w')});print(' patch',{k:(v['pieces'],v['outline_overlap']) for k,v in M['patch'].items()});print(' expr head overlap',{k:v['head_overlap'] for k,v in M['expr'].items()});print(' fx',[k for k,v in M['expr'].items() if v['fx']]);print(' hair',{k:v['restack_overlap'] for k,v in M['hair'].items()})
