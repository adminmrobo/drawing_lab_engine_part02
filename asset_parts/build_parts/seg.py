"""기준 전신 그림(앞·뒤)을 파츠로 나눈다. 왼쪽·오른쪽은 캐릭터 기준."""
import numpy as np,cv2
from scipy import ndimage as nd
from PIL import Image,ImageDraw
J={ # 관절 높이(px, 올린 앞모습 기준), 가운데 x, 바닥
'haru':dict(el=370,wr=490,kn=707,an=935,cx=186,so=983),'moa':dict(el=365,wr=488,kn=702,an=940,cx=170,so=991),
'sia':dict(el=356,wr=484,kn=697,an=943,cx=172,so=995),'teacher':dict(el=372,wr=492,kn=712,an=946,cx=171,so=998)}
mir=lambda P,c:[(2*c-x,y) for x,y in P]
H={'haru':dict(ahoge=[(165,5),(218,5),(218,44),(190,48),(176,46),(165,40)],bun_R=[(82,36),(138,42),(143,52),(136,70),(129,88),(123,108),(119,133),(82,136)],
 side_R=[(130,150),(150,150),(157,166),(153,190),(152,250),(144,300),(156,372),(126,362),(117,300),(133,250),(136,215),(136,165)]),
'moa':dict(side_R=[(118,140),(130,146),(141,185),(145,210),(136,240),(145,280),(145,336),(112,326),(102,280),(104,240),(121,205),(120,150)],
 side_L=[(210,145),(226,150),(219,200),(237,240),(237,265),(233,332),(205,332),(195,290),(205,250),(198,205),(208,180)]),
'sia':dict(side_R=[(120,128),(142,136),(137,160),(137,200),(122,250),(120,290),(136,340),(110,320),(105,285),(110,240),(122,200),(122,150)]),
'teacher':dict(side_R=[(90,70),(128,70),(133,110),(146,135),(152,180),(90,180)],side_L=[(204,90),(214,70),(242,70),(242,180),(190,180),(197,135),(204,120)])}
H['haru']['bun_L']=mir(H['haru']['bun_R'],185.5);H['haru']['side_L']=mir(H['haru']['side_R'],185.5);H['sia']['side_L']=mir(H['sia']['side_R'],172)
CROWN={'haru':[(125,40),(246,40),(246,172),(222,172),(212,150),(160,150),(150,172),(125,172)],'moa':[(95,15),(236,15),(236,100),(214,150),(126,150),(106,140),(95,100)],
'sia':[(100,5),(240,5),(236,110),(212,140),(132,140),(108,110)],'teacher':[(90,5),(245,5),(245,180),(90,180)]}
JAW={'haru':[(148,160),(168,185),(186,195),(204,185),(224,160)],'moa':[(128,140),(150,167),(170,178),(190,167),(210,142)],'sia':[(133,142),(153,162),(172,169),(191,161),(210,142)],'teacher':[(138,128),(150,151),(171,165),(192,151),(207,128)]}
EYE={'haru':[(145,124,178,151),(197,124,229,151)],'moa':[(123,104,159,130),(184,104,218,130)],'sia':[(130,99,164,121),(182,99,215,121)],'teacher':[(135,93,161,109),(180,93,210,109)]}
def poly(s,P):
    i=Image.new('1',(s[1],s[0]));ImageDraw.Draw(i).polygon(P,fill=1,outline=1);return np.array(i)
def classes(A,n,dy=0):
    """0 배경 1 살 2 머리 3 티셔츠 4 반바지 5 흰 장식"""
    a=A.astype(int);r,g,b=a[...,0],a[...,1],a[...,2];mx,mn=a.max(2),a.min(2);sat=mx-mn;lum=a.mean(2);h,w=lum.shape;Y,X=np.mgrid[:h,:w];y=Y+dy
    bg=mn>241;so=J[n]['so'];line=(y>so-9)&(lum<110)&(nd.uniform_filter1d((lum<110).astype(float),31,axis=1)>.9);bg|=line|(y>so+4)
    L=np.zeros((h,w),int)
    dark=lum<48
    if n=='haru':
        L[(r-g>70)&(b-g>-5)]=2;L[(b-r>30)&(lum<130)]=2;L[(r>200)&(r-b>25)&(g-b>8)]=1
        L[(sat<32)&(lum>125)&(mn<=241)]=3;L[(sat<16)&(lum>52)&(lum<115)&(y>440)]=4
    elif n=='moa':
        L[(r-b>25)&(r<216)&(y<395)]=2;L[(r>216)&(r-b>25)]=1;L[(r-b>25)&(y>=395)]=1
        L[(sat<22)&(lum>125)]=3;L[(sat<22)&(lum>50)&(lum<118)&(y>440)]=4
    else:
        L[(lum<118)&(y<400)&(r-b<22)]=2;L[(r>150)&(r-b>24)]=1;L[(sat<26)&(lum>122)]=3
        L[(sat<22)&(lum>48)&(lum<120)&(y>428)]=4
        dark=(lum<48)&(y>400)
    if n=='haru':dark&=~(b-r>22)
    if n in('sia','teacher'):
        q=L==2;L[q&~nd.binary_opening(q,np.ones((3,3)))&(y>185)]=0
        if n=='teacher':L[(L==2)&(y>182)]=0
    gy=so-6;ro=np.where((np.abs(y-gy)<2).any(1))[0][0]-4;col=nd.binary_dilation(~bg[ro],iterations=2);bg|=(y>gy-5)&~col[None,:]
    L[dark|bg]=0
    for c in (1,2,3,4): # 아주 작은 얼룩은 지우고 가까운 쪽에 맡긴다
        l,k=nd.label(L==c);z=nd.sum(L==c,l,range(1,k+1)) if k else [];L[np.isin(l,1+np.where(np.array(z)<14)[0])]=0
    fg=~bg;_,ix=nd.distance_transform_edt(L==0,return_indices=True);F=L[ix[0],ix[1]];F[~fg]=0
    l,k=nd.label(fg,np.ones((3,3)));z=nd.sum(fg,l,range(1,k+1));F[~np.isin(l,1+np.where(z>150)[0])]=0
    if n=='moa':
        F[(F==1)&(y<76)]=2
    return F,y,X
def limbs(F,y,X,n,P,cx,flip):
    j=J[n];sk=F==1;S=lambda c:('L' if c else 'R')
    l,k=nd.label(sk&(y>285));leg=np.zeros(F.shape,bool);arm0=leg.copy()
    for c in range(1,k+1):
        m=l==c
        if m.sum()<40:continue
        if (y[m].max()>700):leg|=m
        elif y[m].max()>420:arm0|=m
    for left in (0,1):
        side=(X>cx) if left else (X<=cx);s=S(left^flip);arm=arm0&side;lb=leg&side
        P['upperarm_'+s]=arm&(y<j['el']);P['forearm_'+s]=arm&(y>=j['el'])&(y<j['wr']);P['hand_'+s]=arm&(y>=j['wr'])
        P['thigh_'+s]=lb&(y<j['kn']);P['shin_'+s]=lb&(y>=j['kn'])&(y<j['an']);P['foot_'+s]=lb&(y>=j['an'])
def front(n):
    A=np.array(Image.open(f'{n}_front.png').convert('RGB'));F,y,X=classes(A,n);s=F.shape;P={};j=J[n];cx=j['cx'];h=F==2
    # 얼굴: 살빛과 그 안의 눈·입·눈썹
    a=A.astype(int)
    wb={'moa':[('ribbon_L',(221,98,254,176))],'sia':[('earring_R',(125,131,136,156)),('earring_L',(209,131,220,156))]}.get(n,[])
    for nm,(x0,y0,x1,y1) in wb:
        bx=(X>=x0)&(X<=x1)&(y>=y0)&(y<=y1);c=bx&(a.min(2)>(150 if n=='sia' else 165))&((a.max(2)-a.min(2))<26)
        if n=='moa':
            out=nd.label(a.min(2)>241)[0];c&=(out!=out[0,0])
        c=nd.binary_fill_holes(nd.binary_closing(c,iterations=2));l,k=nd.label(c);z=nd.sum(c,l,range(1,k+1));c=np.isin(l,1+np.where(z>20)[0]);c=nd.binary_dilation(c,iterations=1)&bx;P[nm]=c;F[c]=5
    head=poly(s,[(0,0),(s[1],0)]+[(s[1],JAW[n][-1][1])]+JAW[n][::-1]+[(0,JAW[n][0][1])])
    eb=np.zeros(s,bool)
    for x0,y0,x1,y1 in EYE[n]:eb|=(X>=x0)&(X<=x1)&(y>=y0)&(y<=y1)
    white=eb&(a.min(2)>200);hairhit=(F==2)
    if n=='haru':core=(a[...,0]-a[...,1]>70)|((a[...,2]-a[...,0]>30)&(y<124))
    f=(F==1)&head&(y<200);f=nd.binary_fill_holes(f|white)
    l,k=nd.label(f);f=l==1+int(np.argmax(nd.sum(f,l,range(1,k+1)))) if n in('haru','moa') else f
    f|=(eb&nd.binary_dilation(f,iterations=3)&~((F==2)&nd.binary_erosion(F==2,iterations=3)))
    l2,k2=nd.label((F==1)&head);f|=(F==1)&head;f=nd.binary_fill_holes(nd.binary_closing(f,iterations=1))&~((F==5));P['face']=f
    nk=(F==1)&~f&(y<245)&(np.abs(X-cx)<55);l,k=nd.label(nk);tip=JAW[n][2][1]
    for c in range(1,k+1):
        m=l==c
        if y[m].max()<tip+12:f|=m;nk&=~m
    for x0,y0,x1,y1 in EYE[n]: # 눈동자 색이 머리카락 색과 비슷해도 얼굴에 넣는다
        f|=((X-(x0+x1)/2)/((x1-x0)/2-1))**2+((y-(y0+y1)/2-1)/((y1-y0)/2-1))**2<1
    nk&=~f
    P['face']=f;P['neck']=nk
    for (x0,y0,x1,y1),sd in zip(EYE[n],'RL'):
        bx=(X>=x0)&(X<=x1)&(y>=y0)&(y<=y1);ns=~((a[...,0]>222)&(a[...,0]-a[...,2]>34))&f&bx;ns=nd.binary_fill_holes(nd.binary_closing(ns,iterations=1));l,k=nd.label(ns);z=nd.sum(ns,l,range(1,k+1));P['eye_'+sd]=l==1+int(np.argmax(z))
    h=(F==2)&~f;used=np.zeros(s,bool)
    for k,v in H[n].items():
        if k=='ahoge' or k.startswith('bun'):m=h&poly(s,v)&~used;P['hair_'+k]=m;used|=m
    c=h&poly(s,CROWN[n])&~used
    sd=np.zeros(s,bool)
    for k,v in H[n].items():
        if k.startswith('side'):
            m=h&poly(s,v)&~used
            if n!='teacher':m&=~c|(y>165)
            P['hair_'+k]=m;used|=m
    P['hair_front']=h&poly(s,CROWN[n])&~used;used|=P['hair_front'];P['hair_back']=h&~used
    P['tee']=F==3;P['shorts']=F==4;limbs(F,y,X,n,P,cx,1 if 0 else 0);return A,P
def back(n):
    S=np.array(Image.open(f'../drawing_lab_engine_part02/sheet_{n}.webp').convert('RGB'));A=S[:,500:]
    gl=lambda Q:np.where((Q.astype(int).min(2)<130).mean(1)>.7)[0].mean()
    dy=int(round(gl(np.array(Image.open(f'{n}_front.png')))-gl(A)))
    F,y,X=classes(A,n,dy);P={};fx=np.where(F>0)[1];ll=np.where((F==1)&(y>600)&(y<900))[1];cx=int((ll.min()+ll.max())/2);h=F==2;s=F.shape
    if n=='haru':
        for k,v in dict(ahoge=[(215,0),(285,0),(285,43),(268,48),(255,46),(215,40)],bun_L=[(148,36),(208,40),(216,62),(214,96),(200,112),(192,136),(148,136)],bun_R=[(296,40),(352,36),(352,136),(311,136),(303,112),(289,96),(288,62)]).items():
            m=h&poly(s,v);P['hair_'+k]=m;h=h&~m
    if n=='moa':
        a=A.astype(int);out=nd.label(a.min(2)>241)[0];c=(a.min(2)>165)&((a.max(2)-a.min(2))<26)&(y>95)&(y<180)&(out!=out[0,0])&(X<cx-35);P['ribbon_L']=nd.binary_dilation(nd.binary_fill_holes(nd.binary_closing(c,iterations=2)))&(y<182);h&=~P['ribbon_L']
    if n=='moa':
        h|=(F==1)&(y<300)&~((y>150)&(y<245)&(np.abs(X-cx)<0));h&=(y<290)|nd.binary_dilation(nd.binary_opening(h,np.ones((4,4))));h=nd.binary_fill_holes(h);F[h]=2
    if n=='sia':
        P['ear']=(F==1)&(y<160);F[P['ear']]=5
        for sd,q in(('L',X<cx),('R',X>=cx)):P['earring_'+sd]=(F==3)&(y<170)&q
        F[(F==3)&(y<170)]=5
    P['hair_back']=h;P['neck']=(F==1)&(y<245)&~P.get('ribbon_L',np.zeros(s,bool));P['tee']=(F==3)&~P.get('ribbon_L',np.zeros(s,bool));P['shorts']=F==4;limbs(F,y,X,n,P,cx,1);return A,P,dy,cx
def clean(m,mn=12):
    l,k=nd.label(m,np.ones((3,3)))
    if not k:return m
    z=nd.sum(m,l,range(1,k+1));return np.isin(l,1+np.where(z>=mn)[0])
COL=[(230,80,80),(60,140,230),(60,180,90),(240,170,40),(150,90,210),(40,190,190),(220,90,170),(130,130,60),(90,90,90),(255,120,60),(100,200,60),(120,80,40)]
if __name__=='__main__':
    T=Image.new('RGB',(3500,1000),'white');x=0
    for n in J:
        for A,P in (front(n),back(n)[:2]):
            o=np.full(A.shape,255,np.uint8);cov=np.zeros(A.shape[:2],int)
            for i,(k,m) in enumerate(P.items()):
                m=clean(m);o[m]=(np.array(COL[i%12])*.65+A[m]*.35)
                if not k.startswith('eye'):cov+=m
                print(n,k,int(m.sum()),end='; ')
            print('겹침',int((cov>1).sum()),'빠짐',int(((cov==0)&(A.min(2)<200)).sum()))
            T.paste(Image.fromarray(o),(x,0));x+=A.shape[1]
    T.crop((0,0,x,1000)).save('/tmp/seg.png')
