"""자세 이름과 장면 묶기"""
import json
K=json.load(open('links.json'));C=['drawing_lab_19/camera.html','19편 한 동작, 일곱 대의 카메라']
K['P']['sidekick']=['뻗은 옆차기','a high side kick at full extension: standing on one straight leg, the other leg stretched out horizontally toward the target with the foot flexed, torso leaning slightly back, both fists close to the chest',*C]
K['P']['xblock']=['두 팔로 막기','a braced block: both forearms crossed in front of the face, chin tucked, wide staggered stance, front knee bent and the rear leg pushing',*C]
K['P']['uppercut']=['올려치기','an uppercut: rising from deeply bent knees onto the toes, the left fist driving straight up in front of the face, the right fist pulled back to the hip',*C]
for g in K['G']:
    if g[0]=='격투':
        for k,a in(('sidekick','kick'),('xblock','block'),('uppercut','punchcam')):
            if k not in g[1]:g[1].insert(g[1].index(a)+1,k)
SH={'d07':'knee','d08':'waist'};R={}
for w in('haru','moa','sia','teacher','x1','x2','x3'):
    S=[s for s in json.load(open(f'scenes_fit_{w}.json')) if not s['id'].endswith('_front')]
    for s in S:s['shot0']=SH.get(s['id'],'full');s.pop('iou',None)
    R[w]=S
K['S']=R;json.dump(K,open('links.json','w'),ensure_ascii=False);open('links.js','w').write('window.LINK='+json.dumps(K,ensure_ascii=False,separators=(',',':'))+';');print({w:len(x) for w,x in R.items()},len(K['P']))
