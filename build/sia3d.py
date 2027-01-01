"""시아: 옆으로 넘긴 앞머리와 긴 생머리, 귀와 귀걸이, 긴 검은 원피스와 흰 앞치마"""
import numpy as np
import wear3d as w3
from body3d import *
clip=np.clip
def curve(L):
    out=[]
    for pts,R,nv in L:
        p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,t[-1],int(3.2*len(p)));out.append((I(t,p)(q),np.maximum(I(t,np.array(R))(q),.2),nv))
    return out
def sia_strands():
    L=[]
    def sweep(t0,t1,tip,r,nv=0,p=1.35,top=160.):   # 왼쪽 가르마에서 옆으로 넘어가는 앞머리
        ys=np.linspace(top,tip,9);pts=[];R=[]
        for i,y in enumerate(ys):
            t=i/8;rr=r*(.7+.5*np.sin(np.pi*min(1,t*1.2))) if t<.72 else r*(1.1*(1-t)/.28)**.8;rr*=min(1,.35+t*3);R.append(max(rr,.2));pts.append(onhair(t0+(t1-t0)*t**p,max(y,HC[1]-.5),max(rr-.7,0.))-np.array((0,max(HC[1]-.5-y,0),0)))
        L.append((pts,R,nv))
    for t1,tip,r_,nv in((-.17,144.6,1.3,0),(-.36,149.6,1.45,0),(-.58,150.6,1.5,1),(-.80,149.8,1.5,0),(-1.05,140.4,1.35,0),(-1.24,145.,1.5,0)):sweep(.30,t1,tip,r_,nv,1.35 if t1>-.3 else 1. if t1>-.9 else .62)
    for t1,tip,r_,nv in((.60,149.6,1.45,0),(.82,144.2,1.5,0),(.98,140.2,1.35,1),(1.18,145.2,1.6,0)):sweep(.36,t1,tip,r_,nv,.8)
    for s in(-1,1):
        L.append(([(8.7*s,149.5,3.2),(9.3*s,143,4.2),(9.*s,136,4.8),(8.9*s,128.5,7.6),(9.3*s,120,11.6),(8.6*s,113,13.),(7.2*s,106.5,13.)],[.7,.85,.8,.8,.8,.6,.05],0))
        L.append(([(8.6*s,150,-3.),(10.2*s,141,-3.6),(11.*s,132,-4.6),(12.2*s,124,-6.8),(12.4*s,112,-8.4),(11.6*s,102,-9.),(10.4*s,96,-9.)],[1.2,1.5,1.5,1.45,1.3,.9,.06],1))
    rng=np.random.RandomState(3);n=17
    for i in range(n):
        u=(i/(n-1)-.5)*2;w=abs(u);x0=8.6*u;x1=(11.4-.6*w)*u;e=88.5+11.5*w**1.4+rng.uniform(-1.2,1.2);z0=-9.7*np.sqrt(max(.05,1-(u*.9)**2))-.6;zb=-11.9+2.8*w*w+.42*(-1)**i;j=rng.uniform(-.35,.35)
        L.append(([(x0*.6,156.6,z0*.6),(x0*.98,151,z0*.97),(x0*1.08,142,z0-.4),(x0*1.13,130,(z0+zb)/2-.8),(x1*.98+j,115,zb-.4),(x1+j,102,zb-.6),(x1*.93,e+8,zb-.3),(x1*.8,e,zb+.4)],[.85,1.7,1.75,1.8,1.75,1.6,1.1,.06],1 if i in(4,12) else 0))
    return curve(L)
SS=None
def sia_hair(P,tag=False):
    global SS
    if SS is None:SS=sia_strands()
    Y=P[...,1];th=np.arctan2(P[...,0],P[...,2]+1.2);ang=abs(th)
    c=ell(P,HC,HR);lo=np.where(ang<.95,151.,np.where(ang<1.35,151.-(ang-.95)*12.5,np.where(ang<1.75,146.,146.-(ang-1.75)*9)));c=smax(c,lo-Y,.6);c=smax(c,-ell(P,(0,149.6,-.8),(7.7,9.3,8.8)),.3);a=c;b=np.full(c.shape,1e3,np.float32)
    for pts,R,nv in SS:
        d=chain(P,pts,R,.04)
        if nv:b=np.minimum(b,d)
        else:a=sm(a,d,.35)
    return np.clip((a-b)/.5+.5,0,1) if tag else sm(a,b,.3)
def ear(P):
    S=lim(P);return smax(ell(S,(8.5,143.9,-.2),(1.15,2.9,1.75)),-ell(S,(9.6,144.3,.5),(.95,1.9,1.05)),.3)*.8
def ball(S,c,r):return np.linalg.norm(S-np.array(c,np.float32),axis=-1)-r
def earring(P):   # 은색 물방울 귀걸이
    S=lim(P);return sm(sm(ball(S,(9.,141.,.5),.36),cone(S,(9.1,140.8,.5),(9.2,139.,.5),.13,.13),.1),sm(cone(S,(9.2,139.,.5),(9.2,136.9,.5),.2,.72),ball(S,(9.2,136.7,.5),.74),.2),.1)
ROW=[(104,9.4,-6.2,8.2),(97,11.,-7.4,8.8),(90,14.2,-10.2,10.),(80,16.8,-12.2,11.8),(66,18.8,-14.,13.8),(50,20.8,-15.8,15.6),(36,22.6,-17.2,17.2),(23,24.,-18.4,18.4)]
def wave(y,t):return .6*clip((96-y)/30,0,1)*np.cos(t*12)
def longdress(P):   # 긴 소매 검은 원피스
    B=w3.B;y=P[...,1];t=np.arctan2(P[...,0],P[...,2]);u=sm(torso(P,B,.9),w3.sleeves(P,[4.1,4.4,4.,3.5,3.3,3.,2.5],7,-1.6,0),3.)-.45;u=smax(u,96-y,.5)
    return w3.collar(P,sm(u,w3.lower(P,ROW,24.6,104)+wave(y,t),1.2),(6.,6.,7.6))
def apron(P):   # 흰 앞치마: 가슴판, 허리띠와 뒤 매듭, 앞자락, 어깨 프릴
    B=w3.B;y=P[...,1];x=P[...,0];z=P[...,2];S=lim(P);t=np.arctan2(x,z)
    q=w3.lower(P,ROW,20,104)+wave(y,t);w=1.02-.10*clip((y-60)/38,0,1);lo=36.+7.*clip((abs(t)-.55)/.5,0,1)**2
    edge=np.minimum((w-abs(t))*16,y-lo);fr=clip(1-edge/3.2,0,1);sk=np.maximum(q-1.3-.75*fr*(1+.7*np.cos(t*60+y*.9*(abs(t)>.8))),-(q-.05));sk=smax(smax(sk,-edge*.8,.4),y-99.5,.4)
    d=torso(P,B,.9)-.45;bib=np.maximum(d-1.1,-(d-.05));bib=smax(smax(bib,98.5-y,.3),y-119.5,.3);bib=smax(np.where(z>0,bib,5.),abs(x)-(6.2+.05*(y-98)),.4)
    belt=smax(np.maximum(d-1.5,-(d-.05)),abs(y-99.6)-1.7,.4);o=sm(sm(sk,bib,.3),belt,.4)
    a=np.array([(6.9,113,9.6),(7.7,118.5,9.4),(8.6,123.5,7.6),(9.3,127.,3.6),(9.4,128.2,-1.2),(8.8,125.6,-6.),(7.2,118,-8.8),(5.4,108,-8.9),(4.4,101,-7.6)],float);k=np.linspace(0,8,44);c=I(np.arange(9),a)(k);amp=np.sin(np.pi*clip(k/8.2,0,1));c[:,0]+=.9*amp+.55*np.sin(k*7.5)*amp;c[:,1]+=.45*np.cos(k*7.5)*amp
    o=sm(o,chain(S,c,list(.75+.95*amp),.3),.4)
    Q=np.stack([abs(x),y-100.,(z+10.4)*1.7],-1);bw=sm(cone(Q,(.5,0,0),(5.6,2.4,0),.7,2.),cone(Q,(.5,0,0),(5.8,-.6,0),.6,1.7),.8);bw=sm(bw,chain(Q,[(.6,-.6,0),(2.2,-9,-2.),(3.4,-20,-4.5)],[.7,1.4,1.7],.3),.3);return sm(o,sm(bw,ball(Q,(0,0,0),1.1),.3)*.6,.4)
def trim(P):   # 흰 깃과 소매 끝
    B=w3.B;y=P[...,1];S=lim(P);z=P[...,2];d=torso(P,B,.9)-.45;c=np.maximum(d-.75,-(d-.1));low=127.2-.36*np.maximum(z,0)+.8*np.maximum(3.-S[...,0],0)*(z>0);c=smax(c,low-y,.3);c=w3.collar(P,c,(5.9,5.9,7.5))
    A=np.array(B['arm'],float);u=A[-1]-A[-2];u/=np.linalg.norm(u);a=A[-1]-u*5.;b=A[-1]-u*1.2;k=cone(S,a,b,3.5,3.15);v=(S-a.astype(np.float32))@u.astype(np.float32);k=smax(smax(k,-v,.4),v-3.9,.4);return np.minimum(c,k)
