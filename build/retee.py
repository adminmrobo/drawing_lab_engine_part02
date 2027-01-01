"""묶어 둔 인형의 티셔츠를 2D 기준 그림(asset_parts/<이름>/2d_front/tee.png, tee_filled.png)에 맞춰 고친다.
 (1) 가슴 윤곽이 드러나지 않게: 앞면의 골(가슴 사이, 가슴 아래)을 메워 천이 가슴 끝에서 평평하게 떨어지게 한다. 몸보다 안으로는 들어가지 않는다(바깥으로만 옮김)
 (2) 허리 아래 가로 주름: 그림에서 읽은 높이(옷 길이의 65·74·81·88% 지점)에 완만한 둔덕 네 줄
python3 build/retee.py haru moa sia teacher   (reneck 다음에. 원본은 build/orig2_<이름>_tee.npz)"""
import numpy as np,os,sys
from scipy import ndimage as ND
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import rehead,reneck
sst=reneck.sst;H=.5
FOLD=((.65,.10,.26),(.74,-.07,.32),(.81,.05,.28),(.88,-.04,.22))   # (옷 길이에서의 자리, 기울기, 높이 cm)
def run(who):
    M=rehead.load(who);f=os.path.join(HERE,'orig2_%s_tee.npz'%who)
    if not os.path.exists(f):np.savez_compressed(f,p=M['tee'][0],nw=M['tee'][1],t=M['tee'][2])
    D=np.load(f);p=D['p'].astype(float)/150;nw=D['nw'].astype(float);t=D['t'].reshape(-1,3);top,bot=p[:,1].max(),p[:,1].min()
    for _ in range(2):   # 주름을 담을 만큼 몸통 부분을 촘촘하게
        m=((np.abs(p[t][:,:,0])<13)&(p[t][:,:,1]<top-6)).all(1)
        if len(p)+int(m.sum())*1.6>60000:break
        p,nw,t=reneck.subdivide(p,nw,t,m)
    _,ix,inv=np.unique((p*150).round().astype(np.int64),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();q=p[ix];tw=inv[t]
    nq=np.zeros_like(q);np.add.at(nq,inv,nw[:,:3]);nq/=np.linalg.norm(nq,axis=1,keepdims=True)+1e-9
    # (1) 앞면 높이 지도 → 골 메우기
    from scipy.interpolate import griddata
    x0,y0=-13.,bot-1;nx=int(26/H)+1;ny=int((top-y0)/H)+2;fr=(nq[:,2]>-.2)&(q[:,2]>1.5)&(np.abs(q[:,0])<12.7)
    GX,GY=np.meshgrid(x0+H*np.arange(nx),y0+H*np.arange(ny));Z=np.full((ny,nx),-99.);np.maximum.at(Z,(((q[fr,1]-y0)/H).round().astype(int),((q[fr,0]-x0)/H).round().astype(int)),q[fr,2]);Z=np.where(Z>-90,Z,np.nan);Zn=griddata(q[fr][:,:2],q[fr,2],(GX,GY),method='nearest');Z=np.where(np.isnan(Z),Zn,Z);Z=ND.gaussian_filter(Z,.8)
    def hull(v):   # 한 줄의 위쪽 볼록 껍질: 골을 곧게 이어 메운다
        n=len(v);st=[]
        for i in range(n):
            while len(st)>1 and (v[st[-1]]-v[st[-2]])*(i-st[-2])<=(v[i]-v[st[-2]])*(st[-1]-st[-2]):st.pop()
            st.append(i)
        return np.interp(np.arange(n),st,v[st])
    E=np.array([hull(r) for r in Z])                                      # 가슴 사이
    rb=int(np.argmax(E[:,nx//2-14:nx//2+15].max(1)*(GY[:,0]>top-24)*(GY[:,0]<top-8)))   # 가슴 끝 높이
    for r in range(rb-1,-1,-1):E[r]=np.maximum(E[r],E[r+1]-.20*H)          # 가슴 끝에서 아래로: 1cm 내려갈 때 0.3cm씩 몸 쪽으로
    up=np.array([hull(E[rb:,c]) for c in range(nx)]).T;E[rb:]=np.maximum(E[rb:],up)   # 가슴 위: 깃에서 가슴 끝까지 곧게
    Es=ND.gaussian_filter(E,2.2);Es+=max(0.,float((Z-Es)[int((top-26-y0)/H):int((top-6-y0)/H),4:-4].max()))+.05;dz=np.maximum(ND.map_coordinates(Es,[(q[:,1]-y0)/H,(q[:,0]-x0)/H],order=1,mode='nearest')-q[:,2],0)
    wt=sst(1.5,4.5,q[:,2])*sst(-.3,.1,nq[:,2])*sst(12.9,11.6,np.abs(q[:,0]))*sst(top-2.,top-6.,q[:,1]);q[:,2]+=dz*wt
    # (2) 허리 아래 가로 주름(몸통을 한 바퀴 돎. 옆에서 앞 가운데로 갈수록 옅어짐)
    L=top-bot;u=np.zeros(len(q));ang=np.arctan2(q[:,0],q[:,2]+1.5)
    for k,(fy,sl,a) in enumerate(FOLD):
        sx=1 if k%2 else -1;yc=top-L*fy+sl*2.2*q[:,0]*sx+.4*np.sin(ang*2+k*1.3);fade=np.where(q[:,2]>0,np.exp(-((q[:,0]-4.5*sx)/8.5)**2),.55)
        u=np.maximum(u,a*np.exp(-((q[:,1]-yc)/1.0)**2)*fade)
    hz=np.c_[nq[:,0],0*nq[:,0],nq[:,2]];hz/=np.linalg.norm(hz,axis=1,keepdims=True)+1e-9;q+=hz*(u*sst(13.,11.,np.abs(q[:,0]))*sst(bot+.6,bot+2.2,q[:,1]))[:,None]
    fn=np.cross(q[tw[:,1]]-q[tw[:,0]],q[tw[:,2]]-q[tw[:,0]]);vn=np.zeros_like(q)
    for c in range(3):np.add.at(vn,tw[:,c],fn)
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;sg=1 if (vn*nq).sum()>0 else -1;nw[:,:3]=vn[inv]*sg*127
    assert len(p)<65536;M['tee']=((q[inv]*150).round().astype(np.int64),nw.round().astype(np.int64),t.reshape(-1));print(who,'티셔츠 정점',len(p),'메운 깊이 최대 %.1fcm'%(dz*wt).max());rehead.save(who,M)
if __name__=='__main__':
    for w in sys.argv[1:]:run(w)
