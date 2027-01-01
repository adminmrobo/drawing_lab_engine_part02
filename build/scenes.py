import json,sys,os
from PIL import Image
X='/home/claude/ext_ab/';sys.path.insert(0,X+'d18/build')
import cast,cast2,comp30
S=[];Ym={'teacher':{'P05_high':[-18,28,2,-4],'P05_low':[-14,-16,2.4,0],'P04_low':[0,-24,2,6]},'sia':{'P05_high':[25,30,2,0],'P05_low':[-14,-16,2.4,0]},'moa':{'P05_high':[-18,28,2.2,-4],'P04_high':[-8,33,2,0]}};WHO=sys.argv[1] if len(sys.argv)>1 else 'haru'
def add(id,pose,cam,src,rep,url,shot,why,eng,ar=None):S.append(dict(id=id,pose=pose,cam=cam,src=X+src,rep=rep,url=url,shot=shot,why=why,eng=eng))
C1={'c01':1};XX=WHO[0]=='x';SF=WHO+('_3d' if XX else '')
for c in cast.CAST:add(c['id'],c['pose'],[c['yaw'],c['pitch'],c['dist'],0],f"d18/assets/cast/{c['id']}_{SF}.webp",'18편 1부 겹쳐 보기','drawing_lab_18/cast.html',c['shot'],c['why'],'c' if XX else 'g')
P2C=['','01_camera','02_shape','03_divide','04_lead','05_depth','06_framing','07_group','08_breakdown','09_close_up']
for c in cast2.CAST2:add(c['id'],c['pose'],[c['yaw'],c['pitch'],c['dist'],c.get('roll',0)],f"d18/part2/cast/{c['id']}_{SF}.webp",'18편 2부 겹쳐 보기',f"drawing_lab_18/part2/{P2C[c['ch']]}.html#s{c['st']}",c['shot'],c['why'],'c' if XX else 'g')
T=json.dumps
for id,pose,cam in[('s2_1','ypose',[0,-6,2.6,0]),('s3_2','quiet',[-20,0,4.2,0]),('s4_1','wave',[6,0,3,0]),('s4_4','sit',[-30,12,2.6,0]),('s6_1','quiet',[12,0,3.2,0]),('s8_1','charge',[18,-4,2.8,0]),('s8_2','crossed',[24,0,3,0]),('s8_3','dash',[180,0,3,0])]:
    q=[v for k,v in vars(comp30).items() if isinstance(v,list) and v and isinstance(v[0],dict) and 'see' in v[0]];d=[e for l in q for e in l if e['id']==id][0]
    add(id,pose,cam,f"d18/part2/comp/{id}_{WHO}.webp",f"18편 2부 {id[1]}장",f"drawing_lab_18/part2/{P2C[int(id[1])]}.html#s{id[3]}",d['shot'],d['see'],'c' if XX else 'g')
W={'base':('옆에서 전신','기준이 되는 그림입니다. 자세와 힘의 길이 가장 잘 보입니다.'),'low':('발밑에서 올려다보기','크고 강해 보입니다.'),'high':('머리 위에서 내려다보기','발의 자리와 몸의 비틀림이 보입니다.'),'front':('정면 코앞','보는 사람이 상대가 됩니다.'),'back':('뒤에서 비스듬히','등과 다리가 보이고, 앞에 무엇이 있는지 궁금해집니다.')}
Y={'punch':('full',-90),'flying':('flying',90)};Y=json.load(open('y19.json'));Y.update(Ym.get(WHO,{}))
for a,p in {'haru':(('punch','straight'),('flying','flying')),'moa':(('hammer','hammer'),),'sia':(('sidekick','sidekick'),('guard','xblock')),'teacher':(('upper','uppercut'),)}.get(WHO,()):
    for k,(sh,why) in W.items():add(f"{a}_{k}",p,Y.get(f"{a}_{k}",[0,0,3,0]),f"d19/assets/img/cam_{a}_{k}.webp",'19편 촬영','drawing_lab_19/camera.html',sh,why,'g')
Q={'eye':[0,3,3.6,0],'high':[0,33,2,0],'low':[0,-20,2.4,0]};N={'eye':('눈높이','가장 있는 그대로 보이는 높이입니다.'),'high':('내려다보기','머리가 커지고 다리가 짧아집니다.'),'low':('올려다보기','다리가 길어지고 발이 커집니다.')}
for n,(k,p) in{'P01':('stand','stand'),'P02':('walk','walk'),'P03':('sit','chair'),'P04':('jump','jumpup'),'P05':('lean','leanwall'),'P06':('squat','crouch')}.items() if not XX else ():
    for i,h in enumerate(('eye','high','low')):
        add(f"{n}_{h}",p,Y.get(f"{n}_{h}",Q[h]),f"fruitfly-lab-pose-female-member/images/{WHO}/{n}_{k}__C{i+1}_{h}__A.webp",'포즈 라이브러리','fruitfly-lab-pose-female-member/',*N[h],'q')
os.makedirs(f'scenes/{WHO}',exist_ok=True)
for s in S:
    m=Image.open(s['src']).convert('RGB');s['ar']=round(m.width/m.height,4);m.thumbnail((760,600));m.save(f"scenes/{WHO}/{s['id']}.webp",quality=74,method=6);del s['src']
json.dump(S,open(f'scenes_{WHO}.json','w'),ensure_ascii=False);print(len(S),sum(os.path.getsize(f'scenes/{WHO}/'+f) for f in os.listdir(f'scenes/{WHO}'))//1024)
