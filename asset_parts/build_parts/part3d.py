"""엔진 인형(2부)의 덩어리를 관절과 부품 경계에서 나눠 파츠별 GLB로 만든다. 단위 m, Y 위, +Z 앞, +X 캐릭터 왼쪽."""
import numpy as np,json,subprocess,trimesh,os,sys
import manifold3d as M3
from dec import load
WHO={'haru':dict(ax=9.65,kx=7.6,knee=48.5,hip=84,hem=77.8),'moa':dict(ax=6.52,kx=6.6,knee=46.6,hip=81.2,hem=75.6),'sia':dict(ax=6.4,kx=7.4,knee=46.4,hip=82,hem=77.4),'teacher':dict(ax=6.95,kx=7.5,knee=46.6,hip=82,hem=75.6)}
def W1(y,c):
    return np.interp(y,[-50,8.5,48.5,84,131,300],[-50,8.5,c['knee'],c['hip'],131,300])
import os as _o
EARZ={k:v*float(_o.environ.get('EZ','1')) for k,v in dict(haru=0,moa=0,sia=-2.1,teacher=-3.2).items()}  # 옆모습 시트의 '코끝~귀 가운데 / 코끝~뒤통수' 비율에 맞춰 귀를 뒤로(cm)
def neckfix(q):
    """귀 아래 목 옆으로 튀어나온 면을 목 너비 안으로 부드럽게 넣는다"""
    v=q[0].copy();x=np.abs(v[:,0]);lim=np.interp(v[:,1],[131,134,138.5,140.5,142],[9,3.6,3.5,4.1,9])+np.interp(v[:,2],[-.3,1.6],[0,5]);m=(v[:,2]<2.2)&(v[:,2]>-7)&(x>lim)&(v[:,1]>133)&(v[:,1]<141.5)
    v[m,0]=np.sign(v[m,0])*(lim[m]+.12*np.tanh(x[m]-lim[m]));return (v,q[1],q[2])
def tuck(v,n):
    """귀가 물러난 만큼 귀 뒤 머리카락의 앞 가장자리도 뒤로 민다(뒤통수 끝은 그대로)"""
    if not EARZ[n]:return v
    v=v.copy();z=v[:,2];g=np.interp(z,[-15,-2.3,1,12],[-15,-2.3+EARZ[n]*1.35,1,12])
    k=np.maximum(np.interp(np.abs(v[:,0]),[1.5,4],[0,1]),np.interp(v[:,1],[142,145],[1,0]))*np.interp(v[:,1],[112,134,147,150.5],[0,1,1,0]);v[:,2]=z+(g-z)*k;return v
def comps(p,t,w):
    """같은 자리의 점을 합치고 덩어리로 나눈다"""
    m=trimesh.Trimesh(p,t,process=False);q,inv=np.unique(np.round(p*150).astype(int),axis=0,return_inverse=True);inv=inv.ravel()
    V=q/150;wv=np.zeros(len(V));wv[inv]=w;T=inv[t];T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
    lab=trimesh.graph.connected_component_labels(np.vstack([T[:,:2],T[:,1:]]),len(V));o=[]
    for l,cnt in zip(*np.unique(lab[T[:,0]],return_counts=True)):
        if cnt<20:continue
        f=T[lab[T[:,0]]==l];u,f2=np.unique(f,return_inverse=True);o.append((V[u],f2.reshape(-1,3),wv[u]))
    return sorted(o,key=lambda a:-len(a[1]))
def man(v,f):
    import pymeshfix
    try:return M3.Manifold(M3.Mesh(np.asarray(v,np.float32),np.asarray(f,np.uint32)))
    except M3.ManifoldError:pass
    x=pymeshfix.MeshFix(np.asarray(v,float),np.asarray(f,np.int32));x.repair()
    V=getattr(x,'points',None);V=x.v if V is None else V;F=getattr(x,'faces',None);F=x.f if F is None else F
    m=M3.Manifold(M3.Mesh(np.asarray(V,np.float32),np.asarray(F,np.uint32)));d0=np.ptp(v,axis=0);d1=np.ptp(V,axis=0);assert np.abs(d0-d1).max()<1.,(d0,d1);print('  고침',len(f),'→',len(F));return m
def tm(m):
    q=m.to_mesh();return trimesh.Trimesh(np.array(q.vert_properties)[:,:3],np.array(q.tri_verts),process=False)
PL=[]
def cut(m,n,pt):  # n 쪽 절반
    n=np.array(n,float);PL.append((n/np.linalg.norm(n),np.array(pt,float)));n/=np.linalg.norm(n);return m.trim_by_plane(tuple(n),float(n@np.array(pt,float)))
def biggest(m):
    d=m.decompose();return max(d,key=lambda a:abs(a.volume())) if d else m
def make(n):
    c=WHO[n];D=load(n);ks=['body','tee','shorts','hand','foot'];
    for k in ks:(np.round(D[k][0]*150)).astype('<i2').tofile(f'/tmp/p_{k}.bin')
    R=json.loads(subprocess.check_output(['node','w.js',json.dumps(c),n,','.join(ks)]))
    P={};S={};PL.clear()
    for k in ks:
        p,w,t=D[k];I=np.fromfile(f'/tmp/wi_{k}.bin','u1').reshape(-1,4);W=np.fromfile(f'/tmp/ww_{k}.bin','u1').reshape(-1,4)/255
        a=(W*((I>=3)&(I<=8))).sum(1);p=p.copy();p[:,1]=W1(p[:,1],c)*(1-a)+p[:,1]*a;S[k]=comps(p,t,w)
    v,f,_=S['body'][0];B=man(v,f);assert B.status()==M3.Error.NoError and B.num_tri()>0,(n,B.status())
    J={k:np.array(R[k],float) for k in('hip','knee','ank','sh','el','wr','neck','waist')};arms={}
    for sd,s in(('L',1),('R',-1)):
        q=lambda a:a*np.array((s,1,1));sh,el,wr,hp,kn,an=[q(J[k]) for k in('sh','el','wr','hip','knee','ank')]
        ua=el-sh;ua/=np.linalg.norm(ua);fa=wr-el;fa/=np.linalg.norm(fa)
        pit=np.array((11.2*s,116,0.));A=cut(cut(B,ua,sh),(s*1.,.45,0),pit);A=biggest(A);B=B-A.scale((1.0001,)*3) if 0 else B-A;arms[sd]=A
        mid=ua+fa;P['upperarm_'+sd]=biggest(cut(A,-mid,el));P['forearm_'+sd]=biggest(cut(A,mid,el))
        # 다리: 가랑이 아래 평면에서 나눈다
    B=biggest(B);cr=c['hip']-6.5
    for sd,s in(('L',1),('R',-1)):
        kn=J['knee']*np.array((s,1,1));hp=J['hip']*np.array((s,1,1))
        L=biggest(cut(cut(B,(0,-1,0),(0,cr,0)),(s,0,0),(0,0,0)));P['thigh_'+sd]=biggest(cut(L,(0,1,0),kn));P['shin_'+sd]=biggest(cut(L,(0,-1,0),kn))
    P['torso']=biggest(cut(B,(0,1,0),(0,cr,0)))
    from scipy.spatial import cKDTree
    ref=tm(man(v,f));kd=cKDTree(ref.vertices);rn=ref.vertex_normals;out={}
    for k,m in P.items(): # 자른 면은 평평하게, 나머지는 자르기 전 법선을 그대로 → 이음매에 그늘 줄이 생기지 않음
        q=tm(m);V=np.array(q.vertices);F=np.array(q.faces);cap=np.zeros(len(F),bool)
        for a,b in PL:cap|=(np.abs((V[F]-b)@a)<2e-3).all(1)
        d,i=kd.query(V,3);w=1/(d+1e-4);N=(rn[i]*w[...,None]).sum(1);N/=np.linalg.norm(N,axis=1,keepdims=True);u=np.unique(F[cap]);mp=np.full(len(V),-1);mp[u]=len(V)+np.arange(len(u));CN=np.zeros((len(u),3));fn=q.face_normals
        for c3 in range(3):np.add.at(CN,mp[F[cap][:,c3]]-len(V),fn[cap])
        CN/=np.linalg.norm(CN,axis=1,keepdims=True)+1e-9;F[cap]=mp[F[cap]];
        if k=='torso':V=V-N*(.6*np.clip((124-V[:,1])/5,0,1))[:,None]   # 옷 밖으로 비치지 않게 옷 안쪽만 0.6cm 줄임
        x=trimesh.Trimesh(np.vstack([V,V[u]]),F,vertex_normals=np.vstack([N,CN]),process=False);x.metadata['closed']=q.is_watertight;out[k]=(x,None)
    def put(name,ps):
        vs=[];fs=[];ws=[];o=0
        for v,f,w in ps:vs.append(v);fs.append(f+o);ws.append(w);o+=len(v)
        if vs:out[name]=(trimesh.Trimesh(np.vstack(vs),np.vstack(fs),process=False),np.concatenate(ws))
    for k in('hand','foot'):
        for sd,s in(('L',1),('R',-1)):put(f'{k}_{sd}',[a for a in S[k] if a[0][:,0].mean()*s>0])
    put('tee',S['tee'][:1]);sm=man(*S['shorts'][0][:2]);cy=float(W1(73.6,c));bt=float(S['shorts'][0][0][:,1].min())
    box=lambda x0,x1,y0,y1:M3.Manifold.cube((x1-x0,y1-y0,60.)).translate((x0,y0,-30.))
    nt=box(-3,3,bt-3,cy)  # 가랑이 아래를 쐐기로 파서 두 다리로 나누고, 바깥 옆단을 그림처럼 올린다
    nt=nt.trim_by_plane((-1.,-.30,0.),-(.30*cy)/1.).trim_by_plane((1.,-.30,0.),-(.30*cy)/1.)
    sm=sm-nt
    for s0 in(1,-1):
        q0=box(0,25,bt-3,bt+8) if s0>0 else box(-25,0,bt-3,bt+8);sm=sm-cut(q0,(.22*s0,-1,0),(3*s0,bt+.1,0))
    q=tm(sm);put('shorts',[(np.array(q.vertices),np.array(q.faces),np.zeros(len(q.vertices)))])
    # 머리: 눈알 판(w=1)을 따로
    p,w,t=D['head'];e=(w[t]>.9).all(1);hc=comps(p,t[~e],w);ears=[q for q in hc if 1500<len(q[1])<2600 and abs(q[0][:,0].mean())>6];assert len(ears)==2
    put('face',[neckfix(q) for q in hc if not any(q is z for z in ears)])   # 귀는 네 캐릭터 모두 따로 둔다
    for sd,s in(('L',1),('R',-1)):put('eye_'+sd,[a for a in comps(p,t[e],w) if a[0][:,0].mean()*s>0])
    H=comps(*[D['hairL'][i] for i in(0,2,1)]);g={k:[] for k in('hair_front','hair_side_L','hair_side_R','hair_back','hair_bun_L','hair_bun_R')}
    hm=man(H[0][0],H[0][1])
    for a in H[1:]:
        nf=len(a[1]);sd='L' if a[0][:,0].mean()>0 else 'R';low=a[0][a[0][:,1]<np.percentile(a[0][:,1],40)]
        k='hair_front' if nf==440 else 'hair_side_'+sd if nf==520 else 'hair_bun_'+sd if nf==400 else 'hair_back' if nf==680 else ('hair_side_'+sd if low[:,2].mean()>-1 else 'hair_back');g[k].append(a)
    def addm(k,m):
        if abs(m.volume())>.05:
            x=tm(m);g.setdefault(k,[]).append((np.array(x.vertices),np.array(x.faces),np.zeros(len(x.vertices))))
    if n=='haru':
        ah=biggest(cut(hm,(0,1,0),(0,160.9,0)).trim_by_plane((-1.,0,0),-7.).trim_by_plane((1.,0,0),-7.));hm=hm-ah;addm('hair_ahoge',ah)
        for sd,s in(('L',1),('R',-1)):
            b=cut(hm,(s*.85,.5,0),(7.7*s,155,0));b=biggest(b);hm=hm-b;addm('hair_bun_'+sd,b)
    elif n in('moa','sia'):
        for sd,s in(('L',1),('R',-1)):
            b=cut(cut(hm,(0,-.9,.35),(0,137,3)),(s,0,0),(0,0,0));b=cut(b,(0,0,1),(0,0,1.5));hm=hm-b
            for q in b.decompose():addm('hair_side_'+sd,q)
    for q in hm.decompose():
        if abs(q.volume())>1:addm('hair_base',q)
    for k in('hair_back','hair_base'):g[k]=[(tuck(a[0],n),a[1],a[2]) for a in g.get(k,[])]
    for k,a in g.items():put(k,a)
    if 'ear' in D:ears=comps(*[D['ear'][i] for i in(0,2,1)])   # 시아·작화선생: 얼굴 메시의 귀와 겹쳐 있어 따로 만든 귀만 쓴다
    sh=lambda q:(q[0]+np.array((0,0,EARZ[n])),q[1],q[2])
    for sd,s in(('L',1),('R',-1)):
        put('ear_'+sd,[sh(q) for q in ears if q[0][:,0].mean()*s>0])
        if 'drop' in D:put('earring_'+sd,[sh(q) for q in comps(*[D['drop'][i] for i in(0,2,1)]) if q[0][:,0].mean()*s>0])
    if 'ribbon' in D:put('ribbon_L',comps(*[D['ribbon'][i] for i in(0,2,1)])[:1])
    if 'band' in D:put('headband',comps(*[D['band'][i] for i in(0,2,1)]))
    if 'pencil' in D:put('pencil_L',[(np.c_[q[0][:,0]+1.3,q[0][:,1]+2.,-2.-(q[0][:,2]+4)*.5],q[1][:,::-1],q[2]) for q in comps(*[D['pencil'][i] for i in(0,2,1)])])   # 그림처럼 귀 위에서 뒤로 비스듬히
    return out,{k:v.tolist() for k,v in J.items()}
if __name__=='__main__':
    for n in WHO:
        o,J=make(n);print('##',n)
        for k,(m,_) in o.items():print(f'{k}:{len(m.faces)}',m.bounds.round(0).astype(int).tolist(),'닫힘' if m.is_watertight else '열림',end=' | ')
        print()
