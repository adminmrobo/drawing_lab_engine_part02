import numpy as np,json,os,shutil,cv2,trimesh,io
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from trimesh.visual.material import PBRMaterial
from trimesh.visual import TextureVisuals
import seg,part3d,extra
E2='/home/claude/drawing_lab_engine_part02/'
K={'haru':5.69,'moa':6.01,'sia':6.12,'teacher':6.14}
ER={'haru':[2.069,142.846,6.242,146.889],'moa':[1.535,143.141,6.191,146.983],'sia':[1.646,143.2,5.87,146.592],'teacher':[1.486,144.511,5.908,146.887]}
MY={'haru':139.6,'moa':141.03,'sia':140.53,'teacher':139.3}
KO={'haru':'캐릭터1(하루)','moa':'캐릭터2(모아)','sia':'캐릭터3(시아)','teacher':'캐릭터4(작화선생)'}
NM={'face':'얼굴·머리 바탕','eye':'눈','neck':'목','hair_front':'앞머리','hair_side':'옆머리','hair_back':'뒷머리','hair_base':'머리카락 받침','hair_bun':'번','hair_ahoge':'더듬이 머리','ribbon':'흰 리본','earring':'귀걸이','ear':'귀','headband':'프릴 머리띠','pencil':'연필','torso':'몸통(목 포함)','tee':'티셔츠','shorts':'반바지','upperarm':'위팔','forearm':'아래팔','hand':'손','thigh':'허벅지','shin':'종아리','foot':'발'}
def ko(k):
    b,s=(k[:-2],{'L':' 왼쪽','R':' 오른쪽'}[k[-1]]) if k[-2:] in('_L','_R') else (k,'');return NM[b]+s
def joint(k):
    s=k[-1];b=k[:-2]
    return {'upperarm':s+'_UpperArm','forearm':s+'_LowerArm','hand':s+'_Hand','thigh':s+'_UpperLeg','shin':s+'_LowerLeg','foot':s+'_Foot'}.get(b) or ('Pelvis' if k=='shorts' else 'Chest' if k in('torso','tee') else 'HairBack' if k=='hair_back' else 'Head')
PA=dict(Chest='Pelvis',Head='Chest',HairBack='Head',Pelvis=None)
for s in 'LR':PA.update({s+'_UpperArm':'Chest',s+'_LowerArm':s+'_UpperArm',s+'_Hand':s+'_LowerArm',s+'_UpperLeg':'Pelvis',s+'_LowerLeg':s+'_UpperLeg',s+'_Foot':s+'_LowerLeg'})
def jpos(J,c):
    o=dict(Pelvis=[0,part3d.W1(83,c),0],Chest=J['waist'],Head=J['neck'],HairBack=[0,143,-5])
    for s,q in(('L',1),('R',-1)):
        for a,b in(('_UpperArm','sh'),('_LowerArm','el'),('_Hand','wr'),('_UpperLeg','hip'),('_LowerLeg','knee'),('_Foot','ank')):o[s+a]=[J[b][0]*q,J[b][1],J[b][2]]
    return {k:np.array(v,float) for k,v in o.items()}
def col(A,m):
    p=A[m].astype(float);l=p.mean(1);return np.median(p[l>np.percentile(l,45)],axis=0)
def facetex(n,skin):
    S=48;W,H=19*S,30*S;im=Image.new('RGB',(W,H),tuple(int(v) for v in skin));e=Image.open(f'{E2}tex/{n}_eye.png').convert('RGBA');x0,y0,x1,y1=ER[n]
    X=lambda x:int((x+9.5)*S);Y=lambda y:int((160-y)*S);z=e.resize((X(x1)-X(x0),Y(y0)-Y(y1)),3)
    im.paste(z,(X(x0),Y(y1)),z);z=z.transpose(0);im.paste(z,(X(-x1),Y(y1)),z)
    d=ImageDraw.Draw(im);t=np.linspace(-1,1,40);up=0 if n=='teacher' else .16;d.line([(X(1.05*q),Y(MY[n]+up*q*q)) for q in t],fill=(150,84,72),width=5)
    return im
def clean_dir(p):shutil.rmtree(p,ignore_errors=True);os.makedirs(p)
OUT='/home/claude/out/asset_parts';clean_dir(OUT);allm=[]
for n in KO:
    base=f'{OUT}/{n}';os.makedirs(base+'/2d_front');os.makedirs(base+'/2d_back');man=dict(character=KO[n],key=n,px_per_cm=K[n],unit_3d='m',axes='Y 위 · +Z 앞 · +X 캐릭터 왼쪽',rest_pose='팔을 약 40도 내린 쉬는 자세',parts={})
    fA,fP=seg.front(n);bA,bP,dy,cx=seg.back(n);bA,bP,dy,pad=extra.crown(n,bA,bP,dy) if n in('sia','teacher') else extra.pad_top(bA,bP,dy,16) if n=='moa' else (bA,bP,dy,0);man['back_pad_top_px']=pad;C={};src={}
    for view,A,P in(('front',fA,fP),('back',bA,bP)):
        Q={}
        for k,m in P.items():
            m=seg.clean(m)
            if k.startswith('eye') and m.any(): # 눈은 타원 안쪽만(머리카락 조각 제외)
                x0,y0,x1,y1=seg.EYE[n]['RL'.index(k[-1])];Y,X=np.mgrid[:m.shape[0],:m.shape[1]];m=m&(((X-(x0+x1)/2)/((x1-x0)/2+.5))**2+((Y-(y0+y1)/2-1)/((y1-y0)/2+1))**2<1)
            elif not k.startswith('hair') and m.any(): # 떨어진 외곽선 조각은 떼어 낸다
                l,q=nd.label(m,np.ones((3,3)));z=nd.sum(m,l,range(1,q+1));m=np.isin(l,1+np.where(z>=.04*z.max())[0])
            if m.sum()>=(250 if k.startswith('hair') else 40):Q[k]=m
        ks=[k for k in Q if not k.startswith('eye')];L=np.zeros(A.shape[:2],int)
        for j,k in enumerate(ks):L[Q[k]&(L==0)]=j+1
        so=seg.J[n]['so']-(dy if view=='back' else 0);Y=np.arange(L.shape[0])[:,None]
        d,ix=nd.distance_transform_edt(L==0,return_indices=True);ad=(L==0)&(d<=4)&(A.astype(int).min(2)<225)&(Y<so-7);L=np.where(ad,L[ix[0],ix[1]],L) # 주인 없는 외곽선은 가장 가까운 파츠에
        for j,k in enumerate(ks):Q[k]=L==j+1
        P=Q
        for k,m in P.items():
            al=m.copy();rgb=A.copy();note=''
            if k=='tee' and n!='teacher' and view=='front': # 머리카락에 가린 곳을 주변 색으로 메움
                h=np.zeros_like(m)
                for q,z in P.items():
                    if q.startswith('hair') and (view=='back' or 'side' in q):h|=z
                hull=cv2.convexHull(np.argwhere(nd.binary_erosion(m,iterations=1))[:,::-1].astype(np.int32));body=np.zeros(m.shape,np.uint8);ys=np.where(m.any(1))[0]
                for y in range(ys.min(),ys.max()+1):
                    xs=np.where(m[y])[0]
                    if len(xs):body[y,xs.min():xs.max()+1]=1
                fill=(body>0)&h;fp=float(fill.sum()/(m.sum()+fill.sum()))
                good=nd.binary_erosion(m,iterations=2);gg=rgb.copy();gg[~good]=np.median(A[good],axis=0).astype(np.uint8);hole=((body>0)&nd.binary_dilation(fill,iterations=5)&~good).astype(np.uint8);z=cv2.inpaint(gg,hole,5,cv2.INPAINT_TELEA)
                fr=rgb.copy();fr[hole>0]=z[hole>0];am=m|fill;yy,xx=np.where(am)
                Image.fromarray(np.dstack([fr,am.astype(np.uint8)*255])[yy.min():yy.max()+1,xx.min():xx.max()+1]).save(f'{base}/2d_{view}/tee_filled.png');man.setdefault('tee_filled_ratio',{})[view]=round(fp,2)
            yy,xx=np.where(al);b=[int(xx.min()),int(yy.min()),int(xx.max())+1,int(yy.max())+1]
            Image.fromarray(np.dstack([A,al.astype(np.uint8)*255])[b[1]:b[3],b[0]:b[2]]).save(f'{base}/2d_{view}/{k}.png')
            e=man['parts'].setdefault(k,dict(name_ko=ko(k)));e['image_'+view]=f'2d_{view}/{k}.png';e['bbox_'+view]=b;e[f'size_cm_{view}']=[round((b[2]-b[0])/K[n],1),round((b[3]-b[1])/K[n],1)]
            if view=='front':C[k]=col(A,m)
        r=extra.add(n,view,A)
        if r:
            k,im,b,sr=r;Image.fromarray(im).save(f'{base}/2d_{view}/{k}.png');e=man['parts'].setdefault(k,dict(name_ko=ko(k)));e['image_'+view]=f'2d_{view}/{k}.png';e['bbox_'+view]=b;e[f'size_cm_{view}']=[round((b[2]-b[0])/K[n],1),round((b[3]-b[1])/K[n],1)];e['source_2d']=sr
    skin=C['forearm_L'];hc=C['hair_front']
    if n=='haru':hc=np.array((246,122,138.));navy=np.array((40,58,116.))
    parts,J=part3d.make(n);c=part3d.WHO[n];jp=jpos(J,c);sc=trimesh.Scene();ft=facetex(n,skin);ft.save(f'{base}/face_color.png')
    for j in jp:
        p=PA[j];T=np.eye(4);T[:3,3]=(jp[j]-(jp[p] if p else 0))/100;sc.graph.update(frame_to='J_'+j,frame_from='J_'+p if p else 'world',matrix=T)
    for k,(m,w) in parts.items():
        j=joint(k);V=np.array(m.vertices);F=np.array(m.faces);N=m.vertex_normals if 'closed' in m.metadata else trimesh.Trimesh(V,F,process=False).vertex_normals
        if k=='tee': # 작은 점 모양 그늘을 없애기 위해 법선을 이웃과 고르게
            E0=trimesh.Trimesh(V,F,process=False).edges_unique
            for _ in range(4):
                Q=N.copy();Q0=np.array(N);Q=Q0.copy();np.add.at(Q,E0[:,0],Q0[E0[:,1]]);np.add.at(Q,E0[:,1],Q0[E0[:,0]]);N=Q/(np.linalg.norm(Q,axis=1,keepdims=True)+1e-9)
        if k=='face' or k.startswith('eye'):
            fn=trimesh.Trimesh(V,F,process=False).face_normals;fr=(fn[:,2]>.25)|k.startswith('eye');a=np.unique(F[fr]);mp=np.full(len(V),-1);mp[a]=len(V)+np.arange(len(a))
            uv=np.full((len(V)+len(a),2),.002);uv[len(V):]=np.c_[(V[a,0]+9.5)/19,(V[a,1]-130)/30];V=np.vstack([V,V[a]]);N=np.vstack([N,N[a]]);F=F.copy();F[fr]=mp[F[fr]]
            vis=TextureVisuals(uv=uv,material=PBRMaterial(name='face',baseColorTexture=ft,roughnessFactor=1.,metallicFactor=0.))
        elif n=='haru' and k.startswith('hair'):
            pal=Image.new('RGB',(8,4),tuple(int(v) for v in hc));pal.paste(tuple(int(v) for v in navy),(4,0,8,4))
            vis=TextureVisuals(uv=np.c_[np.where(w>=.5,.8,.2),np.full(len(V),.5)],material=PBRMaterial(name='hair',baseColorTexture=pal,roughnessFactor=1.,metallicFactor=0.))
        else:
            b=k[:-2] if k[-2:]in('_L','_R') else k
            q=skin if b in('torso','upperarm','forearm','hand','thigh','shin','foot','ear') else C['tee'] if k=='tee' else C['shorts'] if k=='shorts' else np.array((246,246,248.)) if b in('ribbon','earring','headband') else np.array((240,178,48.)) if b=='pencil' else hc
            vis=TextureVisuals(material=PBRMaterial(name=b,baseColorFactor=np.r_[(q/255)**2.2,1.],roughnessFactor=1.,metallicFactor=0.))
        g=trimesh.Trimesh((V-jp[j])/100,F,vertex_normals=N,visual=vis,process=False);sc.add_geometry(g,node_name=k,geom_name=k,parent_node_name='J_'+j)
        e=man['parts'].setdefault(k,dict(name_ko=ko(k)));e.update(mesh=k,joint=j,pivot_m=[round(float(v)/100,4) for v in jp[j]],size_cm_3d=[round(float(v),1) for v in np.ptp(V,axis=0)],triangles=len(F),closed=bool(m.metadata.get('closed',m.is_watertight)))
    for k,e in man['parts'].items():
        f,b,d=('image_front' in e),('image_back' in e),('mesh' in e);e['status']=' · '.join([x for x,y in(('앞 그림',f),('뒤 그림',b),('3D',d)) if y])
        if k=='neck':e['note']='3D에서는 torso에 들어 있음'
        if k=='hair_base':e['note']='다발 밑을 덮는 받침. 그림에는 따로 없음'
    if pad and n!='moa':man['parts']['hair_back']['note']=f'뒤 그림의 정수리 {pad}줄은 로컬 라이브러리 {dict(sia="L3345",teacher="L3347")[n]}의 뒷모습으로 메움'
    if n in('sia','teacher'):
        for q in'LR':man['parts']['ear_'+q]['note']='3D는 옆모습 시트에 맞춰 %.1fcm 뒤로 옮김'%-part3d.EARZ[n]
    open(f'{base}/{n}_parts.glb','wb').write(sc.export(file_type='glb'));man['joints']={j:dict(parent=PA[j],pos_m=[round(float(v)/100,4) for v in p]) for j,p in jp.items()}
    json.dump(man,open(f'{base}/parts.json','w'),ensure_ascii=False,indent=1);allm.append(man);print(n,len(man['parts']),os.path.getsize(f'{base}/{n}_parts.glb')//1024,'KB',sum(e.get('triangles',0) for e in man['parts'].values()),man.get('tee_filled_ratio'))
json.dump(allm,open('/tmp/all.json','w'),ensure_ascii=False)
