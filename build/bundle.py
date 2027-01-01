import base64,json,re
s=open('index.html').read();E=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
W=('haru','moa','sia','teacher','x1','x2','x3');K=json.load(open('links.json'))
SCN={f"{w}/{s['id']}":E(f"scenes/{w}/{s['id']}.webp") for w in W for s in K['S'][w]};SCN.update({f'{w}/E{i:02d}':E(f'faces/{w}/E{i:02d}.webp') for w in W for i in range(1,25)});import os
SCN.update({f'{p}_{w}':E(f'{p}_{w}.webp') for w in W for p in('face','sheet','sil') if os.path.exists(f'{p}_{w}.webp')})
s=s.replace('src="sheet_haru.webp"','src="'+SCN['sheet_haru']+'"').replace('src="sil_haru.webp"','src="'+SCN['sil_haru']+'"').replace('href="face_haru.webp"','href="'+SCN['face_haru']+'"')
s=re.sub(r'src="(results/[^"]+)"',lambda m:'src="'+E(m[1])+'"',s)
for f in re.findall(r'<script src="([^"]+)"',s):
    t=open(f).read()
    if f=='haru_doll.js':t+=''.join(open(w+'_doll.js').read() for w in W[1:])
    if f=='links.js':t='window.SCN='+json.dumps(SCN)+';'+t
    s=s.replace(f'<script src="{f}"></script>','<script>'+t+'</script>')
s=s.replace('href="collection.html"','href="https://adminmrobo.github.io/drawing_lab_engine_part01/collection.html"')
s=re.sub(r'value="(index\.?\w*\.html)"',r'value="https://adminmrobo.github.io/drawing_lab_engine_part01/\1"',s)
open('/home/claude/out/lab_drawing_doll.html','w').write(s)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for w,h in((390,844),(1280,900)):
        g=b.new_page(viewport={'width':w,'height':h});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/out/lab_drawing_doll.html');g.wait_for_timeout(900);g.screenshot(path=f'/tmp/d{w}.png',full_page=True)
        g.locator('#who [data-v=x2]').click();g.wait_for_timeout(3500);n=0
        for t in('pose','face','wear','camera'):
            g.locator(f'#tabs [data-v={t}]').click()
            for q in g.locator('.lab button:visible:not(#moves button):not(#poses button)').all():
                try:
                    if q.is_visible() and q.is_enabled() and q.get_attribute('data-v') not in('pose','face','wear','camera'):q.click(timeout=1500);n+=1
                except Exception as e:pass
                w2=g.evaluate('document.documentElement.scrollWidth-innerWidth')
                if w2>0:print('넘침',t,q.text_content(),w2)
        bad=g.evaluate("[].filter.call(document.images,i=>i.complete&&!i.naturalWidth&&i.getAttribute('src')).length")
        print(w,er,n,'bad',bad,g.evaluate('JSON.stringify(VIEW.cam)'),g.locator('#p2').text_content(),'|',g.locator('#p3').text_content())
