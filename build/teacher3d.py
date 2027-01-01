"""작화선생: 턱 길이 단발, 왼쪽 귀의 노란 연필, 소매 걷은 셔츠와 검은 바지"""
import numpy as np
import wear3d as w3
from body3d import *
from sia3d import curve
clip=np.clip
def face(P,B):   # 볼과 턱이 좁은 어른스러운 얼굴
    y=P[...,1];k=1+.15*clip((147.5-y)/8,0,1)*clip((y-133.5)/3,0,1);Q=P.copy();Q[...,0]=P[...,0]*k;return skull(Q,B)*.95
def ring(y):   # 높이마다 단발 바깥 반지름(옆, 앞뒤)
    Y=[160,150,145,141,137.6,135.4,133.8];return np.interp(y,Y[::-1],[9.2,10.3,11.2,11.5,11.2,10.6,9.6][::-1]),np.interp(y,Y[::-1],[8.6,10.0,11.3,11.6,11.5,11.1,10.4][::-1])
def strands():
    L=[]
    def sweep(t0,t1,tip,r,nv=0,p=1.):
        ys=np.linspace(160.,tip,9);pts=[];R=[]
        for i,y in enumerate(ys):
            t=i/8;rr=r*(.7+.5*np.sin(np.pi*min(1,t*1.2))) if t<.72 else r*(1.1*(1-t)/.28)**.8;rr*=min(1,.35+t*3);R.append(max(rr,.2));q=onhair(t0+(t1-t0)*t**p,max(y,HC[1]-.5),max(rr-.7,0.));q[1]=min(q[1],y);pts.append(q)
        L.append((pts,R,nv))
    for t1,tip,r,nv,p in((-.26,152.4,1.2,0,1.1),(-.48,150.6,1.3,0,1.),(-.70,149.8,1.4,1,.85),(-.86,146.6,1.4,0,.7),(-1.02,140.6,1.4,0,.55),(-1.2,138.6,1.6,0,.5)):sweep(.27,t1,tip,r,nv,p)
    for t1,tip,r,nv,p in((.62,149.,1.3,0,.8),(.80,143.,1.1,1,.75),(1.0,146.6,1.4,0,.7),(1.22,147.4,1.4,0,.7)):sweep(.33,t1,tip,r,nv,p)
    rng=np.random.RandomState(5);n=30
    for i in range(n):
        th=1.86+(2*np.pi-1.86-1.24)*i/(n-1);tip=134.6+rng.uniform(-.9,.9)+(1.2 if th>4.7 else 0);a=.35*(-1)**i;ys=[156.8,151,146,141.5,138,136,tip];pts=[]
        for j,y in enumerate(ys):
            rx,rz=ring(y);r0=1.75 if j else 0
            if j==0:q=onhair(th,y,1.);pts.append((q[0]*.8,y,q[2]*.8))
            else:pts.append(((rx-r0+a+.5)*np.sin(th),y,-1.2+(rz-r0+a+.5)*np.cos(th)))
        L.append((pts,[.85,1.75,1.85,1.85,1.6,1.15,.06],1 if i%7==3 else 0))
    L.append(([(9.6,147,-1.6),(10.7,143,-2.4),(10.9,139.5,-2.8),(10.3,136.4,-2.6)],[1.1,1.3,1.0,.06],0))
    return curve(L)
ST=None
def hair(P,tag=False):
    global ST
    if ST is None:ST=strands()
    Y=P[...,1];X=P[...,0];th=np.arctan2(X,P[...,2]+1.2);ang=abs(th)
    c=ell(P,HC,HR);lo=np.where(ang<.9,151.6,np.where(ang<1.3,151.6-(ang-.9)*12,np.where(ang<1.75,146.6,146.6-(ang-1.75)*9)));lo=np.where((th<0)&(ang>1.1),np.minimum(lo,148.6-(ang-1.1)*14),lo);c=smax(c,lo-Y,.6);c=smax(c,-ell(P,(0,149.6,-.8),(7.7,9.3,8.8)),.3);a=c;b=np.full(c.shape,1e3,np.float32)
    for pts,R,nv in ST:
        d=chain(P,pts,R,.04)
        if nv:b=np.minimum(b,d)
        else:a=sm(a,d,.3)
    return np.clip((a-b)/.5+.5,0,1) if tag else sm(a,b,.25)
PA,PB=np.array((9.2,144.6,-3.4)),np.array((12.6,150.,5.2))   # 연필: 뒤끝, 심
def pencil(P):return cone(P,PA,PB,.46,.46) if False else np.minimum(cone(P,PA,PA+(PB-PA)*.84,.46,.46),cone(P,PA+(PB-PA)*.84,PB,.46,.06))
def pencil_w(v):
    d=PB-PA;return clip(((v-PA)@d)/(d@d),0,1)
def vw(y):return (y-119.6)*.46
def shirt(P):   # 단추를 몇 개 푼 셔츠, 팔꿈치 아래에서 걷은 소매
    B=w3.B;y=P[...,1];S=lim(P);t=np.arctan2(P[...,0],P[...,2])
    u=sm(torso(P,B,1.9),w3.sleeves(P,[3.7,4.2,4.2,4.,3.7],5,-.6,0),3.2)-.55;u=u+.16*np.sin(y*.75+S[...,0]*.6)*clip((112-y)/8,0,1);u=smax(u,96.6-y,.4)
    A=np.array(B['arm'],float);m=A[4];q=A[4]-A[3];q/=np.linalg.norm(q);cu=smax(cone(S,m-q*4.2,m,4.55,4.35),abs((S-(m-q*2.).astype(np.float32))@q.astype(np.float32))-2.,.5);u=sm(u,cu,.4)
    u=w3.collar(P,u,(6.4,6.2,7.6));u=np.where(P[...,2]>0,smax(u,vw(y)-S[...,0],.3),u)
    c=chain(S,[(2.,131.6,-6.6),(5.2,131.,-4.),(6.9,130.,0.),(6.6,128.4,4.2),(5.2,125.4,7.4),(5.6,122.2,9.4)],[1.15,1.25,1.3,1.4,1.55,.15],.04);return sm(u,smax(c,-ell(P,(0,133.6,.6),(5.7,6.6,6.6)),.4),.25)
def slacks(P):   # 허리띠를 맨 검은 바지
    B=w3.B;y=P[...,1];S=lim(P);d=w3.pelvisleg(P,.5,9.8,99.6,.45);d=smax(d,9.8-y,.4);bl=smax(torso(P,B)-1.15,abs(y-98.)-1.35,.3);bk=np.maximum(np.maximum(abs(P[...,0])-1.9,abs(y-98.)-1.5),np.where(P[...,2]>0,torso(P,B)-1.6,9.));return sm(sm(d,bl,.2),bk,.15)
