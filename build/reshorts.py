"""묶어 둔 인형의 반바지를 2D 기준 그림(asset_parts/<이름>/2d_front/shorts.png)에 맞춰 고친다.
 (1) 허리선: 맨 위 2.3cm를 띠처럼 살짝 도드라지게, 그 아래에 얕은 홈
 (2) 앞 여밈: 가운데 솔기 홈과, 그 옆으로 덧단(폭 1.7cm, 아래 끝은 둥글게)
 (3) 옆 트임: 옆 솔기에서 밑단이 둥글게 올라간다(최대 3cm. 뷰어가 몸을 가리는 높이 75cm를 넘지 않는다)
python3 build/reshorts.py haru moa sia teacher   (retee 다음에. 원본은 build/orig2_<이름>_shorts.npz)"""
import numpy as np,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import rehead,reneck
sst=reneck.sst
def run(who):
    M=rehead.load(who);f=os.path.join(HERE,'orig2_%s_shorts.npz'%who)
    if not os.path.exists(f):np.savez_compressed(f,p=M['shorts'][0],nw=M['shorts'][1],t=M['shorts'][2])
    D=np.load(f);p=D['p'].astype(float)/150;nw=D['nw'].astype(float);t=D['t'].reshape(-1,3);top,bot=p[:,1].max(),p[:,1].min()
    for _ in range(2):
        c=p[t];m=((c[:,:,1]>top-3.2).all(1))|((np.abs(c[:,:,0])<3.2)&(c[:,:,2]>0)&(c[:,:,1]>top-11)).all(1)|((np.abs(c[:,:,0])>9.5)&(c[:,:,1]<bot+6.5)).all(1)
        if len(p)+int(m.sum())*1.6>60000:break
        p,nw,t=reneck.subdivide(p,nw,t,m)
    _,ix,inv=np.unique((p*150).round().astype(np.int64),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();q=p[ix];tw=inv[t]
    nq=np.zeros_like(q);np.add.at(nq,inv,nw[:,:3]);nq/=np.linalg.norm(nq,axis=1,keepdims=True)+1e-9
    hz=np.c_[nq[:,0],0*nq[:,0],nq[:,2]];hz/=np.linalg.norm(hz,axis=1,keepdims=True)+1e-9;x,y,z=q[:,0].copy(),q[:,1].copy(),q[:,2].copy()
    out=(nq*(q-np.array((0,q[:,1].mean(),0)))).sum(1)>0   # 겉면만(안쪽 면이 있으면 그대로 둔다)
    d=.26*sst(top-2.6,top-2.2,y)-.12*np.exp(-((y-(top-2.55))/.28)**2)                                             # 허리 띠와 그 밑의 홈
    fr=sst(.5,2.,z)*sst(top-10.6,top-9.4,y)*sst(top-2.1,top-2.5,y)
    d+=-.13*np.exp(-(x/.22)**2)*sst(.5,2.,z)*sst(bot+6.,bot+8.,y)*sst(top-2.1,top-2.5,y)                            # 가운데 솔기
    r=np.hypot(np.maximum(x-.0,0)-.0,np.minimum(y-(top-8.9),0));d+=.15*sst(1.9,1.55,np.where(y>top-8.9,x,r))*sst(.15,.4,x)*fr-.10*np.exp(-((np.where(y>top-8.9,x,r)-1.75)/.2)**2)*sst(0.,.3,x)*fr
    q+=hz*(d*out)[:,None]
    xm=np.abs(x).max();g=sst(xm-9.5,xm-.4,np.abs(x))**1.4;s=g;v=sst(xm-3.,xm-.5,np.abs(x))*np.exp(-((z+1.)/.9)**2);k=np.clip(1-(y-bot)/7.,0,1)**1.5   # 옆 트임: 밑단이 옆 솔기로 갈수록 둥글게 올라가고, 솔기에서 V자로 갈라진다
    q[:,1]+=np.minimum((2.5*s+.6*v)*k,np.maximum(74.7-y,0));q+=hz*(.3*s*k)[:,None]
    # (4) 뒷면: 엉덩이 사이 골과 아래 골을 메워 천이 평평하게 떨어지게(바깥으로만 옮김)
    from scipy import ndimage as ND
    H=.5;xm2=np.abs(q[:,0]).max();x0,y0=-xm2,bot-1;nx=int(2*xm2/H)+2;ny=int((top-y0)/H)+2;bk=(q[:,2]<-1.5)&(nq[:,2]<.2)
    Z=np.full((ny,nx),-99.);np.maximum.at(Z,(((q[bk,1]-y0)/H).round().astype(int),((q[bk,0]-x0)/H).round().astype(int)),-q[bk,2]);ok=Z>-90;ws=ND.gaussian_filter(ok.astype(float),1.)+1e-6;Z=np.where(ok,Z,ND.gaussian_filter(np.where(ok,Z,0),1.)/ws);Z[ws<.05]=Z[ws>=.05].min();Z=ND.gaussian_filter(Z,.8)
    def hull(v):
        n=len(v);st=[]
        for i in range(n):
            while len(st)>1 and (v[st[-1]]-v[st[-2]])*(i-st[-2])<=(v[i]-v[st[-2]])*(st[-1]-st[-2]):st.pop()
            st.append(i)
        return np.interp(np.arange(n),st,v[st])
    E=np.array([hull(r) for r in Z]);rb=int(np.argmax(E.max(1)))
    for r in range(rb-1,-1,-1):E[r]=np.maximum(E[r],E[r+1]-.12*H)
    Es=ND.gaussian_filter(E,2.);Es+=max(0.,float((Z-Es)[3:-3,4:-4].max()))+.05
    dzb=np.maximum(ND.map_coordinates(Es,[(q[:,1]-y0)/H,(q[:,0]-x0)/H],order=1,mode='nearest')+q[:,2],0)
    q[:,2]-=dzb*sst(-1.5,-4.,q[:,2])*sst(.3,-.1,nq[:,2])*sst(xm2-.3,xm2-2.5,np.abs(q[:,0]))*sst(top-.8,top-3.2,q[:,1])*(1-sst(bot+7.,bot+3.5,q[:,1])*sst(3.5,1.,np.abs(q[:,0])))*out
    fn=np.cross(q[tw[:,1]]-q[tw[:,0]],q[tw[:,2]]-q[tw[:,0]]);vn=np.zeros_like(q)
    for c in range(3):np.add.at(vn,tw[:,c],fn)
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;sg=1 if (vn*nq).sum()>0 else -1;nw[:,:3]=vn[inv]*sg*127
    assert len(p)<65536;M['shorts']=((q[inv]*150).round().astype(np.int64),nw.round().astype(np.int64),t.reshape(-1));print(who,'반바지 정점',len(p));rehead.save(who,M)
if __name__=='__main__':
    for w in sys.argv[1:]:run(w)
