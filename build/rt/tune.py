"""공용 kgx.js를 이 페이지에 맞춘다: 흰 바탕 글자색, 이 페이지에 맞는 안내 문장, 캐릭터 얼굴"""
import re
s=open('/tmp/rt_kgx.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=n,a;s=s.replace(a,b)
r('조수(하루)','캐릭터1(하루)');r('color:#d7d4e6','color:var(--text,#26283e)');r('background:#101119','background:#fff')
r("'rgba(236,234,243,.55)':'rgba(157,155,184,.22)'","'rgba(39,55,111,.6)':'rgba(93,97,120,.3)'");r("c.fillStyle='#9d9bb8'","c.fillStyle='#5d6178'");r("strokeStyle='#eceaf3'","strokeStyle='#27376f'");r("'#fff':'#d7d4e6'","'#16212b':'#3b3f58'");r("'rgba(241,182,70,.9)'","'#8a5a00'")
r('가중치, overfitting, 케니언, 냄새 기억 노트 …','카메라, 접점, 깊이, GLB …');s=re.sub(r'<div><b>\'\+\(count\.BioAnalogue\|\|0\)\+\'</b><span>생물 대응</span></div>','',s)
r('<h3>개념정리 경로 — 먼저 알아야 할 것과 한계의 사슬</h3><div class="path ladder">','<div class="path ladder" hidden style="display:none">')
s=re.sub(r'<p class="note">claude\.ai 화면에서.*?</p>','',s,1)
r("var asrc=asstSrc();","var asrc=window.SCN&&SCN.face_haru||'face_haru.webp';");r("r.title+'. '+(r['container-title']||'')","r.title+'.'+(r['container-title']?' '+r['container-title']:'')")
i=s.index("(r.page?', '+r.page:'')+'.'+");s=s[:i]+"(r.page?', '+r.page:'')+(r['container-title']?'.':'')+"+s[i+len("(r.page?', '+r.page:'')+'.'+"):]
r("k+' 미확인 (공란으로 둠)'","({author:'글쓴이',year:'연도',container:'실린 곳',pages:'쪽수',doi:'DOI',title:'제목'})[k]+' 미확인 (공란으로 둠)'")
r("esc(bad.join(', '))","esc(bad.map(function(k){return ({author:'글쓴이',year:'연도',container:'실린 곳',pages:'쪽수',doi:'DOI',title:'제목'})[k]||k}).join(', '))")
r(".kgx .todo li{",".kgx .todo{max-height:220px;overflow:auto;border:1px solid var(--rule,#d5dbe2);border-radius:8px;padding:8px 8px 8px 28px}.kgx .todo li{")
r(".slice(0,60)",".slice(0,W0<520?14:32)");r("var center=sel||","var W0=cv.clientWidth||600;var center=sel||")
open('/home/claude/eng/rt/kgx.js','w').write(s)
t=open('/tmp/rt_retrofit.py').read();a='이 페이지에 나온 개념, 방법, 생물 대응, 주장, 열린 질문을 한곳에 모았다. 검색하고, 항목을 눌러 이웃 관계를 보고, "설명 보러 가기"로 본문에 돌아간다.';assert a in t
t=t.replace(a,'이 페이지에 나온 낱말과 방법, 한계, 아직 확인하지 못한 질문을 한곳에 모았습니다. 찾아서 누르면 이어진 항목이 보이고, 설명이 있는 자리로 돌아갈 수 있습니다.')
open('/home/claude/eng/rt/retrofit.py','w').write(t)
