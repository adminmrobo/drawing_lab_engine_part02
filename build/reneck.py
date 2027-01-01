"""묶어 둔 인형 파일의 몸에서 목과 어깨에 굴곡을 넣는다: 목빗근(귀 뒤에서 가슴뼈 위로 내려오는 두 줄), 쇄골, 목 아래 오목한 곳.
python3 build/reneck.py haru moa sia teacher   (rehead·rehair 다음에. 몸 원본은 build/orig_<이름>_body.npz에 보관해 여러 번 돌릴 수 있다)
머리 쪽 목의 목빗근은 quadhead.skull에 같은 선(SCM)으로 들어 있다."""
import numpy as np,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import rehead
SCM=((4.3,138.5,-1.6),(1.0,129.6,2.2),.6)   # 머리 쪽과 같이 쓰는 목빗근 선: 시작, 끝, 굵기
sst=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def seg(P,a,b):
    a=np.array(a,float);b=np.array(b,float);ab=b-a;t=np.clip(((P-a)@ab)/(ab@ab),0,1);return np.linalg.norm(P-a-t[:,None]*ab,axis=1)
def subdivide(p,nw,t,m):
    """m이 참인 삼각형을 넷으로 나눈다. 이웃 삼각형도 나뉜 변에 맞춰 둘이나 셋으로 갈라 틈이 생기지 않게 한다."""
    E={};P=[p];NW=[nw];n=len(p);out=[]
    for a,b,c in t[m]:
        for i,j in((a,b),(b,c),(c,a)):
            k=(min(i,j),max(i,j))
            if k not in E:E[k]=n;n+=1;P.append(((p[i]+p[j])/2)[None]);NW.append(((nw[i]+nw[j])/2)[None])
    g=lambda i,j:E.get((min(i,j),max(i,j)))
    for a,b,c in t:
        for _ in range(3):   # 나뉜 변이 앞에 오도록 돌린다
            ab,bc,ca=g(a,b),g(b,c),g(c,a)
            if ab is not None or (bc is None and ca is None):break
            a,b,c=b,c,a
        if ab is None:out.append((a,b,c))
        elif bc is not None and ca is not None:out+=[(a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)]
        elif bc is not None:out+=[(a,ab,c),(ab,bc,c),(ab,b,bc)]
        elif ca is not None:out+=[(a,ab,ca),(ab,b,ca),(b,c,ca)]
        else:out+=[(a,ab,c),(ab,b,c)]
    return np.vstack(P),np.vstack(NW),np.array(out)
def detail(p):
    S=np.c_[np.abs(p[:,0]),p[:,1:]];fr=p[(np.abs(p[:,1]-130.6)<1.2)&(p[:,2]>0)]
    def zf(x,y):
        q=fr[(np.abs(np.abs(fr[:,0])-x)<.8)&(np.abs(fr[:,1]-y)<.8)];return q[:,2].max() if len(q) else 0.
    d=seg(S,SCM[0],SCM[1])-SCM[2]
    c0=(1.7,129.9,zf(1.7,129.9)-.2);c1=(10.,131.3,zf(10.,131.3)-.25);d=np.minimum(d,seg(S,c0,c1)-.5)   # 쇄골
    k=.75;u=k*np.log1p(np.exp(-np.clip(d,-4,4)/k))*.62*sst(2.6,1.6,d)   # 완만한 둔덕으로(날카로우면 윤곽선이 골에서 비친다)
    u-=.28*np.exp(-((p[:,0]/1.0)**2+((p[:,1]-130.2)/1.1)**2))*(p[:,2]>0)   # 목 아래 오목한 곳
    return u*sst(126.3,128.3,p[:,1])*sst(133.0,131.4,p[:,1])   # 131cm 위의 목은 머리 쪽 면이 덮으므로 몸은 그대로 둔다(겹쳐 얼룩이 생김)
if __name__=='__main__':
    for who in sys.argv[1:]:
        M=rehead.load(who);f=os.path.join(HERE,'orig_%s_body.npz'%who);p,nw,t=M['body']
        if not os.path.exists(f) or int(np.load(f)['n'])==len(p):np.savez_compressed(f,p=p,nw=nw,t=t,n=len(p))   # 굴곡을 넣기 전의 몸이면 원본으로 보관
        D=np.load(f);p=D['p'].astype(float)/150;nw=D['nw'].astype(float);t=D['t'].reshape(-1,3)
        m=((p[t][:,:,1]>125.8)&(p[t][:,:,1]<139)).all(1);p,nw,t=subdivide(p,nw,t,m);m=((p[t][:,:,1]>125.8)&(p[t][:,:,1]<139)).all(1);p,nw,t=subdivide(p,nw,t,m)
        _,ix,inv=np.unique((p*150).round().astype(np.int64),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();q=p[ix];tw=inv[t]   # 같은 자리에 겹친 점은 하나로 보고 계산한다(따로 움직이면 틈이 생긴다)
        nq=np.zeros_like(q);np.add.at(nq,inv,nw[:,:3]);nq/=np.linalg.norm(nq,axis=1,keepdims=True)+1e-9;q0=q.copy();q=q+nq*detail(q)[:,None]
        from scipy.sparse import coo_matrix
        e=np.vstack([tw[:,[0,1]],tw[:,[1,2]],tw[:,[2,0]]]);e=np.vstack([e,e[:,::-1]]);A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(q),len(q))).tocsr();A.data[:]=1;dg=np.maximum(np.asarray(A.sum(1)).ravel(),1);wz=(sst(126.5,128.5,q[:,1])*sst(133.0,131.4,q[:,1]))[:,None]
        for _ in range(16):   # 나눈 면의 모서리를 고른다(목 아래와 어깨만)
            for lam in(.5,-.53):q=q+wz*lam*(A@q/dg[:,None]-q)
        fn=np.cross(q[tw[:,1]]-q[tw[:,0]],q[tw[:,2]]-q[tw[:,0]]);vn=np.zeros_like(q)
        for c in range(3):np.add.at(vn,tw[:,c],fn)
        vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
        for _ in range(4):vn=vn+A@vn/dg[:,None];vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9   # 면 방향도 이웃과 고르게
        sg=1 if (vn*nq).sum()>0 else -1;p=q[inv];z=(p[:,1]>126.3)&(p[:,1]<133.);nw[z,:3]=(vn[inv]*sg*127)[z]
        from scipy.spatial import cKDTree
        T=cKDTree(q0);dq=q-q0
        for k in M:   # 몸 위에 얹힌 옷도 같은 만큼 옮긴다(안 옮기면 몸이 옷을 뚫고 나온다)
            if k in('body','head','ear','pencil','hand','fist','open','foot') or k.startswith('hair'):continue
            f2=os.path.join(HERE,'orig_%s_%s.npz'%(who,k))
            if not os.path.exists(f2):np.savez_compressed(f2,p=M[k][0])
            cp=np.load(f2)['p'].astype(float)/150;z=(cp[:,1]>126)&(cp[:,1]<133.5)
            if z.any():
                d_,ii=T.query(cp[z],k=4);wt=1/(d_+.05)**2;mv=(dq[ii]*wt[:,:,None]).sum(1)/wt.sum(1)[:,None];cp[z]+=mv*np.clip((2.5-d_[:,0])/1.5,0,1)[:,None]
            M[k]=((cp*150).round().astype(np.int64),M[k][1],M[k][2])
        assert len(p)<65536;M['body']=((p*150).round().astype(np.int64),nw.round().astype(np.int64),t.reshape(-1));print(who,'몸 정점',len(p));rehead.save(who,M)
