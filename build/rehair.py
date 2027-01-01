"""묶어 둔 인형 파일에서 앞머리만 다발(띠)로 바꾼다: 기존 머리카락 덩어리에서 얼굴 앞쪽을 머리 안으로 밀어 넣고 hair2.front_locks의 다발을 붙인다.
python3 build/rehair.py moa sia   (처음 한 번은 원본을 build/orig_<이름>_hair.npz로 보관해 여러 번 다시 돌릴 수 있게 한다)"""
import numpy as np,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import rehead,hair2
AX=-1.2;FLARE=dict(sia=.42,moa=.22)   # 참고 시트처럼 아래로 갈수록 퍼지는 정도
def smooth(p,t,it=55):
    """옛 덩어리의 계단 모양을 고른다(이웃 평균으로 당겼다가 조금 되밀기를 되풀이해 부피는 지킨다)."""
    from scipy.sparse import coo_matrix
    n=len(p);e=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);e=np.vstack([e,e[:,::-1]]);A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)).tocsr();A.data[:]=1;d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for _ in range(it):
        for lam in(.5,-.53):p=p+lam*(A@p/d[:,None]-p)
    return p
def back(P,who,nb=30):
    """옆머리와 뒷머리 다발: 옛 덩어리의 겉면(높이·방향별 가장 바깥 반지름)을 따라 정수리에서 끝까지 내려오는 띠를 두른다."""
    th=np.arctan2(P[:,0],P[:,2]-AX);r=np.hypot(P[:,0],P[:,2]-AX);NT=72;y0=int(np.floor(P[:,1].min()));ny=int(np.ceil(P[:,1].max()))-y0+1
    R=np.zeros((ny,NT));iy=(P[:,1]-y0).astype(int);it=((th+np.pi)/(2*np.pi)*NT).astype(int)%NT;np.maximum.at(R,(iy,it),r)
    for _ in range(2):R=np.maximum(R,np.maximum(np.roll(R,1,1),np.roll(R,-1,1))*(R>0))   # 이웃 방향의 값으로 살짝 넓혀 틈을 메운다
    wave=.07 if who=='moa' else 0.;V=[];N=[];F=[];W=[];o=0
    for k in range(nb):
        t0=np.pi*(.30+1.40*(k+.5)/nb);t0=t0 if t0<=np.pi else t0-2*np.pi;col=int((t0+np.pi)/(2*np.pi)*NT)%NT;ys=np.nonzero(R[:,col]>0)[0]
        if len(ys)<8:continue
        yend=y0+ys.min()+1.5+3.*((k*7)%5)/4;ytop=y0+np.nonzero(R.max(1)>0)[0].max()-.1;m=44;q=np.linspace(0,1,m);Y=ytop+(yend-ytop)*q**1.25;C=[];Wd=[]
        for j in range(m):
            tj=t0+wave*np.sin((150-Y[j])*.42+k*1.7)*np.clip((150-Y[j])/20,0,1);a=(tj+np.pi)/(2*np.pi)*NT-.5;c0=int(np.floor(a))%NT;f=a-np.floor(a);yk=min(Y[j],ytop-3.);yy=int(np.clip(yk-y0,0,ny-1))
            r0,r1=R[yy,c0],R[yy,(c0+1)%NT];rr=(r0*(1-f)+r1*f) if r0>0 and r1>0 else max(r0,r1);rr=rr*np.sqrt(max(0.,1-((Y[j]-yk)/3.05)**2))*(1+FLARE.get(who,0)*np.clip((142-Y[j])/45,0,1)**1.3);rr=max(rr,.15)+(.32+.22*(k%2))*np.clip((ytop-Y[j])/2.5,.15,1)
            C.append((rr*np.sin(tj),Y[j],AX+rr*np.cos(tj)));Wd.append(rr*(1.40*np.pi/nb)*1.55)
        C=np.array(C);Cs=C.copy()
        for _ in range(6):Cs[1:-1]=(Cs[:-2]+2*Cs[1:-1]+Cs[2:])/4   # 겉면의 울퉁불퉁함을 고른다
        Wd=np.array(Wd)*np.clip((1-q)/.22,0,1)**.6*np.clip(.45+q/.12,0,1)+.05
        v,n,f,t=hair2.ribbon(Cs,Wd,arch=.09,thick=.4,ridge=.35*(-1)**k,nfun=lambda b:np.array((b[0],0,b[2]-AX))/(np.hypot(b[0],b[2]-AX)+1e-9))
        V.append(v);N.append(n);F.append(f+o);W.append((.04+.41*t).astype(np.float32));o+=len(v)
    return np.vstack(V),np.vstack(N),np.vstack(F),np.concatenate(W)
for who in sys.argv[1:]:
    M=rehead.load(who);f=os.path.join(HERE,'orig_%s_hair.npz'%who)
    if not os.path.exists(f):np.savez_compressed(f,p=M['hairL'][0],nw=M['hairL'][1],t=M['hairL'][2])
    D=np.load(f);p,nw,t=D['p'].astype(float)/150,D['nw'].copy(),D['t'].reshape(-1,3)
    sst=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    k=sst(2.2,4.2,p[:,2])*sst(153.5,151.,p[:,1])*sst(138.5,141.5,p[:,1])*sst(7.8,6.6,np.abs(p[:,0]))   # 얼굴 앞의 옛 앞머리는 떼지 않고 머리 안쪽으로 밀어 넣어 가린다(면을 떼면 안쪽 면이 비친다)
    p=hair2.HC+(p-hair2.HC)*(1-.24*k)[:,None];p=smooth(p,t);fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);vn=np.zeros_like(p)
    for c in range(3):np.add.at(vn,t[:,c],fn)
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;sg=1 if (vn*nw[:,:3]).sum()>0 else -1;nw[:,:3]=(vn*sg*127).round()   # 고른 모양에 맞춰 면 방향도 다시 계산한다
    p=(p*150).round().astype(np.int64)
    nw[:,3]=0   # 기존 덩어리에는 다발용 음영이 걸리지 않게 한다
    v,n,ft,w=hair2.build_front(who);bv,bn,bf,bw_=back(p/150.,who);ft=np.vstack([ft,bf+len(v)]);v=np.vstack([v,bv]);n=np.vstack([n,bn]);w=np.r_[w,bw_];o=len(p);p=np.vstack([p,(v*150).round().astype(np.int64)]);nw=np.vstack([nw,np.c_[(n*127).round(),(w*127).round()].astype(np.int64)]);t=np.vstack([t,ft+o])
    M['hairL']=(p,nw,t.reshape(-1));print(who,'머리카락 정점',len(p));rehead.save(who,M)
