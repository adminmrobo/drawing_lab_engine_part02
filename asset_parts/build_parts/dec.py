import json,zlib,base64,numpy as np
R='/home/claude/drawing_lab_engine_part02/'
def load(n):
    s=open(f'{R}{n}_doll.js').read();d=json.loads(s[s.index(f'DOLLS.{n}=')+len(f'DOLLS.{n}='):].rstrip(';'))
    raw=zlib.decompress(base64.b64decode(d['z']));o={}
    for k,(f,nv,ni) in d['h'].items():
        p=np.cumsum(np.frombuffer(raw,'<i2',3*nv,f).reshape(3,nv).astype(int),1).T/150
        nw=np.frombuffer(raw,'i1',4*nv,f+6*nv).reshape(4,nv).T
        g=f+10*nv+(10*nv)%2;t=(np.cumsum(np.frombuffer(raw,'<i2',ni,g).astype(int))&65535).reshape(-1,3)
        o[k]=(p,nw[:,3]/127,t)
    return o
