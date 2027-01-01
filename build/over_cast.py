"""식구의 시트(앞·뒤)와 인형 윤곽 겹쳐 보기. python3 over_cast.py moa"""
import sys;from cast3d import *
from PIL import ImageDraw
who=sys.argv[1];c=CAST[who];K=c['K'];B=fitbody(who,K,c['w'],c['tor'],c['armk']);B['arm']=B['arm0'];o=Image.open(f'/home/claude/ext_ab/img_maker_lab/refs/base/{who}_shorts_sheet.png').convert('RGB');A=np.array(o).astype(int)
M=[mesh(lambda P:body(P,B),(-27,6.,-13),(27,137.6,16),.9),mesh(lambda P:skull(P,B),(-10,131,-11),(10,161,12),.6),mesh(lambda P:hand(P,B),(-28,62,-9),(28,88,10),.5),mesh(lambda P:foot(P,B),(-17,-.6,-9),(17,11.5,17),.6),mesh(lambda P:tee(P,B),(-27,89,-13),(27,133,16),.9),mesh(lambda P:shorts(P,B),(-18,70,-13),(18,94,12),.8)]
def wv(v):
    a=np.clip((np.abs(v[:,0])-np.interp(v[:,1],[60,85,100,112,126],[17,17,13.2,12.2,12.6]))/1.,0,1)*(v[:,1]>60)*(v[:,1]<128);q=v.copy();q[:,1]=v[:,1]*a+warp(v[:,1],c['w'])*(1-a);return q
s,fl,cx=outline(who);ink=A.sum(2)<735;f2=[y for y in range(930,1010) if ink[y].sum()>1000];r=np.where(ink[700,1000:])[0]+1000;ch=(r[0]+r[-1])/2
out=Image.new('RGB',(1000,1000),'white');sil=Image.new('RGBA',(1000,1000),(0,0,0,0))
for i,(x,sg) in enumerate(((cx,1),(ch,-1))):
    m=Image.new('L',(500,1000));d=ImageDraw.Draw(m)
    for v,n,t in M:
        v=wv(v);p=np.stack([250+sg*v[:,0]*K,970-v[:,1]*K],1)
        for q in t:d.polygon([tuple(p[j]) for j in q],fill=255,outline=255)
    x0=int(x-250);dy=fl-970;out.paste(o.crop((x0,dy,x0+500,min(1024,dy+1000))),(i*500,0));sil.paste(Image.new('RGBA',(500,1000),(217,79,114,255)),(i*500,0),m)
    a=np.array(out)[:,i*500:i*500+500].astype(int);k=a.sum(2)<735;k[968:980]=0;l,nn=N.label(~N.binary_closing(k,iterations=1));e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0};z=~np.isin(l,list(e));mm=np.array(m)>0;R=slice(560,955);print('앞뒤'[i],'다리 겹침',round((z[R]&mm[R]).sum()/(z[R]|mm[R]).sum()*100,1))
out.save(f'sheet_{who}.webp',quality=88);sil.save(f'sil_{who}.webp',lossless=True);b=out.convert('RGBA');t=sil.copy();t.putalpha(t.split()[3].point(lambda v:v*.5));b.alpha_composite(t);b.convert('RGB').save('/tmp/over.png')
