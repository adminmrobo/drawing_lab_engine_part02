"""묶어 둔 캐릭터1(하루) 인형에서 머리카락 다발만 hair2.py로 다시 만들어 바꾼다(받침 덩어리와 번은 그대로).
python3 build/rehair_haru.py   (받침 부분은 build/orig_haru_hairbase.npz에 남긴다. rehead 다음, reneck 앞뒤 어디든)"""
import numpy as np,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import rehead,hair2
NB=dict(hairL=19908,hairS=None)   # 받침 덩어리 정점 수(다발은 그 뒤에 붙어 있다)
M=rehead.load('haru')
for k,long in(('hairL',True),):
    f=os.path.join(HERE,'orig_haru_%sbase.npz'%k);p,nw,t=M[k]
    if not os.path.exists(f):
        nb=NB[k];t=t.reshape(-1,3);np.savez_compressed(f,p=p[:nb],nw=nw[:nb],t=t[(t<nb).all(1)])
    D=np.load(f);rv,rn,rt,rw=hair2.build(long);nb=len(D['p'])
    M[k]=(np.vstack([D['p'],(rv*150).round().astype(np.int64)]),np.vstack([D['nw'],np.c_[(rn*127).round(),(rw*127).round()].astype(np.int64)]),np.r_[D['t'].reshape(-1),(rt+nb).reshape(-1)]);print(k,'정점',len(M[k][0]))
rehead.save('haru',M)
