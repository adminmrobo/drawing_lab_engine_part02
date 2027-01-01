"""이미 묶어 둔 인형 파일(<이름>_doll.js)에서 머리만 사각형 면 머리로 바꿔 다시 묶는다(몸과 옷은 그대로).
python3 build/rehead.py moa sia   — 눈 그림 값은 eyetex.EYE에 있어야 한다."""
import numpy as np,base64,json,zlib,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,HERE)
def load(who):
    s=open(os.path.join(ROOT,who+'_doll.js'),encoding='utf-8').read();J=json.loads(s[s.index('=',s.index('DOLLS.'))+1:s.rindex(';')]);raw=zlib.decompress(base64.b64decode(J['z']));M={}
    for k,(o,nv,ni) in J['h'].items():
        p=np.cumsum(np.frombuffer(raw,'<i2',3*nv,o).reshape(3,nv).T.astype(np.int64),axis=0);q=o+6*nv;nw=np.frombuffer(raw,'i1',4*nv,q).reshape(4,nv).T;q+=4*nv;q+=q%2
        M[k]=(p,nw,np.cumsum(np.frombuffer(raw,'<i2',ni,q).astype(np.int64)))
    return M
def save(who,M):
    head={};out=b''
    for k,(p,nw,idx) in M.items():
        assert len(p)<65536,k;b=np.diff(p,axis=0,prepend=0).T.astype('<i2').tobytes()+nw.T.astype('i1').tobytes();b+=b'\0'*(len(b)%2)+np.diff(idx,prepend=0).astype('<i2').tobytes();head[k]=[len(out),len(p),len(idx)];out+=b+b'\0'*(-len(b)%4)
    open(os.path.join(ROOT,who+'_doll.js'),'w').write('window.DOLLS=window.DOLLS||{};DOLLS.'+who+'='+json.dumps({'h':head,'z':base64.b64encode(zlib.compress(out,9)).decode()})+';');print(who,len(out)//1024,'→',os.path.getsize(os.path.join(ROOT,who+'_doll.js'))//1024,'KB')
if __name__=='__main__':
    import quadhead,eyetex
    for who in sys.argv[1:]:
        M=load(who);quadhead.FACE.update(quadhead.FACES.get(who,quadhead.FACES['haru']));v,n,t,w,_=quadhead.build(tr=eyetex.EYE[who]);M['head']=((v*150).round().astype(np.int64),np.c_[(n*127).round(),(w*127).round()].astype(np.int64),t.reshape(-1).astype(np.int64));save(who,M)
