import numpy as np
from body3d import *
B=HARU
for f in('haru.npz','haru_all.npz'):
    Z=dict(np.load(f))
    if f=='haru.npz':
        M={'head':mesh(lambda P:skull(P,B),(-10,131,-11),(10,161,12),.34)};M['foot']=mesh(lambda P:foot(P,B),(-17,-.6,-9),(17,11.5,17),.38);W={}
        for k,l,h in(('hairL',True,.52),('hairS',False,.46)):M[k]=mesh(lambda P:hair_haru(P,B,l),(-20,74 if l else 125,-17),(20,169,14.5),h);W[k]=hair_haru(M[k][0],B,l,True)
    for k,v in M.items():
        for s,a in zip(('_v','_n','_t'),v):Z[k+s]=a
    for k,w in W.items():Z['w_'+k]=w
    np.savez(f,**Z)
print({k:len(v[0]) for k,v in M.items()})
