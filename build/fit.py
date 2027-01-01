"""장면마다 인형의 윤곽이 원래 그림의 인물과 같은 자리에 오도록 크기와 위치를 맞춘다"""
import json,io,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
WHO=sys.argv[1] if len(sys.argv)>1 else 'haru';S=json.load(open(f'scenes_{WHO}.json'))
def bb(m):
    y,x=np.where(m);return x.min(),x.max(),y.min(),y.max()
HB={'P01_eye':(.02,.96,.52),'P01_high':(.05,.97,.55),'P01_low':(.015,.97,.53),'P02_eye':(.015,.97,.49),'P02_high':(.045,.93,.5),'P02_low':(.005,.96,.52),'P03_eye':(.01,.97,.47),'P03_high':(.02,.92,.5),'P03_low':(.01,.965,.47),'P04_eye':(.025,.95,.5),'P04_high':(.005,.9,.47),'P04_low':(.04,.9,.5),'P05_eye':(.03,.99,.52),'P05_high':(.04,.95,.55),'P05_low':(.025,.92,.5),'P06_eye':(.03,.935,.5),'P06_high':(.03,.915,.5),'P06_low':(.015,.89,.5),
'punch_base':(.01,.97,.22,.74),'punch_low':(0,.98,.28,.77),'punch_high':(.02,.98,.29,.74),'punch_front':(.02,1.15,.14,.89),'punch_back':(.02,.98,.22,.72),'flying_base':(0,.78,.18,.82),'flying_low':(0,.89,.2,.86),'flying_high':(.01,.94,.14,.77),'flying_front':(.01,.97,.15,.87),'flying_back':(.02,.96,.19,.85)}
if WHO=='moa':HB={'P01_eye':(.02,.975,.49),'P01_high':(.02,.91,.52),'P01_low':(.02,.955,.51),'P02_eye':(.015,.965,.48),'P02_high':(.05,.93,.49),'P02_low':(.02,.965,.48),'P03_eye':(.03,.965,.5),'P03_high':(.035,.95,.52),'P03_low':(.02,.965,.49),'P04_eye':(.045,.91,.5),'P04_high':(.03,.925,.5),'P04_low':(.03,.9,.5),'P05_eye':(.01,.975,.5),'P05_high':(.035,.965,.52),'P05_low':(.015,.97,.5),'P06_eye':(.035,.955,.5),'P06_high':(.045,.9,.5),'P06_low':(.045,.93,.49),
'hammer_base':(.02,.975,.17,.8),'hammer_low':(.005,.985,.11,.87),'hammer_high':(.005,.99,.21,.76),'hammer_back':(.01,.98,.165,.775)}
if WHO=='sia':HB={'P01_eye':(.02,.975,.49),'P01_high':(.02,.965,.51),'P01_low':(.02,.97,.49),'P02_eye':(.03,.97,.48),'P02_high':(.04,.975,.49),'P02_low':(.02,.96,.49),'P03_eye':(.02,.97,.48),'P03_high':(.035,.95,.5),'P03_low':(.02,.965,.48),'P04_eye':(.03,.785,.5),'P04_high':(.05,.84,.5),'P04_low':(.03,.805,.51),'P05_eye':(.035,.975,.49),'P05_high':(.02,.975,.5),'P05_low':(.04,.955,.5),'P06_eye':(.015,.965,.5),'P06_high':(.085,.92,.51),'P06_low':(.045,.94,.5),
'sidekick_base':(.015,.985,.235,.722),'sidekick_low':(.01,.99,.24,.84),'sidekick_high':(.0,.99,.16,.87),'sidekick_back':(.01,.985,.25,.73),'guard_base':(.025,.975,.235,.71),'guard_low':(.01,.985,.22,.70),'guard_high':(.01,.985,.18,.64),'guard_back':(.02,.98,.24,.71)}
if WHO=='teacher':HB={'P01_eye':(.03,.975,.49),'P01_high':(.03,.94,.5),'P01_low':(.02,.97,.5),'P02_eye':(.03,.975,.5),'P02_high':(.05,.93,.5),'P02_low':(.02,.965,.5),'P03_eye':(.045,.965,.5),'P03_high':(.035,.955,.5),'P03_low':(.015,.965,.5),'P04_eye':(.025,.84,.5),'P04_high':(.035,.85,.5),'P04_low':(.015,.79,.48),'P05_eye':(.025,.985,.49),'P05_high':(.03,.945,.45),'P05_low':(.02,.97,.49),'P06_eye':(.04,.93,.5),'P06_high':(.045,.785,.49),'P06_low':(.045,.93,.5),
'upper_base':(.015,.98,.37,.58),'upper_low':(.01,.98,.38,.63),'upper_high':(.01,.98,.32,.655),'upper_back':(.015,.98,.35,.59)}
def hand(id):
    t=HB[id];x=(t[2]-.2,t[2]+.2) if len(t)==3 else t[2:];return np.array([x[0]*2-1,x[1]*2-1,1-t[1]*2,1-t[0]*2])
def fig(id):
    a=np.asarray(Image.open(f'scenes/{WHO}/{id}.webp').convert('RGB')).astype(int);sat=a.max(2)-a.min(2);lum=a.mean(2)
    m=lum<205 if id[:2]in('pu','fl','ha','si','gu','up') else (sat>62)|(lum<158)|((a[...,0]-a[...,2]>14)&(lum<250))
    if id=='s4_1':b=np.zeros_like(m);h,w=m.shape;b[int(.1*h):int(.88*h),int(.18*w):int(.82*w)]=1;m&=b
    l,n=nd.label(nd.binary_dilation(m,iterations=5));z=nd.sum(m,l,range(1,n+1));m&=l==1+int(np.argmax(z));return m
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={'width':760,'height':760});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8150/t5.html');g.wait_for_timeout(2500);g.evaluate('w=>VIEW.load(w)',WHO);g.wait_for_timeout(2500)
    def shot(s,mode,fr,out=None):
        w,h=(400,int(400/s['ar'])) if s['ar']<1 else (600,int(600/s['ar']))
        g.evaluate("""([s,m,fr,w,h])=>{var c=document.getElementById('gl');c.style.width=w+'px';c.style.height=h+'px';var o={top:'sport',bot:'jogger',outer:'',shoes:'foot',col:{top:'#8f8a9c',bot:'#c9c5d6',outer:'#f7f8fb',scarf:'#3a3b46',shoes:'#b9a3dc'}};if(/^(pu|fl|ha|si|gu|up)/.test(s.id))o.bot='shorts';if(s.eng=='q')o={top:'hoodie',bot:'jeans',outer:'labcoat',shoes:'sneaker',col:{top:'#b9a3dc',bot:'#4a72b0',outer:'#f7f8fb',scarf:'#3a3b46',shoes:'#b9a3dc'}};if(VIEW.who[0]=='x')o.top='suit';if(VIEW.who=='moa'&&s.eng=='q')o={top:'maid',bot:'shorts',outer:'cardigan',shoes:'loafers',col:{top:'#fbfaf8',bot:'#8f8a9c',outer:'#cf9d62',scarf:'#3a3b46',shoes:'#6d3f2c',tie:'#8d2b3b'}};if(VIEW.who=='sia'&&s.eng=='q')o={top:'maidb',bot:'shorts',outer:'',shoes:'loafers',col:{top:'#34313b',bot:'#8f8a9c',outer:'#f7f8fb',scarf:'#3a3b46',shoes:'#2c2a33',tie:'#85828e'}};if(VIEW.who=='teacher'&&s.eng=='q')o={top:'shirt',bot:'slacks',outer:'',shoes:'loafers',col:{top:'#97908f',bot:'#33343f',outer:'#f7f8fb',scarf:'#3a3b46',shoes:'#2c2a33',tie:'#85828e'}};VIEW.band=!/^ha/.test(s.id);Object.assign(VIEW,o,{mode:m,floor:m!=2,pose:s.pose,ar:s.ar,fr:fr,cam:{yaw:s.cam[0],pitch:s.cam[1],dist:s.cam[2],roll:s.cam[3],shot:'full'}});redraw()}""",[s,mode,fr,w,h]);return Image.open(io.BytesIO(g.locator('#gl').screenshot())).convert('RGB')
    T=[]
    for s in S:
        a=np.asarray(shot(s,2,[2.2,0,0])).mean(2)<200;m=fig(s['id'])
        def nb(m):
            h,w=m.shape;x0,x1,y0,y1=bb(m);return np.array([x0/w*2-1,x1/w*2-1,1-y1/h*2,1-y0/h*2])
        A=nb(a);B=hand(s['id']) if s['id'] in HB else nb(m);hs=(A[3]-A[2])/(B[3]-B[2]);ws=(A[1]-A[0])/(B[1]-B[0]);k=hs if s['ar']<1 or s['id'][:2] in('si','gu','up') else (hs*ws)**.5
        fr=[round(2.2*k,3),round(float((B[0]+B[1])/2-(A[0]+A[1])/2/k),3),round(float((B[2]+B[3])/2-(A[2]+A[3])/2/k),3)];s['fr']=fr
        m2=nd.binary_fill_holes(nd.binary_closing(np.pad(m,8),iterations=5))[8:-8,8:-8];H,Wd=m.shape;hw=200/max(H,Wd);sz=(int(Wd*hw),int(H*hw));mm=np.asarray(Image.fromarray((m2*255).astype('uint8')).resize(sz))>127
        def test(fr):
            k=fr[0]/2.2;yy,xx=np.mgrid[0:sz[1],0:sz[0]];nx=(xx+.5)/sz[0]*2-1;ny=1-(yy+.5)/sz[1]*2;u=(nx-fr[1])*k;v=(ny-fr[2])*k;h0,w0=a.shape;i=((1-v)/2*h0).astype(int);j=((u+1)/2*w0).astype(int);ok=(i>=0)&(i<h0)&(j>=0)&(j<w0);d=np.zeros_like(mm);d[ok]=a[i[ok],j[ok]];return (d&mm).sum()/((d|mm).sum()+1)
        lo=s['id'] in('d07','d08')
        if lo:fr=[.9,0,-.6]
        best=test(fr);st=[.12,.08,.08] if not lo else [.2,.2,.2]
        skip=s['id'][0]=='P' or s['id'][:2] in('pu','fl','ha','si','gu','up')
        while max(st)>.004 and not skip:
            up=False
            for q in range(3):
                for sg in(-1,1):
                    f2=list(fr);f2[q]=f2[q]*(1+sg*st[q]) if q==0 else f2[q]+sg*st[q];t=test(f2)
                    if t>best+1e-4:best=t;fr=f2;up=True
            if not up:st=[x/2 for x in st]
        fr=[round(float(x),3) for x in fr];s['fr']=fr;s['iou']=round(float(best),2)
        o=Image.open(f"scenes/{WHO}/{s['id']}.webp").convert('RGB');d=shot(s,0,fr).resize(o.size);mx=Image.blend(o,d,.5);r=Image.new('RGB',(o.width*3,o.height));[r.paste(q,(i*o.width,0)) for i,q in enumerate((o,d,mx))];r.thumbnail((480,250));T.append((s['id']+' '+str(s['iou']),r))
    q=Image.new('RGB',(4*490,-(-len(T)//4)*255),'white');d=ImageDraw.Draw(q)
    for i,(t,r) in enumerate(T):q.paste(r,(i%4*490,i//4*255+12));d.text((i%4*490,i//4*255),t,fill='red')
    H=q.height//2//255*255+255
    q.crop((0,0,1960,H)).save('/tmp/f1.png');q.crop((0,H,1960,q.height)).save('/tmp/f2.png')
json.dump(S,open(f'scenes_fit_{WHO}.json','w'),ensure_ascii=False);print({s['id']:s['iou'] for s in S})
