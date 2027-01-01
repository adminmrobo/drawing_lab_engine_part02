"""하루 옷장 — 옷도 몸과 같은 방법(단면 관과 둥근 덩어리)으로 직접 만든다. 꼭짓점마다 몸과의 거리를 적어 접점을 보여 준다."""
from body3d import *
B=HARU;INN=1.;clip=np.clip
def sleeves(P,R,n,cut,off):
    S=lim(P);A=np.array(B['arm'][:n],float);u=A[-1]-A[-2];u/=np.linalg.norm(u);c=A[-1]+u*cut
    return smax(chain(S,A,R,1.6)-off,(S-c.astype(np.float32))@u.astype(np.float32),.5)
def collar(P,d,r=(6.6,6.6,8.4),c=(0,133.3,1.2)):return smax(d,-ell(P,c,r),.6)
def pelvisleg(P,add,lo,hi,off,k=2.4):
    g=[(a,b-add*.5,c+add,e-add,f+add) for a,b,c,e,f in B['leg'] if a>lo-8];return smax(smax(sm(torso(P,B),tube(lim(P),g,2.1,lo-4,90.),k)-off,lo-P[...,1],.5),P[...,1]-hi,.5)
def lower(P,rows,lo,hi,p=2.1):return tube(P,[(y,-w,w,b,f) for y,w,b,f in rows],p,lo,hi)
def hoodie(P):
    y=P[...,1];S=lim(P);d=torso(P,B,2.6);d=sm(d,lower(P,[(80,15.4,-9.,8.8),(88,15.8,-9.2,9.4),(97,13.2,-7.8,9.4),(108,11.6,-8.,9.)],82,108),4.)
    d=sm(d,sleeves(P,[3.4,3.75,3.7,3.6,3.55,3.1,2.5],7,-1.2,0),3.6)-.75;d=d+.2*np.sin(y*.95+S[...,0]*.5)*clip((104-y)/8,0,1)*clip((y-88)/3,0,1)+.3*clip((87.5-y)/1.5,0,1)
    d=collar(P,smax(d,83.6-y,.6),(5.9,5.6,7.4),(0,133.2,1.6))
    h=np.linspace(-np.pi*.98,np.pi*.98,29);ring=chain(P,[(6.9*np.sin(t),128.2+1.9*np.cos(t+np.pi)*1.1-(.5 if abs(t)<.4 else 0),-1.2+7.7*np.cos(t)) for t in h],[1.55+1.15*(1-np.cos(t))/2 for t in h],.04)
    return sm(sm(d,ring,1.),smax(ell(P,(0,126.6,-9.2),(8.2,6.4,3.9)),-ell(P,(0,131.6,-7.6),(5.6,4.4,3.)),.8),1.4)
def blouse(P):
    y=P[...,1];d=sm(torso(P,B,1.1),sleeves(P,[3.3,4.5,4.7,3.3],4,-2.6,0),2.6)-.42;d=smax(d,94.2-y,.4);t=np.arctan2(P[...,0],P[...,2]);d=collar(P,d,(6.9,7.,8.8),(0,133.2,1.6))
    fr=chain(P,[(6.7*np.sin(q),127.6-3.1*np.cos(q)+.5*np.cos(q*22),1.+7.3*np.cos(q)) for q in np.linspace(-np.pi,np.pi,90)],[.62]*90,.04);return sm(d,fr,.4)
SK=[(96,10.6,-6.8,8.),(92,12.4,-7.9,8.7),(86,15.9,-11.2,10.4),(80,17.9,-12.8,12.),(72,20.2,-14.4,14.),(62,22.6,-16.2,16.2)]
def skirt(P):
    y=P[...,1];t=np.arctan2(P[...,0],P[...,2]);a=clip((94-y)/16,0,1);return lower(P,SK,64,96)+(.75*a)*np.abs(((t*26/(2*np.pi))%1)-.5)*2-.2*a
def dress(P):
    y=P[...,1];t=np.arctan2(P[...,0],P[...,2]);u=sm(torso(P,B,.7),sleeves(P,[3.35,3.55,3.6,3.4],4,-2.8,0),3.)-.45;u=smax(u,96-y,.5)
    s=lower(P,[(103,9.4,-6.,8.),(97,11.4,-7.4,8.6),(90,14.8,-10.2,9.8),(82,17.2,-12.,11.4),(72,19.2,-13.4,13.2),(62,21.,-14.8,14.8)],64,103)+.5*clip((96-y)/20,0,1)*np.cos(t*11);return collar(P,sm(u,s,1.2),(6.9,6.9,8.8))
def sport(P):
    S=lim(P);d=torso(P,B)-.42;d=smax(d,107.6-P[...,1],.4);d=smax(d,-ell(P,(0,134.,1.5),(7.4,10.6,10.)),.5);return smax(d,-ell(S,(14.,126.6,-1.2),(5.4,9.6,8.6)),.6)
def shorts2(P):return shorts(P,B)
def jeans(P):
    y=P[...,1];d=pelvisleg(P,.75,12,92.5,.4);S=lim(P);cu=smax(smax(tube(S,[(a,b-1.35,c+1.35,e-1.4,f+1.4) for a,b,c,e,f in B['leg'] if a<40],2.1,6,30.)-.45,12.-y,.4),y-17.5,.4);k=np.sin(y*1.5)*.13*clip(1-abs(y-48)/8,0,1);return sm(d+k,cu,.15)
def jogger(P):
    y=P[...,1];S=lim(P);g=[(a,b-INN,c+(1.9 if 18<a<80 else .8),e-(1.8 if a>16 else .7),f+(1.6 if a>16 else .7)) for a,b,c,e,f in B['leg']];g=[(a,max(b,.35),c,e,f) for a,b,c,e,f in g]
    d=smax(smax(sm(torso(P,B),tube(S,g,2.1,6,90.),2.4)-.45,11.-y,.5),y-95,.5);return d+.28*np.sin(y*.9+S[...,0]*.3)*clip((34-y)/12,0,1)*clip((y-15)/3,0,1)+.35*clip((14.5-y)/1.,0,1)
def coat(P,hem,flare,op,add):
    y=P[...,1];x=P[...,0];S=lim(P);d=torso(P,B,3.2+add)
    d=sm(d,lower(P,[(hem-6,18.5+flare,-13-flare,13.),(76,17.8+flare*.5,-12.2,12.),(88,16.6,-10.4,11.2),(98,13.8,-8.6,10.8),(110,12.4,-8.8,10.6),(118,11.4,-9.,9.6)],hem,119),4.5)
    d=sm(d,sleeves(P,[3.7,4.3,4.4,4.3,4.2,3.8,3.4],7,-3.2,0),3.8)-1.35-add*.5;d=smax(d,hem-y,.4);d=collar(P,d,(6.6,6.6,9.),(0,132.6,2.6));d=np.maximum(d,-(d+1.5))
    w=op[0]+(op[1]-op[0])*clip((122-y)/(122-hem),0,1);return np.where(P[...,2]>1,smax(d,w-abs(x),.3),d)
def lapel(P,d):
    S=lim(P);l=chain(S,[(5.2,128.8,-4.),(6.6,127.6,1.5),(6.6,122.5,7.6),(5.6,115.,12.6),(4.6,107.,12.6)],[1.1,1.5,1.7,1.5,.3],.04);return sm(d,l,.35)
def labcoat(P):return lapel(P,coat(P,52,1.5,(3.6,8.6),.2))
def blackcoat(P):return lapel(P,coat(P,66,0,(2.4,5.),.5))
def scarf(P):
    h=np.linspace(-np.pi,np.pi,41);a=chain(P,[(6.3*np.sin(t),130.2-1.8*np.cos(t)+.5*np.sin(3*t),.2+7.*np.cos(t)) for t in h],[2.35+.25*np.sin(5*t) for t in h],.04);b=chain(P,[(5.8*np.sin(t),132.6-1.2*np.cos(t),-.3+6.*np.cos(t)) for t in h],[1.9]*41,.04)
    q=np.linspace(0,1,12);tl=[(3.6+1.2*k,127.5-26*k,9.4+5.6*np.sin(min(1,k*2.1)*np.pi/2)) for k in q];f=(P-0).copy();f[...,0]=(P[...,0]-4.2)*.55+4.2;t=chain(f,tl,[1.7]*12,.04)*.9;return sm(sm(a,b,.3),smax(t,102.-P[...,1],.4),.4)
def shoe(P,hi):
    S=lim(P);c=min(B['leg']);x=(c[1]+c[2])/2;k=.86;Q=np.stack([(S[...,0]-x)/k,S[...,1]/k,(S[...,2]-5.0)/k],-1)
    d=cone(Q,(-.2,4.2,-9.2),(1.,3.4,3.5),4.1,3.6);d=sm(d,ell(Q,(1.,2.9,5.2),(4.9,3.6,6.9)),2.4);d=sm(d*k,tube(S,[(a,b-1.,c_+1.,e-1.1,f+1.1) for a,b,c_,e,f in B['leg'] if a<45],2.1,3.6,hi+1),3.)
    so=smax(ell(Q*np.array((1,.0001,1),np.float32),(.85,0,-.6),(5.35,9,12.6)),abs(P[...,1]-1.05)-1.05,.5)*k;return smax(smax(sm(d,so,.35),P[...,1]-hi,.5),-P[...,1],.3)
G={'hoodie':(hoodie,(-44,81,-16),(44,137,15),.78),'blouse':(blouse,(-34,88,-13),(34,133,15),.6),'skirt':(skirt,(-25,62,-19),(25,98,19),.72),'dress':(dress,(-34,62,-18),(34,133,17),.78),'sport':(sport,(-16,105,-12),(16,133,15),.55),
 'jeans':(jeans,(-19,10,-13),(19,95,13),.8),'jogger':(jogger,(-19,9,-13),(19,97,13),.82),'labcoat':(labcoat,(-46,50,-20),(46,134,18),.8),'coat':(blackcoat,(-46,64,-20),(46,134,18),.8),'scarf':(scarf,(-13,99,-12),(13,138,18),.55),
 'sneaker':(lambda P:shoe(P,9.6),(-19,-1,-9),(19,11,18),.42),'boots':(lambda P:shoe(P,30.),(-19,-1,-11),(19,32,18),.55)}
if __name__=='__main__':
    Z=dict(np.load('haru.npz'));Z['w_tee']=clip(body(Z['tee_v'],B)[0]/6,0,1);Z['w_shorts']=clip(body(Z['shorts_v'],B)[0]/6,0,1)
    for k,(f,lo,hi,h) in G.items():
        v,n,t=mesh(f,lo,hi,h);Z[k+'_v'],Z[k+'_n'],Z[k+'_t']=v,n,t;Z['w_'+k]=clip(body(v,B)[0]/6,0,1);print(k,len(v),len(t))
    np.savez('haru_all.npz',**Z)
