"""연구소 작화 인형 — 기준 체형 시트의 옆·뒤 윤곽에서 잰 치수로 몸을 세운다. 단위 cm, y 위, z 앞, x 인물의 왼쪽.
몸은 가로로 자른 단면을 쌓은 관과 둥근 덩어리를 부드럽게 이어 만든다. 다른 모델 데이터는 쓰지 않는다."""
import numpy as np,json,sys,base64
from scipy.interpolate import PchipInterpolator as I
from skimage.measure import marching_cubes
def sm(a,b,k):h=np.maximum(k-abs(a-b),0)/k;return np.minimum(a,b)-h**3*k/6
def smax(a,b,k):return -sm(-a,-b,k)
def ell(P,c,r):
    q=(P-np.array(c,np.float32))/np.array(r,np.float32);a=np.linalg.norm(q,axis=-1);b=np.linalg.norm(q/np.array(r,np.float32),axis=-1);return a*(a-1)/np.maximum(b,1e-4)
def cone(P,a,b,ra,rb,ret=False):
    a=np.array(a,np.float32);d=np.array(b,np.float32)-a;q=P-a;h=np.clip((q@d)/(d@d),0,1);D=np.linalg.norm(q-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h);return (D,h) if ret else D
def chain(P,pts,R,k):
    D=None
    for i in range(len(pts)-1):
        d=cone(P,pts[i],pts[i+1],R[i],R[i+1]);D=d if D is None else sm(D,d,k)
    return D
def tube(P,T,p,lo,hi):
    """T: 높이, 안쪽 x, 바깥 x, 뒤 z, 앞 z"""
    T=np.array(sorted(T),float);y=np.clip(P[...,1],T[0,0],T[-1,0]);F=[I(T[:,0],T[:,i])(y).astype(np.float32) for i in range(1,5)]
    x=P[...,0]-(F[0]+F[1])/2;z=P[...,2]-(F[2]+F[3])/2;ax=(F[1]-F[0])/2;az=(F[3]-F[2])/2
    r=((abs(x)/ax)**p+(abs(z)/az)**p)**(1/p);d=np.hypot(x,z);d=np.where(r>1e-3,d*(1-1/np.maximum(r,1e-3)),-np.minimum(ax,az))
    return smax(smax(d,P[...,1]-hi,2.),lo-P[...,1],1.)
def lim(P):return np.stack([abs(P[...,0]),P[...,1],P[...,2]],-1)
def neck(P):return cone(P,(0,126,-2.9),(0,140,.2),3.9,3.1)
def torso(P,B,loose=0):
    S=lim(P);d=tube(P,[(y,-w-(loose*max(0,1-abs(y-100)/11)),w+(loose*max(0,1-abs(y-100)/11)),b-loose*.7*max(0,1-abs(y-101)/12),f+loose*.35*max(0,1-abs(y-103)/9)) for y,w,b,f in B['torso']],2.2,74,131.)
    d=sm(d,cone(S,(2.5,128.2,-2.2),(B['sh'][0]-1.2,B['sh'][1]+.3,B['sh'][2]),2.5,2.6),4.)
    d=sm(d,ell(S,*B['bust']),3.+2.6*(loose>0));d=sm(d,ell(S,*B['glute']),2.4)
    return sm(d,neck(P),3.)
def arm(S,B,add=0):return chain(S,B['arm'],[r+add for r in B['armr']],1.6)
def body(P,B):
    S=lim(P);t=sm(torso(P,B),tube(S,B['leg'],2.1,5.,90.),2.6);a=arm(S,B);return sm(t,a,2.2),np.clip((t-a)/3+.5,0,1)
def tee(P,B):
    S=lim(P);u=np.array(B['arm'][3],float)-np.array(B['arm'][1],float);u/=np.linalg.norm(u);c=np.array(B['arm'][1],float)+u*3.2
    sl=smax(chain(S,B['arm'][:4],[3.35,3.6,3.75,3.6],1.6),(S-c.astype(np.float32))@u.astype(np.float32)-.45,.5)
    d=sm(torso(P,B,1.7),sl,3.6)-.4-.75*np.clip((98-P[...,1])/6,0,1)
    y=P[...,1];x=P[...,0];ax=S[...,0]
    d=d+.16*np.sin(y*1.05+ax*.35)*np.clip((106-y)/10,0,1)*np.clip((y-91)/3,0,1)   # 허리의 잔주름
    d=smax(d,91.2+.012*P[...,2]*P[...,2]-y,.5);return smax(d,-ell(P,(0,133.3,1.2),(6.6,6.6,8.4)),.6)
def shorts(P,B):
    S=lim(P);y=P[...,1];g=[(a,b-.9 if a<78 else b,c+.5+.5*(a<78),e-.6,f+.6) for a,b,c,e,f in B['leg'] if a>60];d=sm(torso(P,B),tube(S,g,2.1,62,90.),2.4)-.4
    hem=71.6+.9*np.clip((S[...,0]-9.5)/5,0,1)**2*3.2*np.clip(1-abs(P[...,2])/7,0,1);d=smax(d,hem-y,.5);return smax(d,y-92.5,.5)
def foot(P,B):
    S=lim(P);c=min(B['leg']);x=(c[1]+c[2])/2;k=.86;Q=np.stack([(S[...,0]-x)/k,S[...,1]/k,(S[...,2]-5.0)/k],-1)
    d=cone(Q,(-.2,3.4,-9.2),(1.,2.5,3.5),3.3,2.6);d=sm(d,ell(Q,(1.,2.1,4.2),(4.3,2.2,5.2)),2.)
    for i in range(5):
        u=-1.9+i*1.5;L=10.6-(i*.62 if i else 0)-(i>3)*.7;d=sm(d,cone(Q,(u,1.5,6.),(u+.12,1.05+.25*(i==0),L),1.1-.05*i,1.15-.13*i),.6)
    d=sm(d*k,tube(S,B['leg'],2.1,3.6,12.),3.4);return smax(d,-P[...,1],.6)
def hand(P,B,kind='rest'):
    S0=lim(P);w=np.array(B['arm'][-1],float);hs=.84;S=((S0-w.astype(np.float32))/hs+w).astype(np.float32);r=B['armr'][-1]/hs
    u=w-np.array(B['arm'][-2],float);u/=np.linalg.norm(u);
    f=np.array([-.25,.05,1.]);f-=u*(f@u);f/=np.linalg.norm(f);n=np.cross(u,f)
    if n[0]<0:n=-n
    at=lambda a,b,c:w+u*a+f*b+n*c
    d=cone(S,at(-1.5,0,0),at(1,0,0),r+.02,r*.97)
    if kind=='fist':
        for b in(-1.6,-.5,.6,1.6):d=sm(d,cone(S,at(1.2,b*.62,0),at(6.2-.2*abs(b-.4),b,.3),1.35,1.1),1.1)
        for b in(-1.75,-.6,.55,1.65):d=sm(d,chain(S,[at(6.6-.2*abs(b),b*1.05,.5),at(8.1-.25*abs(b),b*1.05,-.3),at(7.6-.2*abs(b),b,-1.9),at(5.6,b,-2.2)],[1.0,1.,.95,.8],.2),.25)
        return sm(d,chain(S,[at(2.,1.6,-.5),at(4.4,3.,-1.5),at(6.6,2.4,-2.9),at(7.,.4,-3.2)],[1.2,1.05,.95,.8],.4),.6)*hs
    if kind=='open':
        for b in(-1.7,-.55,.6,1.7):d=sm(d,cone(S,at(1.2,b*.62,0),at(7.2-.25*abs(b-.4),b,.1),1.3,.92),1.1)
        for b,L in((-2.1,5.2),(-.72,6.7),(.66,7.2),(2.05,6.3)):d=sm(d,chain(S,[at(6.8,b*.92,.1),at(6.8+L*.45,b*1.32,.2),at(6.8+L*.8,b*1.62,.15),at(6.8+L*1.02,b*1.8,-.05)],[.84,.76,.66,.5],.3),.3)
        return sm(d,chain(S,[at(1.8,1.4,-.1),at(4.2,3.7,-.4),at(6.,5.1,-.6),at(7.8,6.2,-.6)],[1.15,.98,.8,.56],.5),.9)*hs
    for b in(-1.7,-.55,.6,1.7):d=sm(d,cone(S,at(1.2,b*.62,0),at(7.2-.25*abs(b-.4),b,.2),1.3,.92),1.1)
    for b,L in((-1.95,5.2),(-.68,6.6),(.6,7.1),(1.85,6.3)):
        d=sm(d,chain(S,[at(6.8,b,.2),at(6.8+L*.42,b*1.02,-.1),at(6.8+L*.74,b*.96,-.9),at(6.8+L*.97,b*.88,-1.9)],[.84,.76,.66,.5],.3),.3)
    return sm(d,chain(S,[at(1.8,1.4,-.3),at(4.6,3.1,-1.),at(6.9,3.8,-1.5),at(8.9,3.9,-2.)],[1.15,.98,.8,.56],.5),.9)*hs
def skull(P,B):
    S=lim(P);d=ell(P,(0,149.6,-.8),(8.,9.6,9.1));d=sm(d,ell(P,(0,143.,1.9),(7.5,6.1,6.5)),3.);d=sm(d,ell(P,(0,138.1,4.6),(2.5,1.9,2.4)),5.)
    d=sm(d,cone(P,(0,142.4,7.3),(0,141.4,8.75),.3,.2),1.1);d=smax(d,-ell(S,(3.9,145.2,10.9),(3.4,2.6,2.6)),1.6);d=sm(d,neck(P),1.3)
    return sm(d,smax(ell(S,(8.,144.2,-.8),(.9,2.6,1.6)),-ell(S,(9.,144.4,-.1),(.7,1.6,.9)),.3),.6)
HC,HR=np.array((0,149.8,-1.2)),np.array((9.4,10.3,10.7))
def onhair(th,y,sink):
    t=np.clip((y-HC[1])/HR[1],-1,1);k=np.sqrt(max(0,1-t*t));q=HC+HR*np.array((np.sin(th)*k,t,np.cos(th)*k));n=(q-HC)/HR**2;return q-n/np.linalg.norm(n)*sink
def strands(long):
    """가닥 목록: (점들, 굵기, 남색 여부)"""
    L=[]
    def bang(th,tip,r,navy,lean=0):
        ys=np.linspace(160.3,tip,7);pts=[];R=[]
        for i,y in enumerate(ys):
            t=i/6;rr=r*(.75+.5*np.sin(np.pi*min(1,t*1.25))) if t<.7 else r*(1.1*(1-t)/.3)**.8;R.append(max(rr,.2));pts.append(onhair(th*(.55+.45*t)+lean*t*t,max(y,HC[1]-.5),max(rr-.75,.0))-np.array((0,max(HC[1]-.5-y,0),0)))
        L.append((pts,R,navy))
    bang(0,144.3,1.75,1,.04)
    for s in(-1,1):
        bang(.31*s,147.2,1.75,0,.05*s);bang(.66*s,145.2,1.9,0,.05*s);bang(.95*s,143.2,1.8,1 if s<0 else 0,.02*s);bang(1.2*s,141.5,1.8,0)
        end=106 if long else 128
        L.append(([(8.4*s,150,3.6),(9.*s,143,4.4),(8.7*s,135,5.2),(8.3*s,126,8.6),(8.5*s,117 if long else 129,13.4 if long else 7.8),(7.5*s,end,13.6 if long else 8.2)],[1.3,1.5,1.4,1.2,.85,.05],0));L.append(([(8.9*s,149,2.),(9.7*s,141,2.6),(9.7*s,132,4.4),(9.9*s,end+9,12.2 if long else 5.4)],[1.,1.05,.85,.05],1))
    if long:
        rng=np.random.RandomState(4);n=19
        for i in range(n):
            u=(i/(n-1)-.5)*2;w=abs(u);x0=8.2*u;x1=(12.5+3.5*w)*u;e=78+13*w**1.5+rng.uniform(-3,3);z0=-9.6*np.sqrt(max(.05,1-(u*.92)**2))-.6;zb=-11.6+3.4*w*w;j=rng.uniform(-1.1,1.1);zb+=.75*(-1)**i;z0+=.45*(-1)**i
            L.append(([(x0*.9,152,z0*.9),(x0*1.08,142,z0-.4),(x0*1.15+j*.3,130,(z0+zb)/2-.8),(x1*.86+j,115,zb-.4),(x1+j*.4,100,zb-.6),(x1*1.02-j,e+7,zb-.2),(x1*.97-1.6*u,e,zb+.8)],[1.75,1.8,1.85,1.85,1.65,1.05,.06],1 if i in(0,9,18) else 0))
    out=[]
    for pts,R,nv in L:   # 가닥을 곡선으로 촘촘히 잇는다
        p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,t[-1],3*len(p)-1);out.append((I(t,p)(q),np.maximum(I(t,np.array(R))(q),.2),nv))
    return out
def hair_haru(P,B,long,tag=False,base=False):
    S=lim(P);Y=P[...,1];th=np.arctan2(P[...,0],P[...,2]+1.2);ang=abs(th)
    c=ell(P,HC,HR);lo=np.where(ang<1.2,150.5,np.where(ang<1.75,150.5-(ang-1.2)*16,141.7-(ang-1.75)*6));c=smax(c,lo-Y,.6);c=smax(c,-ell(P,(0,149.6,-.8),(7.7,9.3,8.8)),.3)
    pink=c;navy=np.full(c.shape,1e3,np.float32)
    for pts,R,nv in ([] if base else strands(long)):   # base: 받침과 번만(앞·옆·뒷머리는 hair2의 띠로 만든다)
        d=chain(P,pts,R,.04)
        if nv:navy=np.minimum(navy,d)
        else:pink=sm(pink,d,.35)
    bc=np.array((11.2,157.2,-2.2) if base else (11.5,155.8,-2.4));pink=sm(pink,np.linalg.norm(S-bc.astype(np.float32),axis=-1)-(4.15 if base else 3.35),.3);pink=sm(pink,cone(S,(7.4,154.2,-2.2),(9.2,155.6 if base else 155,-2.4),2.8,2.5),.9)
    def arc(ax,rad,a0,a1,rr,n=15,off=0.):   # 번을 감는 띠: ax를 축으로 도는 호
        ax=np.array(ax,float);ax/=np.linalg.norm(ax);u=np.cross(ax,(0,1,.3));u/=np.linalg.norm(u);v=np.cross(ax,u);t=np.linspace(a0,a1,n);k=np.sin(np.pi*np.linspace(.12,.88,n))
        return [bc+ax*off+rad*(u*np.cos(x)+v*np.sin(x)) for x in t],[max(rr*q,.18) for q in k]
    for ax,off,rad,rr,a0 in() if base else (((.9,.2,.45),1.7,2.35,1.35,0.),((.9,.2,.45),-.3,2.95,1.5,2.2),((.25,.95,.2),.9,2.95,1.35,1.),((.5,-.5,.7),.6,2.95,1.35,3.6),((.9,.2,.45),2.9,1.2,1.15,3.)):
        p,r=arc(ax,rad,a0,a0+4.6,rr,off=off);pink=sm(pink,chain(S,p,r,.04),.16)
    for p in([(13.6,153.4,-1.2),(15.2,152.3,-.9),(15.9,150.6,-.6),(15.2,149.2,-.4),(14.4,149.5,-.4)],[(10.8,152.6,-.4),(11.,150.8,.3),(11.9,149.5,.6),(12.7,149.9,.6)]):
        n=len(p);q=np.linspace(0,n-1,4*n);pink=sm(pink,chain(S,I(np.arange(n),np.array(p))(q),np.interp(q,[0,(n-1)*.5,n-1],[.42,.32,.2]),.04),.25)
    a=np.array([(.2,158.4,-.4),(-1.3,160.6,-.3),(-2.,162.5,-.2),(-1.2,164.4,-.1),(.6,165.2,0),(2.4,164.7,0),(3.7,163.3,0)]);t=np.linspace(0,6,16);pink=sm(pink,chain(P,I(np.arange(7),a)(t),I(np.arange(7),np.array([.95,.85,.76,.66,.52,.36,.12]))(t),.04),.6)
    if not long:pink=sm(pink,ell(P,(0,144.6,-6.),(6.6,5.,3.8)),1.5)
    if tag:return np.clip((pink-navy)/.5+.5,0,1)
    return sm(pink,navy,.3)
def grid(lo,hi,h):
    ax=[np.arange(a,b+h,h,dtype=np.float32) for a,b in zip(lo,hi)];return ax,np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def mesh(f,lo,hi,h):
    ax,P=grid(lo,hi,h);D=f(P);D=D[0] if isinstance(D,tuple) else D;v,t,_,_=marching_cubes(D,0.);v=(v*h+np.array(lo)).astype(np.float32);e=.15
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    n,l=connected_components(coo_matrix((np.ones(2*len(t)),(np.r_[t[:,0],t[:,0]],np.r_[t[:,1],t[:,2]])),shape=(len(v),len(v))),False);keep=np.bincount(l)[l]>300;t=t[keep[t[:,0]]];m=np.cumsum(keep)-1;t=m[t];v=v[keep]   # 떨어진 부스러기 지우기
    g=lambda q:(lambda r:r[0] if isinstance(r,tuple) else r)(f(q));N=np.stack([g(v+np.eye(3,dtype=np.float32)[i]*e)-g(v-np.eye(3,dtype=np.float32)[i]*e) for i in range(3)],-1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    c=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);
    if (c*N[t[:,0]]).sum()<0:t=t[:,::-1]
    return v,N,t
HARU=dict(name='하루',height=160,sh=(11.6,125.4,-1.6),
 torso=[(74,13.6,-7.2,7.4),(82,14.4,-7.6,7.7),(88.8,13.2,-7.2,7.5),(94,10.9,-6.,7.3),(100,8.5,-5.,7.),(106,8.7,-5.7,7.5),(112,9.5,-6.9,7.7),(118,9.9,-7.7,7.2),(123.5,9.1,-7.7,5.7),(128,6.6,-6.6,3.4),(131,4.6,-5.4,1.8)],
 bust=((4.7,116.,6.2),(5.2,5.3,6.0)),glute=((5.8,82.6,-3.6),(6.7,7.,6.5)),
 leg=[(9.6,6.95,12.4,-4.5,2.1),(14,6.9,12.4,-4.8,1.8),(18.3,6.6,12.7,-5.4,1.7),(22.7,6.,13.2,-6.3,1.9),(27,5.2,13.6,-7.1,2.2),(31.4,4.5,14.1,-7.6,2.5),(35.8,4.,14.2,-7.6,2.9),(40.1,3.9,13.9,-7.1,3.3),(44.5,3.8,12.9,-6.2,3.9),(48.9,3.,12.2,-5.7,4.6),(53.2,2.8,12.,-6.,5.1),(57.6,2.5,12.6,-6.6,5.7),(62,2.1,13.2,-7.1,6.3),(66.3,1.4,13.8,-7.4,6.9),(70.7,.8,14.3,-7.5,7.4),(75,.5,14.7,-7.4,7.6),(80,.6,14.6,-6.8,7.4),(85,.9,13.,-5.6,6.6),(91,1.2,10.2,-4,5.6)],
 arm0=[(12.1,124.6,-1.6),(13.4,118,-1.9),(14.5,110.5,-2.1),(15.9,103.8,-2.2),(17.,98.5,-1.8),(18.8,91,-.8),(20.5,83.8,.5)],armr=[3.05,2.85,2.5,2.2,2.3,1.95,1.5])
# 옷과 팔이 붙지 않게 팔을 30도 벌린 자세로 만들고, 화면에서 관절로 내린다
def spread(A,deg=30):
    a=np.radians(deg);o=np.array(A[0]);return [tuple(o+np.array(((p[0]-o[0])*np.cos(a)-(p[1]-o[1])*np.sin(a),(p[0]-o[0])*np.sin(a)+(p[1]-o[1])*np.cos(a),p[2]-o[2]))) for p in map(np.array,A)]
HARU['arm']=spread(HARU['arm0'])
if __name__=='__main__':
    B=HARU;M={}
    M['body']=mesh(lambda P:body(P,B),(-44,6.,-13),(44,137.6,16),.7);w=body(M['body'][0],B)[1]
    import quadhead,eyetex;hv,hn,ht,hw,_=quadhead.build(tr=eyetex.EYE['haru']);M['head']=(hv,hn,ht)   # 사각형 면 머리(눈 둘레로 줄이 돈다). 예전: mesh(skull,…,.34)
    HB=((-56,72,-9),(56,100,10))
    for k,kd in(('hand','rest'),('fist','fist'),('open','open')):M[k]=mesh(lambda P:hand(P,B,kd),*HB,.3)
    M['foot']=mesh(lambda P:foot(P,B),(-17,-.6,-9),(17,11.5,17),.38)
    M['tee']=mesh(lambda P:tee(P,B),(-27,89,-13),(27,133,16),.62);M['shorts']=mesh(lambda P:shorts(P,B),(-18,70,-13),(18,94,12),.6)
    W={'body':w,'head':hw}
    import hair2
    for k,l in(('hairL',True),('hairS',False)):   # 받침과 번은 덩어리로, 다발은 띠로 만들어 합친다
        v,n,t=mesh(lambda P:hair_haru(P,B,l,base=True),(-20,138,-17),(20,169,14.5),.4);rv,rn,rt,rw=hair2.build(l)
        M[k]=(np.vstack([v,rv]),np.vstack([n,rn]),np.vstack([t,rt+len(v)]));W[k]=np.r_[hair_haru(v,B,l,True,True),rw]
    np.savez('haru.npz',**{'w_'+k:v for k,v in W.items()},**{k+s:a for k,v in M.items() for s,a in zip(('_v','_n','_t'),v)});print({k:(len(v[0]),len(v[2])) for k,v in M.items()})
