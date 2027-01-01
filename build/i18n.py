"""한국어 화면에서 여섯 언어판을 만든다. 번역은 tr/*.txt(항목|en|zh|ja|uz|ru|vi). python3 i18n.py"""
import re,json,os,sys,shutil
sys.path.insert(0,'.');from units import LIT,H
LG=['en','zh','ja','uz','ru','vi'];NAME=[('ko','한국어'),('en','English'),('zh','中文'),('ja','日本語'),('uz','Oʻzbekcha'),('ru','Русский'),('vi','Tiếng Việt')];HL={'zh':'zh-CN'}
FONT={'zh':'"PingFang SC","Microsoft YaHei","Noto Sans CJK SC","Noto Sans SC",','ja':'"Hiragino Sans","Yu Gothic UI","Noto Sans CJK JP","Noto Sans JP",'}
SITE='https://adminmrobo.github.io/drawing_lab_engine_part01/'
U=json.load(open('tr/units.json'));D={l:{} for l in LG};BK={l:{} for l in LG}
def rows(f):
    for q in open('tr/'+f):
        q=q.rstrip('\n')
        if q:
            p=q.split('|')
            assert len(p)==7,(f,len(p),q[:90]);yield p
for f in 'abc':
    for p in rows(f+'.txt'):
        for l,x in zip(LG,p[1:]):D[l][U[int(p[0])]]=x
for p in rows('d.txt'):
    for l,x in zip(LG,p[1:]):BK[l][p[0]]=x
T={p[0]:dict(zip(LG,p[1:])) for p in rows('t.txt')}
# "18편 2부 4장 눈길" 꼴의 출처 이름
R=re.compile(r'^(\d+)편(?: (\d+)부)?(?: (\d+)장)?(?: (.*))?$')
def ref(s,l):
    m=R.match(s)
    if not m:return None
    n,p,c,t=m.groups();t=t or ''
    if t.strip() and t not in T:return None
    t=T[t][l] if t.strip() else ''
    a={'en':(f'Lab {n}',f', part {p}',f', ch. {c}',': '),'zh':(f'研究室{n}',f' 第{p}部',f' 第{c}章',' '),'ja':(f'{n}編',f' {p}部',f' {c}章',' '),'uz':(f'{n}-laboratoriya',f', {p}-qism',f', {c}-bob',': '),'ru':(f'Лаб. {n}',f', часть {p}',f', гл. {c}',': '),'vi':(f'Bài {n}',f', phần {p}',f', chương {c}',': ')}[l]
    return a[0]+(a[1] if p else '')+(a[2] if c else '')+(a[3] if t or s.endswith(' ') else '')+t
N={'뒤':0}
for l in LG:
    for s in U:
        if s in D[l]:continue
        x=ref(s,l)
        m=re.match(r'^(캐릭터\d\(.*?\)) (참고로 준 인형|인형 그림과 문장으로 만든 그림|문장만으로 만든 그림)$',s)
        if m:x=D[l][m[1]]+{'참고로 준 인형':{'en':', the doll given as reference','zh':'，作为参考的人偶','ja':'、参考に渡した人形','uz':', namuna qoʻgʻirchoq','ru':', кукла-референс','vi':', búp bê tham khảo'},'인형 그림과 문장으로 만든 그림':{'en':', image made from the doll and text','zh':'，用人偶图和文字生成的图','ja':'、人形の絵と文で作った絵','uz':', qoʻgʻirchoq va matndan yaratilgan rasm','ru':', картинка по кукле и тексту','vi':', tranh tạo từ búp bê và câu'},'문장만으로 만든 그림':{'en':', image made from text only','zh':'，仅用文字生成的图','ja':'、文だけで作った絵','uz':', faqat matndan yaratilgan rasm','ru':', картинка только по тексту','vi':', tranh chỉ tạo từ câu'}}[m[2]][l]
        if x is None:print('번역 없음',l,s)
        else:D[l][s]=x
CL='/home/claude/'
def url(u,l,pre=''):   # 번역판이 있는 강의는 그 언어로
    m=re.match(r'^([\w-]+)/([\w./-]*\.html)?(#.*)?$',u)
    if not m or not re.match(r'(drawing_lab_\d|structure_first|adminmrobo-)',m[1]):return u
    f=(m[2] or 'index.html').replace('.html',f'.{l}.html')
    return f'{m[1]}/{f}{m[3] or ""}' if os.path.exists(f'{CL}{m[1]}/{f}') else u
miss=set()
def js(f,l):
    def r(m):
        x=m[0]
        if x[0] not in '\'"`':return '' if H.search(x) else x
        b=x[1:-1]
        if H.search(b):
            if b not in D[l]:miss.add((f,b[:60]));return x
            return x[0]+D[l][b].replace('\\','\\\\').replace(x[0],'\\'+x[0])+x[0]
        return x[0]+url(b,l)+x[0] if '.html' in b or b.endswith('/') else x
    return LIT.sub(r,open(f).read())
SW="""<!-- i18n --><style>.lang{float:right;margin:0 0 6px 12px;font:15px/1.4 inherit}.lang select{font:inherit;font-size:15px;min-height:40px;padding:4px 8px;border:1px solid #c5cbe0;border-radius:7px;background:#fff;color:inherit}</style><label class="lang"><select aria-label="Language" onchange="location.href=this.value+location.hash">%s</select></label><!-- /i18n -->"""
def head(s,l,base):
    s=re.sub(r'<!-- i18n -->.*?<!-- /i18n -->|<!-- hl -->.*?<!-- /hl -->','',s,flags=re.S)
    fn=lambda k:base+('' if k=='ko' else '.'+k)+'.html'
    s=s.replace('</title>','</title><!-- hl -->'+''.join(f'<link rel="alternate" hreflang="{HL.get(k,k)}" href="{SITE}{fn(k)}">' for k,_ in NAME)+'<!-- /hl -->',1)
    i=s.index('<h1');return s[:i]+SW%''.join(f'<option value="{fn(k)}"{" selected" if k==l else ""}>{n}</option>' for k,n in NAME)+s[i:]
KN={'en':'The knowledge index and ontology package are on the <a href="index.html#kg">Korean page</a>. The translations have not been checked by native speakers yet.','zh':'知识索引与本体资料包在<a href="index.html#kg">韩文页面</a>。译文尚未经母语者校对。','ja':'知識索引とオントロジーのまとめは<a href="index.html#kg">韓国語ページ</a>にあります。翻訳はまだ母語話者の確認を受けていません。','uz':'Bilim indeksi va ontologiya toʻplami <a href="index.html#kg">koreyscha sahifada</a>. Tarjimani hali ona tilida soʻzlovchi tekshirmagan.','ru':'Указатель знаний и пакет онтологии — на <a href="index.html#kg">корейской странице</a>. Перевод ещё не проверен носителем языка.','vi':'Chỉ mục kiến thức và gói ontology nằm ở <a href="index.html#kg">trang tiếng Hàn</a>. Bản dịch chưa được người bản ngữ kiểm tra.'}
def face(s,l):   # 중국어와 일본어는 글꼴을 앞세우고, 글자 사이에서 줄을 바꾸게 한다
    return s.replace('"Pretendard",',FONT[l]+'"Pretendard",').replace('word-break:keep-all','word-break:normal;line-break:strict') if l in FONT else s
def index(l):
    s=open('index.html').read();s=re.sub(r'<!-- lab-kg:(\w+) -->.*?<!-- /lab-kg:\1 -->\n?','',s,flags=re.S)
    s=re.sub(r'<!-- i18n -->.*?<!-- /i18n -->|<!-- hl -->.*?<!-- /hl -->','',s,flags=re.S)
    for k in sorted(U,key=len,reverse=True):
        v=D[l].get(k)
        if v is None:continue
        s=re.sub(r'(>\s*)'+re.escape(k)+r'(\s*<)',lambda m:m[1]+v+m[2],s)
        s=re.sub(r'((?:alt|title|aria-label|content|placeholder)=")'+re.escape(k)+'"',lambda m:m[1]+v.replace('"','&quot;')+'"',s)
    s=re.sub(r'<html lang="ko"',f'<html lang="{HL.get(l,l)}"',s)
    for f in('ui.js','cast.js','links.js','faces.js','save.js','poses.js'):s=s.replace(f'src="{f}"',f'src="l/{l}/{f}"')
    s=face(s.replace('href="collection.html"',f'href="collection.{l}.html"'),l)
    s=re.sub(r'href="https://adminmrobo\.github\.io/([^"]+)"',lambda m:'href="https://adminmrobo.github.io/'+url(m[1],l)+'"',s)
    s=s.replace('</footer>','<p>'+KN[l]+'</p></footer>',1)
    s=re.sub(r'<!--(?! (?:hl|/hl|i18n|/i18n)).*?-->','',s,flags=re.S)
    return head(s,l,'index')
if __name__=='__main__':
    for l in LG:
        os.makedirs('l/'+l,exist_ok=True)
        for f in('ui.js','cast.js','links.js','faces.js','save.js','poses.js'):open(f'l/{l}/{f}','w').write(js(f,l))
        h=index(l);open(f'index.{l}.html','w').write(h)
        x=re.sub(r'<!-- i18n -->.*?<!-- /i18n -->','',h,flags=re.S);k=H.findall(x)
        if k:print(l,'남은 한글',len(k),[x[max(0,m.start()-30):m.start()+40] for m in list(H.finditer(x))[:3]])
    s=open('index.html').read();open('index.html','w').write(head(s,'ko','index'))
    print('빠짐',sorted(miss)[:20])
