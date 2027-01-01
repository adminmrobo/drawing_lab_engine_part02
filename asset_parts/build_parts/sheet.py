import json
from PIL import Image,ImageDraw,ImageFont
import glob
fp=[f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f and f.endswith(('ttc','otf'))] or [f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'anum' in f]
F=lambda s:ImageFont.truetype(fp[0],s,index=1 if fp[0].endswith('ttc') else 0);O='/home/claude/out/asset_parts/'
OFF={'hair_front':(0,-150),'hair_ahoge':(0,-165),'face':(0,20),'eye':(150,-60),'neck':(0,40),'hair_bun':(95,-110),'hair_side':(175,40),'hair_back':(0,0),'tee':(0,80),'shorts':(0,130),'upperarm':(70,110),'forearm':(95,140),'hand':(115,170),'thigh':(22,175),'shin':(22,215),'foot':(22,250),'ribbon':(70,-20),'earring':(60,30),'ear':(70,0),'headband':(-150,-130),'pencil':(95,-80)}
for m in json.load(open('/tmp/all.json')):
    n=m['key'];W=Image.new('RGB',(2400,1500),'white');d=ImageDraw.Draw(W);d.text((40,26),m['character']+' · asset part 구성',font=F(40),fill='#222')
    for x,t in((60,'2D 앞 파츠'),(700,'2D 뒤 파츠'),(1340,'3D 파츠(분해)'),(2080,'3D 조립')):d.text((x,96),t,font=F(26),fill='#555')
    for view,x0 in(('front',330),('back',970)):
        P=m['parts'];cx=(186 if n=='haru' else 171) if view=='front' else 250
        for k in sorted(P,key=lambda k:(k!='hair_back' , k.startswith('eye'))):
            e=P[k]
            if 'image_'+view not in e:continue
            b=e['bbox_'+view];im=Image.open(O+n+'/'+e['image_'+view]);base=k[:-2] if k[-2:]in('_L','_R') else k;dx,dy=OFF[base];s=1 if k.endswith('_L') else -1
            if view=='back':s=-s
            if k=='hair_back' and view=='front':dx,dy=(0,0);im=im.resize((im.width//2,im.height//2));W.paste(im,(x0-300,230),im);continue
            if k=='hair_back':dy=-70
            if view=='back' and k=='headband':dy=-90
            if view=='back' and k=='tee':dy=130 if n!='teacher' else 80
            if k.startswith('eye'):im=im.resize((im.width*2,im.height*2),3)
            W.paste(im,(x0+b[0]-cx+dx*s,230+b[1]+dy),im)
    x=Image.open(f'/tmp/r_{n}_x.png').convert('RGB').resize((1020,1190));W.paste(x.crop((130,0,900,1190)),(1290,180))
    for j,v in enumerate('fb'):W.paste(Image.open(f'/tmp/r_{n}_{v}.png').convert('RGB').resize((345,621)),(2040,160+j*650))
    d.text((1340,1440),f"파츠 {len(m['parts'])}개 · 삼각형 {sum(e.get('triangles',0) for e in m['parts'].values()):,}개 · 왼쪽(L)·오른쪽(R)은 캐릭터 기준",font=F(24),fill='#555');W.save(O+n+'/sheet.png',optimize=True)
