"""캐릭터5~7의 표정 그림: 여섯은 원래 도트 그림, 나머지는 인형을 찍은 그림. 얼굴 참고 그림도 만든다"""
from playwright.sync_api import sync_playwright
from PIL import Image
import io,base64,os
O={'E01','E04','E09','E13','E16','E24'}
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={'width':1280,'height':900});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8150/index.html');g.wait_for_timeout(1800);W=Image.new('RGB',(24*120,3*120),'white')
    for j,w in enumerate(('x1','x2','x3')):
        os.makedirs(f'faces/{w}',exist_ok=True);g.evaluate("w=>VIEW.setWho(w)",w);g.wait_for_timeout(1500);g.locator('#tabs [data-v=wear]').click();g.locator('#preset button').first.click()
        def shot(ex,S,sh):
            u=g.evaluate("""([ex,S,sh])=>{const V=VIEW;document.querySelector('#poses [data-v=stand]').click();const x=FACES[V.who].filter(f=>f.id===ex)[0];V.face=Object.assign({},V.F0,x.v);V.fr=null;V.ar=1;V.one=true;V.floor=false;V.cam={yaw:0,pitch:0,dist:1.3,roll:0,shot:sh};V.size=[S,S];redraw();const u=document.getElementById('gl').toDataURL();V.size=null;V.ar=0;V.floor=true;return u}""",[ex,S,sh]);return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
        shot('E13',1000,'bust').save(f'face_{w}.webp',quality=86)
        for i in range(1,25):
            k=f'E{i:02d}'
            m=shot(k,800,'face').resize((400,400),Image.LANCZOS);W.paste(m.resize((120,120)),((i-1)*120,j*120))
            if k in O:
                a=Image.open(f'/home/claude/ext_ab/d18/assets/chars/{w}_{k.lower()}.webp').convert('RGBA').resize((360,360),Image.NEAREST);m=Image.new('RGB',(400,400),'white');m.paste(a,(20,20),a)
            m.save(f'faces/{w}/{k}.webp',quality=80,method=6)
    W=W.crop((0,0,12*120,360)),W.crop((12*120,0,24*120,360));q=Image.new('RGB',(1440,720));q.paste(W[0],(0,0));q.paste(W[1],(0,360));q.save('/tmp/xf.png')
