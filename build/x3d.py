"""캐릭터5·6·7(X1·X2·X3): 몸과 옷은 캐릭터1의 것을 함께 쓰고, 머리와 장식만 따로 만든다. python3 x3d.py x1"""
import sys,numpy as np
from body3d import *
clip=np.clip;B=HARU
def head(P):
    d=ell(P,(0,149.6,-.8),(8.,9.6,9.1));d=sm(d,ell(P,(0,143.,1.9),(7.5,6.1,6.5)),3.);d=sm(d,ell(P,(0,138.1,4.6),(2.5,1.9,2.4)),5.)
    d=sm(d,cone(P,(0,142.2,7.5),(0,141.6,8.3),.35,.25),1.3);return sm(d,neck(P),1.3)
def curve(L):
    out=[]
    for pts,R in L:
        p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,t[-1],int(3.2*len(p)));out.append((I(t,p)(q),np.maximum(I(t,np.array(R))(q),.2)))
    return out
def bang(th,tip,r,lean=0,root=.55):
    ys=np.linspace(160.,tip,7);pts=[];R=[]
    for i,y in enumerate(ys):
        t=i/6;rr=r*(.75+.5*np.sin(np.pi*min(1,t*1.25))) if t<.7 else r*(1.1*(1-t)/.3)**.8;R.append(max(rr,.2));pts.append(onhair(th*(root+(1-root)*t)+lean*t*t,max(y,HC[1]-.5),max(rr-.75,0.))-np.array((0,max(HC[1]-.5-y,0),0)))
    return pts,R
def cap(P,side=141.7):
    th=np.arctan2(P[...,0],P[...,2]+1.2);a=abs(th);c=ell(P,HC,HR*np.array((1.01,1.,1.01)));lo=np.where(a<1.2,151.,np.where(a<1.75,151.-(a-1.2)*(151.-side)/.55,side-(a-1.75)*4));c=smax(c,lo-P[...,1],.6);return smax(c,-ell(P,(0,149.6,-.8),(7.7,9.3,8.8)),.3)
def x1_strands():
    L=[bang(t,y,r,l) for t,y,r,l in((-.12,149.4,1.4,.03),(.2,149.8,1.5,.02),(-.44,149.,1.6,0),(.5,149.2,1.6,.03),(-.76,147.,1.7,0),(.8,147.,1.7,0),(-1.05,143.,1.7,0),(1.06,143.,1.7,0))]
    for s in(-1,1):L.append(([(8.8*s,149,2.6),(9.3*s,143,3.4),(8.9*s,138,4.2),(8.2*s,133.6,5.)],[1.2,1.35,1.,.06]))
    for k in range(9):   # 인물의 오른쪽 위에서 묶어 옆으로 늘어뜨린 머리
        a=k/9*2*np.pi;c,s=np.cos(a),np.sin(a);q=[(-5.4+c*.8,158.4+s*.5,-5.4+s*.8),(-9.4+c*1.2,161.+s*1.2,-7.+s*1.2),(-13.6+c*1.9,157.6+s*1.6,-7.6+s*1.8),(-15.6+c*2.4,149.,-7.8+s*2.4),(-15.9+c*2.7,139.,-7.6+s*2.6),(-15.4+c*2.4,129.,-7.2+s*2.3),(-14.6+c*1.5+.9*(-1)**k,119.+2.2*(k%3),-6.8+s*1.4),(-13.8+c*.5,112.5+3.*(k%3),-6.4+s*.4)]
        L.append((q,[.7,1.2,1.65,1.8,1.8,1.6,1.05,.06]))
    return curve(L)
def x2_strands():
    L=[bang(t,y,r,l,.6) for t,y,r,l in((-.1,149.6,1.5,.06),(.22,150.4,1.4,-.03),(-.4,150.2,1.5,.04),(.52,149.2,1.6,.02),(-.72,148.2,1.7,-.02),(.82,148.,1.7,.03))]
    rng=np.random.RandomState(3);n=26
    for i in range(n):
        th=1.02+(2*np.pi-2.04)*i/(n-1);b=min(1,abs(np.sin(th/2)));tip=138.4-1.6*(b>.9)+rng.uniform(-2.2,1.8);f=.7+.9*(i%2);pts=[];ys=[157,152,147,142.6,tip]
        for j,y in enumerate(ys):
            r0=(8.,9.6,10.4,10.7,10.9+f)[j];pts.append((r0*np.sin(th)*.98,y,-1.2+r0*1.06*np.cos(th)))
        L.append((pts,[1.2,1.8,1.9,1.5,.06]))
    return curve(L)
ST={}
def hair(who):
    ST[who]=x1_strands() if who=='x1' else x2_strands()
    def f(P):
        d=cap(P,140.5 if who=='x1' else 143.)
        for p,R in ST[who]:d=sm(d,chain(P,p,R,.04),.35)
        if who=='x1':d=sm(d,cone(P,(-7.4,159.6,-6.2),(-8.6,160.6,-6.7),1.9,1.7),.4)
        return d+.00137
    return f
def bow(P):   # 정수리의 분홍 리본
    Q=(P-np.array((-2.2,161.2,2.6),np.float32));Q=np.stack([Q[...,0],Q[...,1],Q[...,2]*1.7],-1);S=lim(Q)
    w=sm(cone(S,(1.,0,0),(5.6,2.1,0),.9,1.9),cone(S,(1.,0,0),(5.6,-1.3,0),.9,1.7),1.2);w=smax(w,-(ell(S,(4.4,.3,2.6),(2.4,1.5,1.6))),.5);return sm(w,ell(Q,(0,0,.4),(1.5,1.6,1.9)),.25)*.6
def beret(P):
    a=.13;c=np.array((1.2,159.4,-1.6),np.float32);q=P-c;Q=np.stack([q[...,0]*np.cos(a)+q[...,1]*np.sin(a),-q[...,0]*np.sin(a)+q[...,1]*np.cos(a),q[...,2]],-1)
    d=ell(Q,(0,1.6,0),(15.2,4.6,14.6));d=sm(d,ell(Q,(0,-.8,0),(11.6,3.2,12.2)),1.2);d=smax(d,-ell(P,(0,149.,-1.),(9.,9.,10.)),.4);d=smax(d,154.-P[...,1],.4);return sm(d,cone(Q,(0,5.6,0),(.9,8.2,-.4),.75,.95),.7)
def glass(P):
    S=lim(P);a=.36;c=np.array((4.05,144.9,8.7),np.float32);q=S-c;u=q[...,0]*np.cos(a)-q[...,2]*np.sin(a);n=q[...,0]*np.sin(a)+q[...,2]*np.cos(a);r=np.hypot(u,q[...,1]);d=np.hypot(r-3.,n)-.36
    d=np.minimum(d,cone(S,(0,145.5,9.7),(1.25,145.3,9.6),.3,.3));return np.minimum(d,chain(S,[(6.9,145.3,7.5),(9.3,145.4,4.6),(9.9,145.,-.6)],[.3,.3,.28],.1))
def hood(P):   # 고양이 귀 두건
    S=lim(P);o=ell(P,(0,149.4,-1.4),(10.9,11.4,11.9));o=sm(o,cone(P,(0,141.,-2.2),(0,132.,-2.4),8.4,5.9),4.);i=ell(P,(0,149.2,-1.2),(9.4,10.,10.4));i=sm(i,cone(P,(0,141.,-1.8),(0,129.,-2.),7.2,4.6),4.);d=smax(o,-i,.4)
    f=ell(np.stack([P[...,0],P[...,1],P[...,2]*0+0],-1),(0,144.8,0),(7.9,8.9,1.));d=np.where(P[...,2]>-2,smax(d,-f*1.0,.6),d);d=smax(d,132.6-P[...,1],.7)
    Q=np.stack([S[...,0],S[...,1],(P[...,2]+.6)*1.9],-1);e=cone(Q,(6.2,156.2,0),(9.4,170.4,0),4.2,.35);return sm(d,e*.62,1.)
def zs(x,y):   # 가슴 앞면의 z
    z=np.linspace(0,16,320);D=torso(np.stack([np.full(320,x),np.full(320,y),z],-1).astype(np.float32),B);return z[np.where(D<0)[0].max()]
CP=[(x,y,zs(x,y)+.35) for x,y in((2.3,127.2),(2.7,124.6),(3.,122.),(3.3,119.4),(3.5,116.8))]
def cord(P):
    S=lim(P);return np.minimum(chain(S,CP,[.34]*5,.1),np.linalg.norm(S-np.array((3.55,115.2,zs(3.55,115.2)+.8),np.float32),axis=-1)-1.25)
def build(w):
    M={'head':mesh(head,(-10,131,-11),(10,161,12),.34)}
    if w=='x1':M['hairL']=mesh(hair('x1'),(-22,108,-15),(14,166,15),.48);M['bow']=mesh(bow,(-13,155,-2),(9,167,7),.26)
    if w=='x2':M['hairL']=mesh(hair('x2'),(-16,130,-17),(16,163,15),.46);M['beret']=mesh(beret,(-17,152,-19),(19,171,16),.42);M['glass']=mesh(glass,(-11,140,-2),(11,150,11),.17)
    if w=='x3':M['hood']=mesh(hood,(-14,130,-15),(14,172,13),.42);M['cord']=mesh(cord,(-6,112,2),(6,130,16),.18)
    W={k:np.zeros(len(v[0])) for k,v in M.items()}
    np.savez(f'{w}_all.npz',**{'w_'+k:v for k,v in W.items()},**{k+s:a for k,v in M.items() for s,a in zip(('_v','_n','_t'),v)});print(w,{k:(len(v[0]),len(v[2])) for k,v in M.items()})
for w in sys.argv[1:]:build(w)
