import subprocess,time
from playwright.sync_api import sync_playwright
EX={}
for s,k in(('L',1),('R',-1)):
    EX.update({'upperarm_'+s:[.22*k,0,0],'forearm_'+s:[.34*k,-.06,0],'hand_'+s:[.44*k,-.14,0],'thigh_'+s:[.10*k,-.36,0],'shin_'+s:[.10*k,-.46,0],'foot_'+s:[.10*k,-.56,0],'eye_'+s:[.05*k,.34,.5],'hair_side_'+s:[.30*k,.50,0],'hair_bun_'+s:[.34*k,.62,0],'earring_'+s:[.16*k,.3,0],'ear_'+s:[.1*k,.32,0],'ribbon_'+s:[.16*k,.34,0]})
EX.update(headband=[0,.84,0],pencil_L=[.22,.5,0]);EX.update(face=[0,.32,0],hair_front=[0,.62,.3],hair_base=[.62,.55,0],hair_back=[-.72,.38,0],hair_ahoge=[0,.72,0],tee=[0,.06,0],torso=[0,.0,0],shorts=[0,-.14,0])
if __name__=='__main__':
    sv=subprocess.Popen(['python3','-m','http.server','8171','--bind','127.0.0.1','-d','/home/claude'],stdout=-3,stderr=-3);time.sleep(1)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1200,'height':1500});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://127.0.0.1:8171/work/view.html');g.wait_for_function('window.ok');g.evaluate('e=>{window.EX=e}',EX)
            for n in('haru','moa','sia','teacher'):
                for nm,a in(('f',(0,0,500,900,[],1.76,.84)),('q',(0,40,500,900,[],1.76,.84)),('b',(0,180,500,900,[],1.76,.84)),('x',(1,0,1200,1400,['torso'],3.05,.93))):
                    g.evaluate('([n,a])=>go(n,...a)',[n,list(a)]);g.locator('#c').screenshot(path=f'/tmp/r_{n}_{nm}.png')
    finally:sv.terminate()
