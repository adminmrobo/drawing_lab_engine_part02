# 조작판에 쓰는 작은 그림: 표정(얼굴), 머리 모양(머리 전체), 손짓(상반신). 파츠를 화면과 같은 순서로 겹쳐 잘라 112px로 줄인다.
# 쓰는 법: python3 -I build/make_thumbs.py
import json,os,glob
from PIL import Image
P='docs/view2d_selfie/parts/';T='docs/view2d_selfie/thumbs/'
def L(w,n):
    f=f'{P}{w}/{n}.webp';return Image.open(f).convert('RGBA') if os.path.exists(f) else None
def comp(w,face='B',hs='H00',gest=None):
    c=Image.new('RGBA',(1024,1024),(255,255,255,255))
    for n in (f'hair_{hs}_back',face,f'hair_{hs}_front',(face+'_fx') if face!='B' else None,('g_'+gest) if gest else None):
        im=L(w,n) if n else None
        if im:c.alpha_composite(im)
    return c.convert('RGB')
def crop(im,cx,cy,side,out):
    x0,y0=int(cx-side/2),int(cy-side/2);b=Image.new('RGB',(int(side),int(side)),'white');b.paste(im,(-x0,-y0));b.resize((112,112),Image.LANCZOS).save(out,quality=82,method=6)
n=0
for w in ('haru','moa','sia','teacher'):
    m=json.load(open(f'{P}{w}/meta.json',encoding='utf-8'));os.makedirs(T+w,exist_ok=True);cx,top,neck,hw=m['cx'],m['top'],m['neck'],m['head_w']
    fs=max(hw*1.45,(neck-top)*1.25);fc=(top+neck)/2+10
    for e in ['B']+sorted(m['expr']):crop(comp(w,e),cx,fc,fs,f'{T}{w}/{e}.webp');n+=1
    for h in m['hair']:crop(comp(w,'B',h),cx,fc+40,fs*1.5,f'{T}{w}/{h}.webp');n+=1
    for g in m.get('gesture',{}):crop(comp(w,'B','H00',g),512,512+60,900,f'{T}{w}/{g}.webp');n+=1
    crop(comp(w),512,572,900,f'{T}{w}/G0.webp');n+=1
print(n,'thumbs')
