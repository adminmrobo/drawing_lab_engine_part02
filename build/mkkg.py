"""캐릭터 엔진 1부의 지식 색인과 서지 자료(kg/*.json)를 만든다. 정의는 페이지에 적힌 내용만 쓴다"""
import json
PG='drawing_lab_engine_part01';N=[];R=[];T='lab:topic/'
def n(k,i,ko,en,an,lv,df,br='',cov='explained',dom=('art',),conf='high',fam='structure',src=None):
    x={'id':f'lab:{k.lower()}/{i}','type':k,'label':{'ko':ko,'en':en},'page':PG,'anchor':an,'level':lv,'status':'known','confidence':conf,'coverage':cov,'family':fam,'match':[],'domain':list(dom)}
    if df:x['definition']={'ko':df}
    if src:x['source']=[{'ref':src,'loc':''}]
    N.append(x)
    for b in br.split():e(x['id'],'broader',T+b,an)
    return x['id']
def e(s,p,o,an='#top',c='high'):R.append({'s':s,'p':'lab:'+p,'o':o,'anchor':an,'confidence':c})
A=('art','ai')
doll=n('Method','reference-doll','참고용 입체 인형','3D reference doll','#fig',1,'자세와 카메라를 눈으로 정해 그림 AI에 참고 그림으로 건네는 입체 인형','character-sheet simplify-forms',dom=A)
pose=n('Concept','pose-as-bone-angles','뼈로 정하는 자세','Pose set by bones','#t_pose',2,'인형 속의 뼈를 돌리면 둘레의 몸과 옷이 따라가 자세가 된다','gesture')
bone=n('Concept','skeleton-bone','뼈(본)','Bone','#save',2,'인형 속의 움직이는 축','simplify-forms')
cam=n('Concept','camera-placement','카메라 자리','Camera placement','#t_camera',1,'옆 회전, 위아래, 거리로 정하는 보는 자리','perspective')
yaw=n('Concept','yaw','옆 회전(요)','Camera yaw','#yaw',1,'인물 둘레를 옆으로 도는 각도. 왼쪽과 오른쪽은 캐릭터 기준이다','perspective')
pit=n('Concept','camera-pitch','위아래 각도(피치)','Camera pitch','#pitch',1,'내려다보거나 올려다보는 각도','perspective')
dist=n('Concept','camera-distance','카메라 거리','Camera distance','#dist',1,'가까이 설수록 앞에 있는 손발이 커지고, 멀리 서면 크기 차이가 줄어든다','perspective')
roll=n('Concept','camera-roll','카메라 기울기(롤)','Camera roll','#roll',2,'화면을 옆으로 기울이는 각도','perspective')
shot=n('Concept','shot-size','담는 범위','Shot size','#shot',1,'얼굴부터 온몸까지 화면에 담는 넓이','perspective')
struct=n('Method','structure-view','구조 보기','Structure view','#mode',1,'옷과 색을 빼고 몸을 덩어리로 나누어 보는 방식','simplify-forms proportion')
sil=n('Method','silhouette-view','윤곽 보기','Silhouette view','#mode',1,'색과 선을 빼고 바깥 모양만 남겨 보는 방식','character-sheet')
con=n('Concept','cloth-contact','접점','Contact point','#t_wear',1,'옷이 몸에 닿는 곳','clothing-folds',fam='surface')
ease=n('Concept','garment-ease','품','Garment ease','#fit',1,'옷이 몸보다 남는 정도','clothing-folds',fam='surface')
length=n('Concept','garment-length','하의 길이','Garment length','#len',1,'','clothing-folds',cov='mentioned',fam='surface')
expr=n('Method','expression-parameters','하나씩 조절하는 표정','Expression parameters','#fsl',2,'눈, 눈썹, 입을 따로 움직여 표정을 만든다','facial-expression',fam='expression')
inten=n('Method','expression-intensity','표정 세기','Expression intensity','#pw',1,'0%는 기본 얼굴이고, 감정은 그대로 두고 크기만 바꾼다','facial-expression',fam='expression')
mot=n('Concept','motion-clip','동작','Motion clip','#moves',2,'자세가 시간에 따라 이어지는 움직임','gesture')
link=n('Method','original-image-link','원래 그림과 나란히 보기','Side by side with the original image','#orig',1,'같은 자세의 원래 그림을 같은 카메라의 인형 옆에 두고 견준다','character-sheet')
over=n('Method','sheet-overlay','기준 시트와 겹쳐 보기','Overlay on the reference sheet','#ovl',2,'인형 윤곽을 전신 시트 위에 겹쳐 어긋난 곳을 찾는다','proportion character-sheet')
pr=n('Method','color-coded-prompt','색으로 나눈 문장','Colour-coded prompt','#legend',1,'그림 문장을 옷, 자세, 표정, 카메라로 나누어 색으로 표시한다','prompting',dom=A,fam='language')
ref=n('Method','image-plus-text-reference','인형 그림과 문장 함께 주기','Reference image plus text','#p1',1,'인형 그림을 첫 번째, 얼굴 그림을 두 번째 참고로 붙이고 문장을 함께 준다','prompting character-sheet',dom=A,fam='language')
lora=n('Concept','lora','LoRA','LoRA','#p2',2,'그림 모델에 덧붙이는 작은 추가 학습 파일','lora',dom=('ai',),fam='language')
mang=n('Method','multi-angle-lora','다각도 LoRA','Multi-angle LoRA','#p2',3,'완성된 그림 한 장을 넣고 각도 문장만 적어 카메라를 바꾼다','lora',dom=A,fam='language')
cn=n('Method','controlnet','ControlNet','ControlNet','#save',3,'깊이나 선 그림을 받아 그 모양을 따라 그리게 하는 그림 AI의 보조 장치','diffusion',dom=('ai',),fam='generative')
dep=n('Concept','depth-map','깊이 그림','Depth map','#save',2,'카메라에서 가까운 곳은 밝게, 먼 곳은 어둡게 칠한 그림','volume-planes',dom=A)
tex=n('Concept','texture-map','텍스처','Texture','#save',2,'입체의 겉면에 입히는 색 그림','volume-planes')
glb=n('Concept','glb-format','GLB','GLB','#save',2,'모양, 색, 뼈, 동작을 한 파일에 담는 3D 파일','',fam='tools')
obj=n('Concept','obj-format','OBJ','OBJ','#save',2,'멈춘 모양만 담는 3D 파일','',fam='tools')
usd=n('Concept','usdz-format','USDZ','USDZ','#save',2,'모양과 카메라를 담는 3D 파일','',fam='tools')
bvh=n('Concept','bvh-format','BVH','BVH','#save',2,'뼈의 움직임만 담는 파일','',fam='tools')
pas=n('Method','render-passes','합성용 그림 묶음','Render passes','#save',3,'색, 배경 없는 그림, 깊이, 인물 영역, 선 그림을 따로 뽑은 묶음','light-shadow',fam='tools')
vid=n('Method','video-reference','영상 AI에 줄 참고 영상','Reference clip for video AI','#vk',2,'인형이 움직이는 영상으로 동작과 카메라를, 얼굴 그림으로 생김새를 알려 준다','prompting',dom=A,fam='language')
ff=n('Method','first-last-frame','첫 장면과 끝 장면 그림','First and last frames','#vk',2,'','',cov='mentioned',dom=A,fam='tools')
iou=n('Metric','silhouette-overlap','윤곽 겹침','Silhouette overlap','#result',2,'겹친 넓이 ÷ 둘을 합친 넓이. 자세와 방향이 같을수록 커진다','accuracy-metrics',dom=A,fam='evaluation')
lw=n('Limitation','text-only-angle','글로만 전하기 어려운 각도','Angles are hard to convey in text','#top',1,'"살짝 왼쪽에서 올려다본 모습"은 글로만 전하기 어렵다','prompting',dom=A,fam='language')
ls=n('Limitation','long-skirt-tear','긴 치마의 큰 동작','Long skirts in large motions','#kickn',2,'긴 치마로 큰 동작을 하면 치마가 찢어지거나 겹쳐 보일 수 있다','clothing-folds',fam='surface')
lo=n('Limitation','one-image-per-method','한 장씩만 해 본 비교','One image per condition','#result',2,'방법마다 한 장씩 여덟 장만 만들어 다시 하면 숫자가 달라질 수 있다','accuracy-metrics',dom=A,fam='evaluation')
lt=n('Limitation','cel-shading-not-exported','파일에 담기지 않는 외곽선과 그늘','Screen-only outline and shading','#save',2,'만화풍 외곽선과 그늘은 화면에서 그려 파일에는 들어가지 않는다','light-shadow',fam='tools')
sim=n('Simulation','character-engine-viewer','캐릭터 엔진 화면','Character engine viewer','#fig',1,'일곱 인형의 자세, 표정, 카메라, 옷을 직접 바꾸는 화면','',dom=A)
c1=n('Claim','doll-reference-overlap','인형을 함께 준 네 장의 겹침은 83, 88, 84, 85%였다','Overlap with doll reference: 83, 88, 84, 85%','#result',2,'','',dom=A,fam='evaluation',src='ahn2026character')
c2=n('Claim','text-only-overlap','문장만 준 네 장의 겹침은 48, 48, 48, 57%였고 두 장은 좌우가 반대였다','Text only: 48, 48, 48, 57%, two images mirrored','#result',2,'','',dom=A,fam='evaluation',src='ahn2026character')
q1=n('Question','roblox-import-check','로블록스 스튜디오에 넣으면 그대로 움직일까','Does it import cleanly into Roblox Studio?','#save',3,'','',dom=A,conf='low',fam='tools')
q2=n('Question','lora-sentence-check','다각도 LoRA 문장은 원하는 각도를 낼까','Do the multi-angle LoRA sentences give the intended angle?','#p2',3,'','',dom=A,conf='low',fam='language')
W=[('ahn2026character','캐릭터 엔진 1부 — 자세와 표정, 카메라, 옷',2026,'https://adminmrobo.github.io/drawing_lab_engine_part01/','data'),('drawinglab18','구조 먼저 그리기 연구실 18편',0,'https://adminmrobo.github.io/drawing_lab_18/','figure'),('drawinglab19','구조 먼저 그리기 연구실 19편',0,'https://adminmrobo.github.io/drawing_lab_19/','figure'),('drawinglab15','구조 먼저 그리기 연구실 15편: 카메라 앵글 편',0,'https://adminmrobo.github.io/drawing_lab_15/','background'),('wardrobe','옷장 편',0,'https://adminmrobo.github.io/structure_first_drawing_lab_01/','background'),('poselibrary','포즈 프롬프트 라이브러리',0,'https://adminmrobo.github.io/fruitfly-lab-pose-female-member/','figure'),('expressionlibrary','표정 라이브러리',0,'https://adminmrobo.github.io/fruitfly-lab-expressions/','background'),('qwenmultiangle','qwenmultiangle',0,'https://github.com/amrrs/qwenmultiangle','background'),('animebody','anime-body',0,'https://github.com/aigamedev916/anime-body','background')]
F=[];sup={'ahn2026character':[c1,c2]};own={'ahn2026character','drawinglab18','drawinglab19','drawinglab15','wardrobe','poselibrary','expressionlibrary'}
for i,t,y,u,ro in W:
    w=n('Work',i,t,t,'#export',2,'','',cov='mentioned',dom=A,fam='works')
    f={'id':i,'type':'webpage','title':t,'URL':u,'lab':{'work':w,'role':ro,'supports':sup.get(i,[]),'locs':[],'verified':{'title':True,'author':i in own,'year':bool(y),'container':False,'pages':False,'doi':False},'checkedBy':'페이지 바닥글에서 옮김 (외부 대조 안 함)','checkedSource':'page'}}
    if i in own:f['author']=[{'family':'안','given':'상선'}]
    if y:f['issued']={'date-parts':[[y]]}
    F.append(f)
w=lambda i:'lab:work/'+i
for s,p,o,a in [(bone,'prerequisiteOf',pose,'#t_pose'),(pose,'prerequisiteOf',mot,'#moves'),(pose,'partOf',doll,'#t_pose'),(yaw,'partOf',cam,'#yaw'),(pit,'partOf',cam,'#pitch'),(dist,'partOf',cam,'#dist'),(roll,'partOf',cam,'#roll'),(shot,'partOf',cam,'#shot'),(con,'prerequisiteOf',ease,'#t_wear'),(length,'relatedTo',ease,'#len'),(expr,'partOf',doll,'#fsl'),(inten,'relatedTo',expr,'#pw'),(struct,'contrastsWith',sil,'#mode'),(sil,'prerequisiteOf',iou,'#result'),(lw,'addressedBy',ref,'#p1'),(doll,'prerequisiteOf',ref,'#p1'),(pr,'partOf',ref,'#legend'),(cam,'partOf',pr,'#legend'),(ref,'evaluatedBy',iou,'#result'),(c1,'supports',ref,'#result'),(c2,'supports',lw,'#result'),(c1,'assertedIn',w('ahn2026character'),'#result'),(c2,'assertedIn',w('ahn2026character'),'#result'),(iou,'hasLimitation',lo,'#result'),(lora,'prerequisiteOf',mang,'#p2'),(mang,'raises',q2,'#p2'),(mang,'contrastsWith',ref,'#p2'),(mang,'inspiredBy',w('qwenmultiangle'),'#top'),(doll,'inspiredBy',w('animebody'),'#top'),(doll,'hasLimitation',ls,'#kickn'),(doll,'hasLimitation',lt,'#save'),(tex,'partOf',glb,'#save'),(bone,'partOf',glb,'#save'),(mot,'partOf',bvh,'#save'),(tex,'partOf',obj,'#save'),(cam,'partOf',usd,'#save'),(glb,'contrastsWith',obj,'#save'),(glb,'contrastsWith',bvh,'#save'),(glb,'raises',q1,'#save'),(dep,'partOf',pas,'#save'),(dep,'prerequisiteOf',cn,'#save'),(pas,'prerequisiteOf',cn,'#save'),(mot,'prerequisiteOf',vid,'#vk'),(ff,'partOf',vid,'#vk'),(doll,'demonstratedBy',sim,'#fig'),(cam,'demonstratedBy',sim,'#t_camera'),(expr,'demonstratedBy',sim,'#t_face'),(ease,'demonstratedBy',sim,'#t_wear'),(over,'relatedTo',sil,'#ovl'),(link,'explainedIn',w('drawinglab18'),'#orig'),(link,'explainedIn',w('drawinglab19'),'#orig'),(cam,'explainedIn',w('drawinglab15'),'#t_camera'),(con,'explainedIn',w('wardrobe'),'#t_wear'),(pose,'explainedIn',w('poselibrary'),'#t_pose'),(expr,'explainedIn',w('expressionlibrary'),'#t_face')]:e(s,p,o,a)
M={'title':'캐릭터 엔진 1부 — 자세와 표정, 카메라, 옷','number':'1부','series':'캐릭터 엔진','about':[doll,cam,pose,ease,ref,iou],'basedOn':['drawinglab18','drawinglab15','wardrobe'],'educationalLevel':'입문','creator':[{'name':'안상선','role':'author'}],'contributor':[{'name':'AI 보조 제작','role':'assistant'}],'date':'2026-12-31','version':'1.1','language':['ko'],'license':'','url':'https://adminmrobo.github.io/drawing_lab_engine_part01/','registry':'KG_00_registry','learningResourceType':'interactive explainer','seeAlso':'','suggestedCitation':'안상선 (2026). 캐릭터 엔진 1부 — 자세와 표정, 카메라, 옷. 캐릭터 엔진 1부, v1.1.','domain':['art','ai']}
for f,d in(('kg',{'version':'1.0','page':PG,'nodes':N,'edges':R}),('refs',F),('meta',M)):json.dump(d,open(f'kg/{f}.json','w'),ensure_ascii=False,indent=1)
print(len(N),len(R))
