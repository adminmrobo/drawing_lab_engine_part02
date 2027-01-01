"""식구마다 다른 것: 몸 치수(각자의 전신 시트에서 잰 값), 머리, 장식, 대표 옷. 실행: python3 cast3d.py moa"""
import sys,numpy as np
import body3d as b3
import wear3d as w3
from body3d import *
from scipy import ndimage as N
from PIL import Image
clip=np.clip
def outline(who,cx0=520):
    """시트 앞모습의 윤곽과 바닥, 정수리"""
    A=np.array(Image.open(f'/home/claude/ext_ab/img_maker_lab/refs/base/{who}_shorts_sheet.png').convert('RGB')).astype(int);ink=A.sum(2)<735
    fl=[y for y in range(930,1010) if ink[y].sum()>1000];ink[fl]=0
    l,n=N.label(~N.binary_closing(ink,iterations=1));e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0};s=~np.isin(l,list(e))[:,:cx0] if False else ~np.isin(l,list(e));s=s[:,:cx0];q=np.where(s[700])[0]
    r=np.split(q,np.where(np.diff(q)>1)[0]+1);return s,fl[0],(r[0][0]+r[-1][-1])/2
def legrow(o,K,y):
    s,f,cx=o;q=np.where(s[int(round(f-y*K))])[0];r=[(a[0]-cx,a[-1]-cx) for a in np.split(q,np.where(np.diff(q)>1)[0]+1) if len(a)>12];r=[a for a in r if max(abs(a[0]),abs(a[1]))<17*K]
    L=[a for a in r if a[1]<0][-1];R=[a for a in r if a[0]>0][0];return (R[0]-L[1])/2/K,(R[1]-L[0])/2/K
def warp(y,w):return np.interp(y,[0,8.5,48.5,84,131,200],[0,8.5,w[0],w[1],131,200])
def fitbody(who,K,w,tor,armk):
    """하루의 치수에서 출발해, 두 시트에서 잰 다리 안쪽과 바깥쪽의 차이만큼 옮긴다"""
    h=outline('haru');m=outline(who);B=dict(HARU);L=[]
    for y,i,o,b,f in HARU['leg']:
        if y<72:a=legrow(h,5.73,y);c=legrow(m,K,warp(y,w));di,do=c[0]-a[0],c[1]-a[1]
        k=((o+do)-(i+di))/(o-i);k=.5+.5*k;mz=(b+f)/2;L.append((y,max(.4,i+di),o+do,mz+(b-mz)*k,mz+(f-mz)*k))
    B['leg']=L;B['torso']=[(y,W*np.interp(y,[74,90,105,131],tor),b,f) for y,W,b,f in HARU['torso']]
    B['arm0']=[(12.1+(x-12.1)*armk,y,z) for x,y,z in HARU['arm0']];B['arm']=spread(B['arm0']);return B
def curve(L):
    out=[]
    for pts,R,nv in L:
        p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,t[-1],int(3.2*len(p)));out.append((I(t,p)(q),np.maximum(I(t,np.array(R))(q),.2),nv))
    return out
# ───────── 모아
def moa_strands():
    L=[]
    def bang(th,tip,r,lean=0,nv=0,root=.55):
        ys=np.linspace(160.,tip,7);pts=[];R=[]
        for i,y in enumerate(ys):
            t=i/6;rr=r*(.75+.5*np.sin(np.pi*min(1,t*1.25))) if t<.7 else r*(1.1*(1-t)/.3)**.8;R.append(max(rr,.2));pts.append(onhair(th*(root+(1-root)*t)+lean*t*t,max(y,HC[1]-.5),max(rr-.75,0.))-np.array((0,max(HC[1]-.5-y,0),0)))
        L.append((pts,R,nv))
    # 가운데에서 살짝 갈라진 앞머리
    for th,tip,r,le in((-.10,145.6,1.35,.05),(.16,146.4,1.4,.02),(-.38,146.6,1.6,-.02),(.42,146.8,1.55,.04),(-.68,144.6,1.7,-.03),(.70,144.4,1.7,.03),(-.96,142.2,1.7,-.02),(.97,142.,1.7,.02),(-1.22,140.,1.7,0),(1.22,140.,1.7,0)):bang(th,tip,r,le,1 if abs(th) in(.68,.70) else 0)
    for s in(-1,1):
        # 얼굴 옆에서 가슴까지 내려오는 물결 가닥
        L.append(([(8.6*s,150,3.4),(9.1*s,143,4.2),(8.7*s,136,5.),(7.6*s,129.5,7.4),(6.3*s,124.5,10.),(8.6*s,119.,12.8),(10.2*s,115.,13.4),(8.2*s,111.2,14.2),(6.2*s,108.4,14.2),(7.4*s,105.8,13.6)],[1.4,1.55,1.4,1.35,1.25,1.35,1.25,1.1,.75,.05],0))
        L.append(([(9.2*s,149,2.),(9.9*s,141,2.4),(10.*s,133.5,3.4),(9.4*s,127.8,6.4),(10.4*s,122.,9.6),(11.4*s,117.,11.2),(9.8*s,113.,12.),(9.2*s,110.5,12.)],[1.1,1.3,1.35,1.25,1.2,1.,.7,.05],1))
        # 어깨 뒤로 넘어가 바깥으로 퍼지는 가닥
        for k,(x0,x1,e,z,ph) in enumerate(((9.6,17.4,107,-6.4,0.),(9.9,19.2,112,-4.6,1.4),(10.,16.2,103,-8.2,2.6))):
            q=np.linspace(0,1,13);L.append(([((x0-2.4*max(0,1-t*8)+(x1-x0)*t**.8+2.3*np.sin(t*10.+ph)*min(1,t*1.9))*s,149-(149-e)*t,-1.5*(1-t)+z*min(1,t*2.)+.8*np.sin(t*7+ph)) for t in q],[1.2,1.4,1.5,1.5,1.5,1.5,1.45,1.35,1.25,1.1,.9,.6,.06],k%2))
    rng=np.random.RandomState(7);n=17
    for i in range(n):
        u=(i/(n-1)-.5)*2;w=abs(u);e=95.5+9*w**1.6+rng.uniform(-2.5,2.5);x0=8.4*u;x1=15.2*u;z0=-9.8*np.sqrt(max(.05,1-(u*.92)**2))-.6;ph=i*.62+rng.uniform(-.35,.35);q=np.linspace(0,1,15);P=[];R=[]
        for t in q:
            a=min(1,max(0,(t-.22)*2.));P.append((x0*(.6+.4*min(1,t*7))+(x1-x0)*t**.9+2.4*a*np.sin(t*11.5+ph),156.6-(156.6-e)*t,z0*(.6+.4*min(1,t*7))+(-12.4+2.6*w*w-z0)*min(1,t*1.7)+(.7*(-1)**i+1.2*a*np.cos(t*11.5+ph))));R.append((1.75-.9*max(0,1-t*8) if t<.75 else 1.75*max(.03,(1-t)/.25)**.7))
        L.append((P,R,1 if i in(3,8,13) else 0))
    return curve(L)
def moa_hair(P,tag=False):
    S=lim(P);Y=P[...,1];th=np.arctan2(P[...,0],P[...,2]+1.2);ang=abs(th)
    c=ell(P,HC,HR*np.array((1.02,1.,1.02)));lo=np.where(ang<1.2,150.5,np.where(ang<1.75,150.5-(ang-1.2)*16,141.7-(ang-1.75)*6));c=smax(c,lo-Y,.6);c=smax(c,-ell(P,(0,149.6,-.8),(7.7,9.3,8.8)),.3);a=c;b=np.full(c.shape,1e3,np.float32)
    for pts,R,nv in MS:
        lo_=pts.min(0)-R.max()-2;hi_=pts.max(0)+R.max()+2;d=chain(P,pts,R,.04)
        if nv:b=np.minimum(b,d)
        else:a=sm(a,d,.35)
    return np.clip((a-b)/.5+.5,0,1) if tag else sm(a,b,.3)
def headband(P):
    """프릴 머리띠: 귀에서 귀까지 머리를 감싸는 띠와 물결 프릴"""
    x=P[...,0];y=P[...,1]-149.6;z=P[...,2];a=np.arctan2(x,y);r=np.hypot(x,y);z0=2.5-1.6*np.abs(a)/1.6;R=1/np.sqrt((np.sin(a)/10.5)**2+(np.cos(a)/11.3)**2)
    band=np.maximum(abs(r-R)-.55,abs(z-z0)-1.25);fr=np.maximum(abs(z-(z0+.75*np.sin(a*24)*clip((r-R)/2,0,1)-.35*(r-R)*0))-.34,np.maximum(R-.2-r,r-(R+2.05+.42*np.abs(np.cos(a*12)))))*.75
    end=(np.abs(a)-1.72)*9;return smax(sm(band,fr,.5),end,.5)
def ribbon(P):
    """왼쪽 귀 위 흰 리본"""
    c=np.array((13.3,147.6,1.6));n=np.array((.5,0,.866));t=np.array((.866,0,-.5));q=(P-c.astype(np.float32));k=(q@n.astype(np.float32));F=P+(k*.0)[...,None]
    Q=np.stack([q@t.astype(np.float32),q[...,1],k*2.1],-1);d=cone(Q,(0,0,0),(0,.01,0),.95,.95)
    for s in(-1,1):
        w=sm(cone(Q,(.5*s,0,0),(3.2*s,1.5,0),.55,1.5),cone(Q,(.5*s,0,0),(3.3*s,-.4,0),.5,1.2),.8);d=sm(d,w,.25)
        d=sm(d,smax(chain(Q,[(.2*s,-.4,0),(.9*s,-4.5,.6),(1.3*s,-9.6 if s>0 else -8.2,0)],[.5,1.,1.3],.2),(-9.2 if s>0 else -7.8)+.35*Q[...,0]*s-Q[...,1],.2),.25)
    return sm(d*.62,cone(P,(9.6,148.4,1.2),(13.3,147.6,1.6),.5,.4),.5)
def maid(P):
    """흰 앞치마 원피스: 몸판, 허리띠, 종아리까지 내려오는 치마와 밑단 프릴"""
    B=w3.B;y=P[...,1];t=np.arctan2(P[...,0],P[...,2]);u=sm(torso(P,B,.9),w3.sleeves(P,[3.4,3.8,3.8,3.5],4,-2.6,0),3.)-.5;u=smax(u,96-y,.5)
    s=w3.lower(P,[(104,9.4,-6.2,8.2),(97,11.2,-7.4,8.8),(90,14.6,-10.4,10.2),(80,17.,-12.4,12.),(66,18.8,-14.,13.8),(50,20.4,-15.4,15.4),(36,21.6,-16.4,16.6)],38,104)+.55*clip((96-y)/26,0,1)*np.cos(t*12)-.55*clip((44-y)/2.5,0,1)*(1+.6*np.cos(t*34))
    fr=0;return w3.collar(P,sm(u,s,1.2),(6.2,6.2,7.8))
def cardigan(P):
    y=P[...,1];S=lim(P);d=torso(P,w3.B,2.4)
    d=sm(d,w3.lower(P,[(74,17.2,-11.6,11.2),(84,17.,-11.,11.2),(94,14.4,-8.8,10.2),(106,12.,-8.6,9.8),(118,11.,-8.8,8.8)],78,119),4.);d=sm(d,w3.sleeves(P,[3.6,4.1,4.1,4.,3.9,3.5,2.7],7,-1.6,0),3.6)-1.
    d=smax(d,78.6-y,.5);d=d-.3*clip((82.4-y)/1.,0,1);d=w3.collar(P,d,(6.8,7.4,9.6),(0,132.4,3.));d=np.maximum(d,-(d+1.3));w=2.+4.4*clip((118-y)/39,0,1)**.8;return np.where(P[...,2]>1,smax(d,w-abs(P[...,0]),.3),d)
def bowtie(P):
    q=P-np.array((0,125.6,7.4),np.float32);Q=np.stack([abs(q[...,0]),q[...,1]-.0,(q[...,2]-.22*q[...,1]*-1)*1.5],-1);d=cone(Q,(0,0,.4),(.01,0,.4),1.05,1.05);w=sm(cone(Q,(.4,0,0),(4.2,1.,0),.7,1.75),cone(Q,(.4,0,0),(4.2,-1.,0),.7,1.75),1.);d=sm(d,w,.3);return sm(d,smax(chain(Q,[(.4,-.6,0),(1.5,-3.2,.4),(2.3,-5.6,.8)],[.6,1.,1.15],.2),-5.4-q[...,1],.3),.3)*.7
CAST={'teacher':dict(K=6.14,w=(46.6,82.),tor=(.93,.96,.99,1.),armk=.985,inn=-.1),
 'sia':dict(K=6.12,w=(46.4,82.),tor=(.89,.925,.975,.985),armk=.965,inn=0.),
 'moa':dict(K=6.01,w=(46.6,81.2),tor=(.95,.955,.985,1.),armk=.98,inn=-.25)}
def build(who):
    global MS
    c=CAST[who];B=fitbody(who,c['K'],c['w'],c['tor'],c['armk']);w3.B=B;w3.INN=c.get('inn',1.);M={};W={};print([tuple(round(float(v),1) for v in r) for r in B['leg']][:12])
    M['body']=mesh(lambda P:body(P,B),(-44,6.,-13),(44,137.6,16),.7);W['body']=body(M['body'][0],B)[1];M['head']=mesh(lambda P:skull(P,B),(-10,131,-11),(10,161,12),.34)
    for k,kd in(('hand','rest'),('fist','fist'),('open','open')):M[k]=mesh(lambda P:hand(P,B,kd),(-56,72,-9),(56,100,10),.3)
    M['foot']=mesh(lambda P:foot(P,B),(-17,-.6,-9),(17,11.5,17),.38);M['tee']=mesh(lambda P:tee(P,B),(-27,89,-13),(27,133,16),.62);M['shorts']=mesh(lambda P:shorts(P,B),(-18,70,-13),(18,94,12),.6)
    G=dict(w3.G)
    if who=='moa':
        MS=moa_strands();M['hairL']=mesh(lambda P:moa_hair(P)+.00137,(-25,90,-19),(25,165,18),.56);W['hairL']=moa_hair(M['hairL'][0],True)
        M['band']=mesh(headband,(-15,140,-3),(15,166,6),.3);M['ribbon']=mesh(ribbon,(5,134,-5),(18,154,9),.24)
        for k in('hairS',):G.pop(k,None)
        G.update(maid=(maid,(-34,36,-20),(34,133,20),.85),cardigan=(cardigan,(-46,76,-16),(46,134,17),.78),tie=(bowtie,(-8,117,2),(8,131,13),.28),loafers=(lambda P:w3.shoe(P,7.6),(-19,-1,-9),(19,9,18),.42))
    if who=='sia':
        import sia3d as sa
        M['hairL']=mesh(lambda P:sa.sia_hair(P)+.00137,(-18,84,-19),(18,163,17),.52);W['hairL']=sa.sia_hair(M['hairL'][0],True);M['ear']=mesh(sa.ear,(-12,138,-4),(12,149,4),.22);M['drop']=mesh(sa.earring,(-11,135,-1.5),(11,143,2.5),.15)
        for k in('hairS','dress'):G.pop(k,None)
        G.update(maidb=(sa.longdress,(-46,22,-22),(46,134,22),.9),apron=(sa.apron,(-24,33,-24),(24,133,22),.62),trim=(sa.trim,(-46,88,-12),(46,133,13),.42),tie=(bowtie,(-8,117,2),(8,131,13),.28),loafers=(lambda P:w3.shoe(P,7.6),(-19,-1,-9),(19,9,18),.42))
    if who=='teacher':
        import teacher3d as te
        M['head']=mesh(lambda P:te.face(P,B),(-10,131,-11),(10,161,12),.34)
        M['hairL']=mesh(lambda P:te.hair(P)+.00137,(-15,131,-16),(15,163,14),.42);W['hairL']=te.hair(M['hairL'][0],True);M['ear']=mesh(__import__('sia3d').ear,(-12,138,-4),(12,149,4),.22);M['pencil']=mesh(te.pencil,(8,143,-5),(14,151,6.5),.14);W['pencil']=te.pencil_w(M['pencil'][0])
        for k in('hairS','dress','blouse'):G.pop(k,None)
        G.update(shirt=(te.shirt,(-46,88,-13),(46,135,16),.62),slacks=(te.slacks,(-19,7,-13),(19,102,13),.72),loafers=(lambda P:w3.shoe(P,7.6),(-19,-1,-9),(19,9,18),.42))
    for k,(f,lo,hi,h) in G.items():M[k]=mesh(f,lo,hi,h)
    for k,(v,n,t) in M.items():
        e=np.max([np.linalg.norm(v[t[:,i]]-v[t[:,(i+1)%3]],axis=1) for i in range(3)],0);(e>3).any() and print(k,'긴 삼각형',(e>3).sum());M[k]=(v,n,t[e<3.])   # 엉뚱하게 이어진 긴 삼각형 버리기
    for k in M:
        if k not in W and k not in('head','hand','fist','open','foot','band','ribbon','tie','ear','drop','pencil'):W[k]=clip(body(M[k][0],B)[0]/6,0,1)
        assert len(M[k][0])<65536,(k,len(M[k][0]))
    np.savez(f'{who}_all.npz',**{'w_'+k:v for k,v in W.items()},**{k+s:a for k,v in M.items() for s,a in zip(('_v','_n','_t'),v)});print({k:len(v[0]) for k,v in M.items()})
    import json;c1=min(B['leg']);json.dump(dict(ank=(c1[1]+c1[2])/2,knee=float(np.mean([r for r in [(q[1]+q[2])/2 for q in B['leg'] if 44<q[0]<54]])),w=c['w'],arm=[list(map(float,p)) for p in B['arm']]),open(f'{who}_rig.json','w'));print(open(f'{who}_rig.json').read())
if __name__=='__main__':build(sys.argv[1])
