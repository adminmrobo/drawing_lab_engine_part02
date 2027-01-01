"""기준 전신 그림에 없는 것을 로컬 라이브러리의 운동복 시트(L3345 시아, L3346 모아, L3347 작화선생)와 표정 라이브러리의 작화선생 시트에서 옮겨 온다.
crown(): 뒤 그림에서 잘린 정수리(시아·작화선생) · add(): 모아 프릴 머리띠, 작화선생 연필"""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import seg
LIB='fruitfly-lab-expressions-for-lacal-LLM '
op=lambda f:np.array(Image.open(f'src/{f}.webp').convert('RGB'))
def solid(a): # 바깥 흰 바탕을 뺀 그림 영역
    l,_=nd.label(a.min(2)>238);b=np.unique(np.r_[l[0],l[:,0],l[:,-1]]);return ~np.isin(l,b[b>0])
def rs(a,w,h):return np.array(Image.fromarray(a).resize((w,h),Image.LANCZOS))
def crown(n,A,P,dy):
    f={'sia':('L3345',(760,0,960,120)),'teacher':('L3347',(440,0,640,120))}[n];x0,y0,x1,y1=f[1];S=op(f[0])[y0:y1,x0:x1];m=solid(S)
    F=np.array(Image.open(f'{n}_front.png').convert('RGB'));top=int(np.where((F.min(2)<120).sum(1)>3)[0][0]);pad=dy-top
    h=P['hair_back'];r=np.where(h[3])[0];a,b=int(r.min()),int(r.max())+1;W=b-a   # 4번째 줄: 잘린 선 바로 아래
    wd=m.sum(1);t=int(np.where(wd>3)[0][0]);full=h.sum(1)[:90].max();sc=full/wd[:90].max();H=pad+3;rows=int(np.argmin(np.abs(wd[t:t+60]*sc-W)))+1
    q=np.where(m[t+rows-1])[0];c=S[t:t+rows,q.min():q.max()+1];cm=m[t:t+rows,q.min():q.max()+1]
    C=rs(c,W,H).astype(float);M=rs((cm*255).astype(np.uint8),W,H)>127
    ref=np.median(A[4:12][h[4:12]],0)-np.median(C[-8:][M[-8:]],0);C=np.clip(C+ref,0,255)   # 색을 기준 그림에 맞춤
    for i in range(3):C[H-1-i]=C[H-1-i]*(.25+.25*i)+A[2-i,a:b]*(.75-.25*i) if 0 else C[H-1-i]
    N=np.full((A.shape[0]+pad,)+A.shape[1:],255,np.uint8);N[pad:]=A;Q={k:np.vstack([np.zeros((pad,A.shape[1]),bool),v]) for k,v in P.items()}
    k=M;N[:H,a:b][k]=C[k].astype(np.uint8);Q['hair_back'][:H,a:b]|=k
    print(' ',n,'정수리',pad,'px, 원본 줄',rows,'폭배율',round(W/wd[t+rows-1],2),'세로배율',round(H/rows,2));return N,Q,dy-pad,pad
def add(n,view,A):
    """(이름, 투명 그림, bbox, 출처)"""
    if n=='moa':
        S=op('L3346');ox=180 if view=='front' else 780;c=S[0:75,ox:ox+240];m=solid(c);i=Image.new('L',(240*4,75*4),0);d=ImageDraw.Draw(i)
        Z=lambda P:[(x*4/3,y*4/3) for x,y in P];PO=[(205,212),(205,120),(260,40),(355,5),(450,40),(505,120),(505,188),(470,186),(462,140),(425,90),(355,58),(290,88),(250,140),(240,205)];PO=PO if view=='front' else [(720-x,y) for x,y in PO];d.polygon(Z(PO),fill=255)
        poly=np.array(i.resize((240,75),1))>127;a=c.astype(int);hair=(a[...,0]-a[...,2]>28);hair=nd.binary_opening(hair,np.ones((2,2)))
        k=poly&m&~hair;l,q=nd.label(k,np.ones((3,3)));z=nd.sum(k,l,range(1,q+1));k=l==1+int(np.argmax(z));k=nd.binary_closing(k);sc=1.51;src=(118.9 if view=='front' else 120,20.7 if view=='front' else 19)
        if view=='front':dst=(171,24)
        else:
            b=A.astype(int).min(2)<225;dst=(float(np.where(b[40:90])[1].mean()),float(np.where(b.sum(1)>3)[0][0]))
        nm,sr='headband',LIB+'L3346'
    elif n=='teacher' and view=='front':   # 뒤에서는 끝만 조금 보여 2D로 만들지 않음
        S=np.array(Image.open('src/teacher_sheet.png').convert('RGB'));c=S[115:180,855:895];a=c.astype(int)
        i=Image.new('L',(160,260),0);ImageDraw.Draw(i).polygon([((845+x/7.25-855)*4,(105+y/7.25-115)*4) for x,y in((170,338),(170,290),(225,228),(262,172),(292,158),(290,190),(252,250),(192,346))],fill=255);k=np.array(i.resize((40,65),1))>127
        sc=.72;src=(869.8-855,151.9-115);dst=(213,99);nm,sr='pencil_L','fruitfly-lab-expressions refs/original/teacher_sheet.png'
    else:return None
    Y,X=np.where(k);x0,x1,y0,y1=X.min(),X.max()+1,Y.min(),Y.max()+1;w,h=int(round((x1-x0)*sc)),int(round((y1-y0)*sc))
    rgb=c[y0:y1,x0:x1].copy();kk=k[y0:y1,x0:x1];ix=nd.distance_transform_edt(~kk,return_indices=True)[1];rgb=rgb[ix[0],ix[1]]   # 가장자리 색 번짐 방지
    im=np.dstack([rs(rgb,w,h),rs((kk*255).astype(np.uint8),w,h)]);L=int(round(dst[0]+(x0-src[0])*sc));T=int(round(dst[1]+(y0-src[1])*sc))
    return nm,im,[L,T,L+w,T+h],sr
def pad_top(A,P,dy,p):
    N=np.full((A.shape[0]+p,)+A.shape[1:],255,np.uint8);N[p:]=A;return N,{k:np.vstack([np.zeros((p,A.shape[1]),bool),v]) for k,v in P.items()},dy-p,p
