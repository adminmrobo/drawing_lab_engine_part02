"""GPT가 그린 겹 그림(L1 몸, L2 옷, L3 완성, L4 머리카락만)과 얼굴 그림(눈 감음, 입 두 가지)을 투명 배경 2D 파츠로 나눈다.
python3 -I build/cut2d.py <겹 그림 폴더> <얼굴 그림 폴더> <파츠를 둘 폴더> <이름> [이름 …]
파츠: hair_back(머리카락 전체, 몸 뒤), body, shorts, tee, hair_front(완성 그림 L3에서 머리카락이 보이는 자리를 그대로 자른 것), face_eyes_closed, face_mouth_small, face_mouth_wide
쌓는 순서: hair_back → body → face_* → shorts → tee → hair_front. 모두 1024×1536."""
import sys,os,json
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ND
def load(p):return np.array(Image.open(p).convert('RGB').resize((1024,1536)))
def fg(a,small=None):   # 배경과 이어진 흰색만 배경. small: 둘러싸인 흰 곳 가운데 이보다 큰 것(얼굴 자리)은 비운다
    m=a.min(2)<236;lab,n=ND.label(~m);edge=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]);out=~np.isin(lab,edge[edge>0])
    if small:
        sz=ND.sum(~m,lab,range(1,n+1));out&=~np.isin(lab,[i+1 for i,s in enumerate(sz) if s>small])
    return out
def hsv(a):
    f=a.astype(float)/255;mx=f.max(2);mn=f.min(2);d=mx-mn+1e-6;r,g,b=f[...,0],f[...,1],f[...,2]
    return np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60,(mx-mn)/(mx+1e-6),mx
def big(m):
    lab,n=ND.label(m)
    if n==0:return m
    return lab==(1+int(np.argmax(ND.sum(m,lab,range(1,n+1)))))
def clean(m,hole=1500,isl=500):
    m=ND.binary_closing(m,iterations=6);lab,n=ND.label(~m);sz=ND.sum(~m,lab,range(1,n+1));m=m|np.isin(lab,[i+1 for i,s in enumerate(sz) if s<hole])
    lab,n=ND.label(m);sz=ND.sum(m,lab,range(1,n+1));return np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=isl])
def save(img,m,p):Image.fromarray(np.dstack([img.astype(np.uint8),(m*255).astype(np.uint8) if m.dtype==bool else m])).save(p,lossless=True)
def run(ldir,fdir,odir,who):
    rep=[]
    for a in('v00','v30'):
        L1,L2,L3,L4=[load(f'{ldir}/{a}_{who}_{k}.png') for k in('L1_body','L2_dress','L3_all','L4_hair')];f1,f2,f3=fg(L1),fg(L2),fg(L3);f4=fg(L4,small=2500)
        h,s,v=hsv(L2);cls=np.zeros(f2.shape,int);cls[(s<.2)&(v>.15)&(v<.48)]=3;cls[(h>220)&(h<310)&(s>.03)&(s<.22)&(v>.5)&(v<.9)]=2;cls[(h>10)&(h<45)&(s>.08)&(v>.78)]=1;cls[~f2]=0
        for c in(1,2,3):
            m=ND.binary_opening(cls==c,iterations=2);cls[(cls==c)&~m]=0
        un=f2&(cls==0);_,idx=ND.distance_transform_edt(cls==0,return_indices=True);cls[un]=cls[idx[0],idx[1]][un];mt=big(cls==2);ms=big(cls==3)
        # 앞머리: 완성 그림(L3)에서 옷 입은 그림(L2)과 달라진 자리 = 머리카락이 보이는 자리. 그림도 L3에서 가져와 팔·옷과 어긋나지 않게 한다
        d32=np.abs(L3.astype(int)-L2.astype(int)).sum(2);vis=ND.binary_opening((d32>45)|(f3&~f2),iterations=3);lab,n=ND.label(vis);sz=np.array(ND.sum(vis,lab,range(1,n+1))) if n else np.array([])
        vis=np.isin(lab,[i+1 for i,s_ in enumerate(sz) if s_>=1200])&ND.binary_dilation(f4,iterations=4)   # 머리카락 그림(L4)과 겹치는 자리만: 옷의 잔 차이와 얼굴(눈)은 뺀다
        vis=ND.binary_closing(vis,iterations=1);lab,n=ND.label(~vis);sz=ND.sum(~vis,lab,range(1,n+1));vis|=np.isin(lab,[i+1 for i,s_ in enumerate(sz) if s_<120])   # 가닥 사이로 보이는 눈은 메우지 않는다
        ys_=np.where(f1)[0];t_=ys_.min();h_=int((ys_.max()-t_)*.16)+20;eb=np.zeros_like(vis);eb[t_-10+int(h_*.30):t_-10+int(h_*.66)]=True;vis&=~eb|ND.binary_erosion(f4,iterations=1)   # 눈 높이에서는 머리카락 그림(L4)에 실제로 있는 자리만
        hf=ND.binary_dilation(vis,iterations=1)&f3;hfa=np.array(Image.fromarray((hf*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
        d=f'{odir}/{who}_{a}';os.makedirs(d,exist_ok=True)
        for nm,(img,m) in dict(hair_back=(L4,f4),body=(L1,f1),shorts=(L2,ms),tee=(L2,mt),hair_front=(L3,hfa)).items():save(img,m,f'{d}/{nm}.webp')
        stack=f1|ms|mt|f4;P=dict(size=[1024,1536],order=['hair_back','body','face_*','shorts','tee','hair_front'],restack_overlap=round(float((stack&f3).sum()/(stack|f3).sum()),3),face={})
        B=L1.astype(int);ys=np.where(f1)[0];top=ys.min();hy1=top+int((ys.max()-top)*.16);hx=np.where(f1[top:hy1].any(0))[0];box=(max(hx.min()-10,0),max(top-10,0),hx.max()+10,hy1+10);bh=box[3]-box[1]
        for k,nm,y0,y1,er,mn in(('E1_closed','eyes_closed',.30,.62,3,25),('M1_open_small','mouth_small',.52,.80,7,60),('M2_open_wide','mouth_wide',.52,.80,7,60)):
            p=f'{fdir}/{a}_{who}_{k}.png'
            if not os.path.exists(p):continue
            A=load(p).astype(int);fa=fg(A);df=(np.abs(A-B).sum(2)>(60 if er==3 else 70))&ND.binary_erosion(f1,iterations=er);hm=np.zeros_like(df);hm[box[1]+int(bh*y0):box[1]+int(bh*y1),box[0]:box[2]]=True;df&=hm
            lab,n=ND.label(ND.binary_dilation(df,iterations=7 if er==3 else 6));sz=np.array(ND.sum(df,lab,range(1,n+1)))
            if n==0:continue
            keep=[i+1 for i,s_ in enumerate(sz) if s_>mn] or [1+int(np.argmax(sz))]
            al=np.array(Image.fromarray(((ND.binary_dilation(np.isin(lab,keep),iterations=5)&f1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5)));save(A,al,f'{d}/face_{nm}.webp')
            P['face'][nm]=dict(pieces=len(keep),outline_overlap=round(float((fa&f1).sum()/(fa|f1).sum()),3))
        json.dump(P,open(d+'/parts.json','w'),ensure_ascii=False);rep.append((a,P['restack_overlap'],{k:(v['pieces'],v['outline_overlap']) for k,v in P['face'].items()}))
    print(who,rep)
if __name__=='__main__':
    for w in sys.argv[4:]:run(sys.argv[1],sys.argv[2],sys.argv[3],w)
