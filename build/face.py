import json
from PIL import Image
import os
X='/home/claude/ext_ab/fruitfly-lab-expressions/images/haru/'
os.makedirs('faces',exist_ok=True)
# 값: ol·or 왼눈·오른눈 뜬 정도, ar 감은 눈의 휨, ir 눈동자 크기, gx·gy 시선, bt 눈썹 기울기(+ 화남), bh 높이, ba 좌우 차이, mo 입 벌림, mw 폭, mc 꼬리, mx 치우침, wv 떨림, bl 홍조, te 눈물, sh 그늘, sp 반짝, sq 꼭 감음, ll 아래 눈꺼풀 / 고개 ht 돌리기 hn 숙이기 hr 갸웃
E=[
('E01','joy','기쁨','a bright joyful smile with eyes closed in happy upward arcs, mouth open wide, light blush',dict(ol=0,o_r=0,ar=1,bh=.35,mo=.75,mw=1.25,mc=.9,bl=.6,hr=8),'drawing_lab_17/01_joy.html#s1','17편 기쁨'),
('E02','sadness','슬픔','quiet sadness, inner eyebrow ends raised, half-lidded eyes looking down with tears welling, small closed mouth turned down',dict(ol=.68,o_r=.68,gy=-.45,bt=-.85,bh=.1,mw=.75,mc=-.8,te=.4,hn=8),'drawing_lab_17/04_sad.html#s1','17편 슬픔'),
('E03','anger','분노','serious anger, eyebrows angled sharply down toward the nose, narrowed eyes staring ahead, mouth pressed tight',dict(ol=.72,o_r=.72,bt=1,bh=-.55,mw=.8,mc=-.7,ir=.92,hn=5),'drawing_lab_17/03_anger.html#s1','17편 분노'),
('E04','surprise','놀람','surprise, eyebrows raised high, eyes wide open with small pupils, small round open mouth',dict(ol=1.3,o_r=1.3,ir=.72,bh=.9,mo=.62,mw=.62,mc=0,hn=-4),'drawing_lab_17/02_surprise.html#s1','17편 놀람'),
('E05','fear','두려움','fear, eyebrows raised and drawn together, wide trembling eyes glancing sideways, tense parted lips, pale shaded forehead',dict(ol=1.25,o_r=1.25,ir=.6,gx=-.55,bt=-.7,bh=.6,mo=.35,mw=1,mc=-.6,wv=.6,sh=.8,te=.25,hn=4),'drawing_lab_17/06_fear.html#s1','17편 두려움'),
('E06','disgust','혐오','mild disgust, scrunched uneven eyebrows, narrowed eyes looking away, one corner of the mouth pulled down',dict(ol=.55,o_r=.62,gx=-.6,bt=.65,bh=-.3,ba=.35,mo=.28,mw=.95,mc=-.8,mx=-.25,ht=-14),'drawing_lab_17/05_dislike.html#s3','17편 싫음'),
('E07','explaining','설명','a calm explaining face, clear eyes looking at the viewer, mouth slightly open mid-speech with a gentle smile',dict(ba=.2,bh=.2,mo=.5,mw=.95,mc=.7,bl=.3),'drawing_lab_17/01_joy.html#s2','17편 미소와 웃음'),
('E08','guiding','안내','a friendly guiding face, softly raised eyebrows, warm eyes, closed-mouth smile',dict(ol=.95,o_r=.95,ll=.3,bh=.3,mw=1.1,mc=.95,bl=.35,hr=8),'drawing_lab_17/01_joy.html#s2','17편 미소와 웃음'),
('E09','thinking','생각','a thoughtful face, one eyebrow higher than the other, eyes looking up to the side, small mouth pushed to one side',dict(ol=.95,o_r=.95,gx=.55,gy=.6,ba=.45,bt=-.25,mw=.6,mc=-.4,mx=.3,hr=-8),'drawing_lab_06/03_trust.html','6편 믿음·기대·자신감'),
('E10','confirming','확인(윙크)','a confident smile with a playful wink of her right eye',dict(o_r=0,ar=.9,ll=.2,bh=.25,mw=1.05,mc=1,mx=.1,bl=.4,hr=5),'drawing_lab_06/02_love.html','6편 애정과 소통'),
('E11','apologizing','사과','a sincere apologetic face, worried slanted eyebrows, lowered eyes, small mouth with downturned corners',dict(ol=.72,o_r=.72,gy=-.35,bt=-.9,bh=.1,mw=.65,mc=-.7,hn=13),'drawing_lab_17/04_sad.html#s2','17편 풀죽음'),
('E12','cheering','응원','a determined face, firm eyebrows, focused eyes looking straight ahead, firmly closed mouth with a slight smile',dict(ol=.92,o_r=.92,bt=.75,bh=-.3,mw=.95,mc=.5),'drawing_lab_06/03_trust.html','6편 믿음·기대·자신감'),
('E13','neutral','기본','a calm neutral face, relaxed eyebrows, open eyes looking at the viewer, closed mouth with a very faint smile',dict(),'drawing_lab_15/06_expression.html#s1','15편 표정의 기준점'),
('E14','sheepish','머쓱함','a sheepish embarrassed smile, worried eyebrows, eyes glancing away, awkward open grin, noticeable blush',dict(gx=.6,bt=-.55,bh=.25,mo=.3,mw=1.05,mc=.35,wv=.35,bl=.9,ht=8),'drawing_lab_06/02_love.html','6편 애정과 소통'),
('E15','flustered','당황','a flustered face, raised wavering eyebrows, wide shaky eyes, wavy open mouth, face flushed red',dict(ol=1.25,o_r=1.25,ir=.6,gx=.25,bt=-.6,bh=.6,mo=.35,mw=1,mc=-.3,wv=1,bl=1),'drawing_lab_17/02_surprise.html#s2','17편 동요'),
('E16','proud','뿌듯함','a smug proud face, half-lidded knowing eyes, closed-mouth satisfied smirk, chin slightly lifted',dict(ol=.5,o_r=.5,ll=.25,bh=.35,ba=.15,mw=1,mc=1,mx=.15,bl=.4,hn=-7,hr=4),'drawing_lab_06/03_trust.html','6편 믿음·기대·자신감'),
('E17','sleepy','졸림','a sleepy face, relaxed low eyebrows, heavy half-closed eyes, small open mouth',dict(ol=.26,o_r=.26,ar=-.8,gy=-.3,bh=-.1,bt=-.25,mo=.32,mw=.55,mc=0,hr=9,hn=5),'drawing_lab_06/05_body.html','6편 몸과 환경'),
('E18','sulking','삐짐','a cute sulk, lowered inner eyebrows, narrowed eyes glancing sideways, small pouting mouth, blushing cheeks',dict(ol=.72,o_r=.72,gx=.65,bt=.75,bh=-.35,mw=.5,mc=-.9,bl=.7,ht=-12),'drawing_lab_17/03_anger.html#s2','17편 짜증'),
('E19','sparkle_eyes','반짝눈','comic sparkling eyes with big four-pointed star highlights, eyebrows raised high, mouth wide open in a delighted smile, rosy cheeks',dict(ol=1.2,o_r=1.2,ir=1.12,sp=1,bh=.8,mo=.8,mw=1.15,mc=.9,bl=.8),'drawing_lab_06/03_trust.html','6편 믿음·기대·자신감'),
('E20','sweat_drop','식은땀','a comic awkward face, droopy eyebrows, small blank white eyes, flat awkward mouth',dict(ol=.8,o_r=.8,ir=.36,bt=-.6,bh=.1,mw=.75,mc=-.35,sh=.35),'drawing_lab_06/04_unease.html','6편 흔들리는 마음'),
('E21','waterfall_tears','울먹','comic crying, strongly slanted eyebrows, eyes squeezed shut, wide open crying mouth, thick streams of tears from both eyes',dict(sq=1,bt=-1,bh=.3,mo=.75,mw=1.05,mc=-.7,wv=.4,te=1,bl=.4,hn=-3),'drawing_lab_17/04_sad.html#s3','17편 울음'),
('E22','puffed_angry','뿔남','comic cute anger, V-shaped eyebrows, eyes squeezed shut as > <, small tight mouth, red blush',dict(sq=1,bt=1,bh=-.1,mw=.75,mc=-.2,wv=.5,bl=.9),'drawing_lab_17/03_anger.html#s1','17편 분노'),
('E23','blank_dot_eyes','멍','a comic blank face, eyes reduced to tiny dots, flat eyebrows, tiny flat mouth',dict(dt=1,bt=-.2,bh=.1,mw=.6,mc=0),'drawing_lab_06/04_unease.html','6편 흔들리는 마음'),
('E24','shock','충격','comic shock, eyebrows shot up, round white eyes with tiny pupils, wide trembling open mouth, upper face shaded blue',dict(ol=1.4,o_r=1.4,ir=.24,bt=-.45,bh=1,mo=.6,mw=1.15,mc=-.6,wv=.7,sh=1),'drawing_lab_17/02_surprise.html#s3','17편 쇼크')]

# 모아의 그림에서 하루와 다르게 나온 표정
MOA={'E01':('a gentle joyful smile with eyes closed in happy upward arcs, mouth closed, light blush',dict(ol=0,o_r=0,ar=1,bh=.2,mw=1.05,mc=.9,bl=.7)),
 'E07':(None,dict(ba=.15,bh=.2,mo=.45,mw=1,mc=.75,bl=.45)),'E10':(None,dict(o_r=0,ar=.9,bh=.2,mw=1.05,mc=.9,bl=.5)),
 'E14':(None,dict(gx=.55,bt=-.5,bh=.2,mo=.3,mw=1.05,mc=.8,bl=.9,hr=4)),
 'E16':('a proud, satisfied face with eyes closed in soft upward arcs, closed-mouth smile, light blush',dict(ol=0,o_r=0,ar=.9,bh=.3,mw=1,mc=.95,bl=.6)),
 'E18':(None,dict(ol=.8,o_r=.8,gx=-.65,bt=.5,bh=-.2,mw=.5,mc=-.7,wv=.4,bl=.7)),
 'E23':(None,dict(dt=1,bt=0,bh=.1,mw=.8,mc=.1))}
SIA={'E09':(None,dict(gx=.6,gy=.45,ba=.4,bt=-.2,mw=.6,mc=.1,mx=.2,hr=6)),'E10':('a warm open smile with a playful wink of her right eye',dict(o_r=0,ar=.9,ll=.15,bh=.2,mo=.35,mw=1,mc=.9,bl=.5)),
 'E06':(None,dict(ol=.7,o_r=.7,gx=.65,bt=.7,bh=-.3,mo=.25,mw=.8,mc=-.8,ht=22)),'E16':('a proud calm face, warm eyes looking at the viewer, closed-mouth satisfied smile, head slightly turned',dict(ol=.9,o_r=.9,ll=.2,bh=.2,mw=1.05,mc=1,bl=.5,hr=-6)),
 'E18':(None,dict(ol=.8,o_r=.8,gx=.7,bt=.6,bh=-.2,mw=.45,mc=-.6,wv=.4,bl=.5,ht=-22)),'E20':('a comic awkward face, half-lidded blank eyes with square dark irises, flat mouth',dict(ol=.55,o_r=.55,bt=-.3,bh=.1,mw=.6,mc=-.2)),
 'E17':(None,dict(ol=.22,o_r=.22,ar=-.8,bt=-.25,mo=.55,mw=.65,mc=0,te=.3,bl=.4,hr=6,hn=4))}
TEA={'E07':(None,dict(ol=.9,o_r=.9,bh=.15,mo=.35,mw=.85,mc=.6)),'E08':(None,dict(ol=.85,o_r=.85,ll=.2,bh=.1,mw=1,mc=.85,bl=.15)),
 'E09':(None,dict(ol=.9,o_r=.9,gx=-.6,gy=.45,ba=.35,bt=-.3,mw=.5,mc=-.6)),'E10':('a confident smile with a playful wink of her left eye',dict(ol=0,ar=.9,ll=.1,bh=.1,mw=1,mc=.9,bl=.25,hr=4)),
 'E13':('a calm neutral face, relaxed eyebrows, narrow mature eyes looking at the viewer, closed straight mouth',dict(mw=.85,mc=.1)),
 'E14':(None,dict(ol=.8,o_r=.8,gx=.6,bt=-.55,bh=.1,mo=.3,mw=1.05,mc=.8,bl=.6,ht=8)),'E16':('a proud calm face, narrow knowing eyes, one corner of the closed mouth lifted in a smirk',dict(ol=.7,o_r=.7,ll=.15,bh=.1,ba=.3,mw=.95,mc=.85,mx=.2,hr=5)),
 'E17':(None,dict(ol=0,o_r=0,ar=-.6,bt=-.5,bh=.1,mo=.6,mw=.6,mc=0,te=.25,hr=6)),'E18':(None,dict(ol=.65,o_r=.65,gx=-.6,bt=.65,bh=-.3,mw=.45,mc=-.5,wv=.3,ht=-14)),
 'E20':('a deadpan awkward face, half-lidded eyes, slightly downturned closed mouth',dict(ol=.5,o_r=.5,bt=-.3,bh=.05,mw=.75,mc=-.4)),'E19':(None,dict(ol=1.15,o_r=1.15,ir=.9,sp=1,bh=.6,mo=.75,mw=1.05,mc=.9,bl=.35)),
 'E21':(None,dict(ol=0,o_r=0,ar=-.6,bt=-1,bh=.2,mo=.8,mw=1.05,mc=-.7,wv=.3,te=1,bl=.3))}
ALL={}
for who,U in(('haru',{}),('moa',MOA),('sia',SIA),('teacher',TEA)):
    D=[];os.makedirs(f'faces/{who}',exist_ok=True)
    for i,s,n,en,v,u,t in E:
        m=Image.open(f'/home/claude/ext_ab/fruitfly-lab-expressions/images/{who}/{i}_{s}.png').convert('RGB')
        if who in('moa','sia'):m=m.crop((0,0,452,452))   # 오른쪽 끝의 옆 그림 조각과 검은 띠를 뺀다
        w=min(m.size);x=(m.width-w)//2;m=m.crop((x,0,x+w,w)).resize((400,400),Image.LANCZOS);m.save(f'faces/{who}/{i}.webp',quality=78,method=6)
        if i in U:en=U[i][0] or en;v=U[i][1]
        v={('or' if k=='o_r' else k):a for k,a in v.items()};D.append(dict(id=i,n=n,en=en,v=v,u=u,t=t))
    ALL[who]=D
# 캐릭터5~7: 그림이 있는 여섯 표정은 원래 도트 그림, 나머지는 xface.py가 인형으로 찍은 그림
for who in('x1','x2','x3'):ALL[who]=[dict(id=i,n=n,en=en.replace('light blush','pink cheeks'),v={('or' if k=='o_r' else k):q for k,q in v.items()},u=u,t=t) for i,s,n,en,v,u,t in E]
open('faces.js','w').write('window.FACES='+json.dumps(ALL,ensure_ascii=False,separators=(',',':'))+';')
