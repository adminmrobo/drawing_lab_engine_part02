"""머리카락 2판 — 둥근 관을 녹여 붙이는 대신, 다발마다 왼쪽·오른쪽 경계 사이를 면으로 채운 납작한 띠로 만든다.
받침(두피를 덮는 껍질)과 번은 그대로 두고, 앞머리·옆머리·뒷머리만 띠로 바꾼다. 다른 모델 데이터는 쓰지 않는다.
만드는 법은 공개 가이드(Anime Character AI Guide, toyxyz)의 '두 경계선에서 면 만들기'와 '끝을 뾰족하게' 절차를 참고했다(메시·코드는 쓰지 않음)."""
import numpy as np
from scipy.interpolate import PchipInterpolator as I
HC,HR=np.array((0,149.8,-1.2)),np.array((9.4,10.3,10.7))
def shell(th,y,lift=0.):
    """머리카락 껍질 위의 점. 적도보다 아래는 곧게 내려온다."""
    yy=max(y,HC[1]-.5);t=np.clip((yy-HC[1])/HR[1],-1,1);k=np.sqrt(max(0,1-t*t));q=HC+HR*np.array((np.sin(th)*k,t,np.cos(th)*k));n=(q-HC)/HR**2;n/=np.linalg.norm(n)
    return q+n*lift-np.array((0,max(HC[1]-.5-y,0),0))
def dense(pts,vals,n):
    p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,t[-1],n);return I(t,p)(q),[I(t,np.array(v,float))(q) for v in vals]
def outward(p):
    """띠의 바깥 방향: 머리 위에서는 껍질의 법선, 아래로 갈수록 몸통 축에서 멀어지는 수평 방향"""
    a=(p-HC)/HR**2;a/=np.linalg.norm(a)+1e-9;b=np.array((p[0],0,p[2]+1.5));b/=np.linalg.norm(b)+1e-9;k=np.clip((p[1]-140)/8,0,1);n=a*k+b*(1-k);return n/(np.linalg.norm(n)+1e-9)
def ribbon(C,Wd,arch=.17,thick=.34,ridge=0.,m=6,nfun=outward,roll=None):
    """C 중심선, Wd 폭. 단면은 앞이 살짝 부푼 렌즈 모양, 끝은 한 점으로 모은다."""
    C=np.asarray(C,float);n=len(C);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9
    V=[];u=np.linspace(-1,1,m)
    for i in range(n):
        N=nfun(C[i]);S=np.cross(T[i],N);S/=np.linalg.norm(S)+1e-9;N=np.cross(S,T[i])
        if roll is not None:
            a=roll[i];S,N=S*np.cos(a)+N*np.sin(a),N*np.cos(a)-S*np.sin(a)
        w=Wd[i]/2;th=min(thick,w*.9);pk=1-((u-ridge)/np.where(u>ridge,1-ridge,1+ridge))**2   # 능선을 한쪽으로 치우칠 수 있다
        for j in range(m):V.append(C[i]+S*w*u[j]+N*(arch*Wd[i]*pk[j]+th*.5*np.sqrt(max(0,1-u[j]**2))))
        for j in range(m-2,0,-1):V.append(C[i]+S*w*u[j]-N*th*.5*np.sqrt(max(0,1-u[j]**2)))
    R=2*m-2;F=[]
    for i in range(n-1):
        for j in range(R):
            a=i*R+j;b=i*R+(j+1)%R;c=a+R;d=b+R;F+=[(a,c,b),(b,c,d)]
    V=np.array(V);a0=len(V);V=np.vstack([V,C[0],C[-1]+T[-1]*max(Wd[-1],.05)])
    for j in range(R):F+=[(a0,j,(j+1)%R),(a0+1,(n-1)*R+(j+1)%R,(n-1)*R+j)]
    F=np.array(F);fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);cen=V[F].mean(1)-np.repeat(C,1,0)[np.clip(F[:,0]//R,0,n-1)]
    if (fn*cen).sum()<0:F=F[:,::-1];fn=-fn
    Nv=np.zeros_like(V)
    for k in range(3):np.add.at(Nv,F[:,k],fn)
    Nv/=np.linalg.norm(Nv,axis=1,keepdims=True)+1e-9
    tt=np.r_[np.repeat(np.linspace(0,1,n),R),0,1]   # 뿌리 0 → 끝 1
    return V.astype(np.float32),Nv.astype(np.float32),F.astype(np.int64),tt
def lock_w(t,w,root=.55,peak=.45,tip=1.5):
    """뿌리에서 넓어졌다가 끝으로 뾰족해지는 폭"""
    a=root+(1-root)*np.sin(np.pi*np.clip(t/peak,0,1)/2);b=np.clip((1-t)/(1-peak),0,1)**(1/tip);return w*np.where(t<peak,a,b)+.04
def haru_locks(long=True):
    """(중심선, 폭, 남색, 단면 설정) 목록"""
    L=[]
    def bang(th0,th1,tip,w,navy,layer,ridge=0.,y0=159.5,n=22,split=True):
        C=[];t=np.linspace(0,1,n)
        for q in t:
            y=y0+(tip-y0)*q**.9;th=th0+(th1-th0)*q**1.35;lift=.12+.2*layer+.55*q*q;C.append(shell(th,y,lift)+np.array((0,0,-.9*max(0,q-.72)/.28)))   # 끝은 얼굴 쪽으로 살짝 든다
        L.append((np.array(C),lock_w(t,w),navy,dict(ridge=ridge,arch=.15)))
        if w>2.8 and split:   # 넓은 다발 위에 가는 다발을 하나 더 얹어 가닥 선을 만든다
            sg=1 if th1>=th0 else -1;bang(th0+.05*sg,th1+.10*sg,tip+1.3,w*.45,navy,layer+1.2,ridge,y0,n,split=False)
    bang(-.10,.02,145.9,4.6,1,3,.15)                                  # 가운데 남색: 미간까지
    for s in(-1,1):
        bang(.13*s,.31*s,146.5,3.1,0,2,.3*s)                      # 눈 안쪽 위: 윗눈꺼풀에 닿을 만큼 내려온다
        bang(.22*s,.2*s,146.9,1.2,0,1,0.)                         # 가는 가닥
        bang(.06*s,.13*s,147.2,1.1,1 if s<0 else 0,3.6,0.,split=False)
        bang(.30*s,.60*s,146.2,3.3,0,1,.3*s)                      # 눈 가운데 위
        bang(.38*s,.47*s,145.7,1.0,0,2.6,0.,split=False)          # 눈 위로 떨어지는 가는 가닥
        bang(.50*s,.88*s,144.6,3.2,1 if s<0 else 0,2,.25*s)       # 눈 바깥: 눈꼬리 옆으로 내려온다
        bang(.62*s,.74*s,145.4,1.2,0,0,0.)
        bang(.80*s,1.14*s,141.4,3.,0,1,.2*s)                      # 관자놀이
        bang(1.05*s,1.36*s,143.2,2.6,0,0,.1*s,y0=158.6)
        end=106 if long else 128
        for pts,w,nv,rg in(([(8.2*s,151,3.6),(8.7*s,143,4.8),(8.5*s,135,5.6),(8.4*s,126,8.6),(8.5*s,117 if long else 129,13.2 if long else 7.8),(7.6*s,end,13.5 if long else 8.2)],5.4,0,.2*s),
                            ([(9.*s,150,1.8),(9.8*s,141,2.6),(9.8*s,132,4.3),(9.9*s,end+9,11.8 if long else 5.4)],2.5,1,-.2*s)):
            C,_=dense(pts,[],26);t=np.linspace(0,1,26);L.append((C,lock_w(t,w,.7,.35,1.3),nv,dict(ridge=rg,arch=.2,thick=1.0)))
    for s in(-1,1):   # 번: 꼭대기에서 머리 쪽으로 감기는 띠 8개
        bc=np.array((11.2*s,157.2,-2.2));A=np.array((.9*s,.2,.45));A/=np.linalg.norm(A);U=np.cross(A,(0,1,.3));U/=np.linalg.norm(U);Vv=np.cross(A,U);q=np.linspace(0,1,20)
        for k in range(8):
            a=k*np.pi/4+2.5*q*s;ph=.22+1.8*q;C=bc+4.4*(np.outer(np.cos(ph),A)+np.outer(np.sin(ph)*np.cos(a),U)+np.outer(np.sin(ph)*np.sin(a),Vv))
            L.append((C,3.0*np.sin(np.pi*(.07+.86*q))**.7+.05,0,dict(ridge=.3*s,arch=.2,thick=.5,nfun=(lambda b:(lambda p:(p-b)/(np.linalg.norm(p-b)+1e-9)))(bc))))
    if long:
        rng=np.random.RandomState(4);n=19
        for lay in(0,1):   # 0 안쪽(남색), 1 바깥(분홍)
            for i in range(n if lay else 10):
                u=(i/((n if lay else 10)-1)-.5)*2;w=abs(u);x0=8.2*u;x1=(15.5+3.5*w)*u;e=79+7*w**1.5+rng.uniform(-.7,.7);z0=-9.6*np.sqrt(max(.05,1-(u*.92)**2))-.6;zb=-11.6+3.4*w*w;j=rng.uniform(-1.1,1.1);zb+=.6*(-1)**i;z0+=.35*(-1)**i
                k=1. if lay else .84;dz=0 if lay else 1.5;ee=e if lay else e+rng.uniform(4,7)
                lf=.3+.24*(i%2);top=[tuple(shell(np.pi-1.45*u*q2,yy,lf)) for yy,q2 in((158.6,.55),(154.5,.85),(148.5,1.))] if lay else [(x0*.88*k,149,z0*.9*k)]   # 안쪽 겹은 바깥 겹 밑에서 시작한다
                pts=top+[(x0*1.08*k,141,(z0-.4)*k+dz*.3),(x0*1.15*k+j*.3,130,((z0+zb)/2-.8)*k+dz),((x1*.86+j)*k,115,(zb-.4)*k+dz),((x1+j*.4)*k,100,(zb-.6)*k+dz),((x1*1.02-j)*k,ee+7,(zb-.2)*k+dz),((x1*.97-1.6*u)*k,ee,(zb+.8)*k+dz)]
                C,_=dense(pts,[],34);t=np.linspace(0,1,34);wd=4.6 if lay else 5.4
                nv=1 if (lay and i==n//2) else 0   # asset_parts 2d_back/hair_back.png 기준: 분홍 바탕에 가운데 남색 한 줄
                L.append((C,lock_w(t,wd,.8,.55,1.6),nv,dict(ridge=.35*(-1)**i,arch=.1,thick=.4)))
    return L
def front_locks(who):
    """캐릭터2·3의 앞머리 다발(그림에서 읽은 끝 위치). 옆·뒷머리는 기존 덩어리를 그대로 쓴다."""
    L=[]
    def bang(th0,th1,tip,w,layer,ridge=0.,y0=159.5,n=22):
        C=[];t=np.linspace(0,1,n)
        for q in t:
            y=y0+(tip-y0)*q**.9;th=th0+(th1-th0)*q**1.35;lift=.35+.2*layer+.55*q*q;C.append(shell(th,y,lift)+np.array((0,0,-.9*max(0,q-.72)/.28)))
        L.append((np.array(C),lock_w(t,w),0,dict(ridge=ridge,arch=.15)))
    if who=='moa':   # 가운데에서 살짝 왼쪽 가르마, 눈 위까지 내려오는 고른 앞머리
        bang(-.06,.02,145.9,3.4,3,.1);bang(.02,.10,147.6,1.2,4)
        for s in(-1,1):
            bang(.12*s,.30*s,146.9,3.2,2,.3*s);bang(.22*s,.24*s,147.8,1.2,3.2);bang(.30*s,.58*s,147.2,3.3,1,.3*s);bang(.42*s,.50*s,146.6,1.1,2.6)
            bang(.52*s,.86*s,146.4,3.0,2,.25*s);bang(.80*s,1.12*s,139.5,3.0,1,.2*s);bang(1.05*s,1.34*s,141.,2.6,0,.1*s,y0=158.6)
    elif who=='teacher':   # 화면 오른쪽 가르마에서 왼쪽으로 크게 쓸어 넘긴 앞머리, 오른쪽은 귀 뒤로 넘김
        bang(.20,-.50,147.6,4.6,3,-.25);bang(.10,-.86,145.2,3.6,2,-.3);bang(.02,-.32,149.,1.3,3.6);bang(-.5,-1.12,141.8,3.0,1,-.2);bang(-1.0,-1.36,141.,2.6,0,-.1,y0=158.6)
        bang(.30,.62,151.,2.4,2,.2);bang(.55,1.0,149.,2.6,1,.2)
    else:            # sia: 오른쪽(화면) 가르마에서 왼쪽으로 쓸어 넘긴 앞머리, 오른쪽 이마가 보인다
        bang(.26,-.18,146.1,4.4,3,-.25);bang(.12,-.50,146.9,3.6,2,-.3);bang(.05,-.30,148.2,1.3,3.6);bang(-.2,-.86,145.4,3.3,1,-.25);bang(-.55,-.72,146.4,1.1,2.4)
        bang(-.8,-1.14,140.5,3.0,1,-.2);bang(-1.05,-1.36,142.,2.6,0,-.1,y0=158.6)
        bang(.34,.52,150.2,2.2,2,.2);bang(.48,.92,144.6,3.0,2,.25);bang(.82,1.14,140.5,3.0,1,.2);bang(1.05,1.36,142.,2.6,0,.1,y0=158.6)
    return L
def build_front(who):
    V=[];N=[];F=[];W=[];o=0
    for C,Wd,nv,kw in front_locks(who):
        v,n,f,t=ribbon(C,Wd,**kw);V.append(v);N.append(n);F.append(f+o);W.append((.04+.41*t).astype(np.float32));o+=len(v)
    return np.vstack(V),np.vstack(N),np.vstack(F),np.concatenate(W)
def build(long=True):
    V=[];N=[];F=[];W=[];o=0
    for C,Wd,nv,kw in haru_locks(long):
        v,n,f,t=ribbon(C,Wd,**kw);V.append(v);N.append(n);F.append(f+o);W.append((.5*nv+.04+.41*t).astype(np.float32));o+=len(v)   # 색(0 분홍, .5 남색)과 뿌리에서 끝까지의 위치를 한 값에 담는다
    return np.vstack(V),np.vstack(N),np.vstack(F),np.concatenate(W)
if __name__=='__main__':
    v,n,f,w=build();print(len(v),len(f))
