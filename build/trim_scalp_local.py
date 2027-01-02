"""로컬 옆모습 묶음에서 머리카락 밖으로 비치는 맨머리를 지운다.
머리 얹은 그림(H00_full)에서 바탕(흰색)인 자리인데 밑그림·표정 그림에는 살이 있는 곳 = 머리카락 쓴 모습의 윤곽 밖으로 나온 맨머리. 머리 위쪽 45%에서만 지운다(옆얼굴의 코·턱은 건드리지 않는다).
  python3 -I build/trim_scalp_local.py <틀 맞춘 원본 폴더(loc1)> <파츠 폴더> <묶음 이름>"""
import sys,glob,os,json,numpy as np
from PIL import Image
from scipy import ndimage as ND
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut_selfie import load,fg
src,odir,s=sys.argv[1:4];d=f'{odir}/{s}';M=json.load(open(f'{d}/meta.json',encoding='utf-8'))
fF=ND.binary_dilation(fg(load(f'{src}/{s}/sf_{s}_H00_full.png')),iterations=2);n=0
for p in [f'{d}/B.webp']+sorted(glob.glob(f'{d}/E??.webp')):
    im=Image.open(p).convert('RGBA');A=np.array(im);bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im)
    cut=fg(np.array(bg.convert('RGB')))&~fF;cut[M['top']+int(0.45*(M['neck']-M['top'])):]=False;cut=ND.binary_dilation(cut,iterations=2)&~ND.binary_erosion(fF,iterations=3)
    if p.endswith('B.webp'):n=int(cut.sum())
    if cut.sum()>0:A[cut,3]=0;Image.fromarray(A).save(p,quality=92,method=6)  # 지운 자리는 투명하게
M['scalp_trim']=n;json.dump(M,open(f'{d}/meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(s,'trimmed px',n)
