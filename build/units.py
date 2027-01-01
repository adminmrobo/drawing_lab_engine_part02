import re,json,sys
H=re.compile('[가-힣]')
JS=['ui.js','cast.js','links.js','faces.js','save.js','poses.js','viewer.js']
LIT=re.compile(r"/\*.*?\*/|//[^\n]*|'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"|`(?:[^`\\]|\\.)*`",re.S)
def js(f):
    return [m[0][1:-1] for m in LIT.finditer(open(f).read()) if m[0][0] in '\'"`' and H.search(m[0])]
def html(s):
    s=re.sub(r'<!-- lab-kg:(\w+) -->.*?<!-- /lab-kg:\1 -->','',s,flags=re.S);s=re.sub(r'<(script|style)\b.*?</\1>','',s,flags=re.S);s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    o=[]
    for m in re.finditer(r'(?:alt|title|aria-label|content|placeholder)="([^"]*[가-힣][^"]*)"',s):o.append(m[1])
    INL=r'</?(?:b|a|i|em|strong|span|code|small|br|kbd)\b[^>]*>'
    t=re.sub(INL,lambda m:m[0].replace('<','\x01').replace('>','\x02'),s)
    for x in re.split(r'<[^>]+>',t):
        x=x.strip().replace('\x01','<').replace('\x02','>')
        if H.search(x):o.append(x)
    return o
if __name__=='__main__':
    A={}
    for f in JS:
        k=js(f);A[f]=list(dict.fromkeys(k))
    for f in('index.html','collection.html'):A[f]=list(dict.fromkeys(html(open(f).read())))
    seen=set()
    for f in A:
        n=[x for x in A[f] if x not in seen];seen|=set(n);print(f,len(A[f]),len(n),sum(map(len,n)));A[f]=n
    json.dump(A,open('/tmp/units.json','w'),ensure_ascii=False,indent=0);print(len(seen),sum(map(len,seen)))
