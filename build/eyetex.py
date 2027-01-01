"""눈 그림 만들기 — 캐릭터의 원래 얼굴 그림에서 한쪽 눈을 잘라, 피부색과 같은 곳은 투명하게, 흰자·눈동자·속눈썹·쌍꺼풀 선은 남긴 그림으로 만든다.
python3 build/eyetex.py  → tex/haru_eye.png. 눈꺼풀 선의 점은 그림에서 직접 읽은 값(픽셀)이며 quadhead.py가 같은 값을 쓴다."""
import numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
from scipy.interpolate import PchipInterpolator as I
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
EYE=dict(haru=dict(src='face_haru.webp',box=(572,412,700,536),c=(629.7,477.6),k=.0326,cm=(3.95,144.75),skin=((690,702),(500,520)),
    up=[(582.7,480),(593.3,453.3),(610,440),(630,435.3),(650,436.7),(666.7,451.7),(676.7,491.7)],
    lo=[(582.7,480),(586.7,496.7),(596.7,511.7),(620,520),(646.7,516.7),(666.7,506.7),(676.7,491.7)]),
  moa=dict(src='face_moa.webp',box=(502,398,662,530),c=(585,473),k=.0291,cm=(3.95,144.8),skin=((480,500),(480,500)),near=20,
    up=[(522,468),(530,445),(548,430),(580,424),(612,430),(636,446),(648,470)],lo=[(522,468),(528,492),(545,512),(580,522),(612,516),(634,500),(648,470)]),
  sia=dict(src='face_sia.webp',box=(500,384,632,490),c=(572,440),k=.032,cm=(3.95,144.8),skin=((500,515),(455,475)),near=15,
    up=[(521,432),(530,414),(548,404),(575,400),(600,404),(616,416),(623,434)],lo=[(521,432),(526,452),(540,470),(570,480),(598,478),(615,462),(623,434)]),
  teacher=dict(src='face_teacher.webp',box=(498,352,632,424),c=(556,391),k=.033,cm=(3.4,145.6),skin=((500,512),(414,423)),near=14,
    up=[(517,402),(527,385),(543,374),(562,369),(582,371),(598,378),(608,389)],lo=[(517,402),(530,410),(546,414),(562,415),(580,413),(596,405),(608,389)]))
def outline(E,n=60):
    """눈꺼풀 선을 촘촘한 닫힌 선으로(픽셀). 위는 안쪽→바깥, 아래는 바깥→안쪽"""
    def dense(P):
        P=np.array(P,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return I(t,P)(np.linspace(0,t[-1],n))
    return np.vstack([dense(E['up']),dense(E['lo'])[::-1][1:-1]])
def make(who='haru',scale=5):
    E=EYE[who];x0,y0,x1,y1=E['box'];im=Image.open(os.path.join(ROOT,E['src'])).convert('RGB').crop(E['box'])
    W,H=im.size;big=im.resize((W*scale,H*scale),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=3,percent=90,threshold=2))
    poly=[((x-x0)*scale,(y-y0)*scale) for x,y in outline(E)];m=Image.new('L',big.size,0);ImageDraw.Draw(m).polygon(poly,fill=255)
    near=np.asarray(m.filter(ImageFilter.MaxFilter(2*E.get('near',23)*scale+1)).filter(ImageFilter.GaussianBlur(3*scale)),float)/255   # 눈 둘레 23픽셀까지만(머리카락 선을 뺀다)
    a=np.asarray(big,float);sx,sy=E['skin'];skin=np.median(a[(sy[0]-y0)*scale:(sy[1]-y0)*scale,(sx[0]-x0)*scale:(sx[1]-x0)*scale].reshape(-1,3),axis=0)
    d=np.linalg.norm(a-skin,axis=2);alpha=np.clip((d-22)/30,0,1)*np.clip(near*1.5,0,1);fx=np.linspace(0,1,a.shape[1]);fy=np.linspace(0,1,a.shape[0])[:,None];alpha=alpha*np.clip((1-fx)[None,:]/(.07+.22*np.clip((fy-.5)/.2,0,1)),0,1)*np.clip(fx/.03,0,1)[None,:]   # 그림 가장자리는 서서히 지운다(오른쪽 아래의 얼굴 윤곽선은 더 넓게)
    out=np.dstack([a,alpha*255]).astype(np.uint8)   # 피부색과 다른 곳만 남긴다
    os.makedirs(os.path.join(ROOT,'tex'),exist_ok=True);p=os.path.join(ROOT,'tex',who+'_eye.png');Image.fromarray(out,'RGBA').save(p,optimize=True)
    k=E['k'];cx,cy=E['cm'];rect=(cx+(x0-E['c'][0])*k,cy-(y1-E['c'][1])*k,cx+(x1-E['c'][0])*k,cy-(y0-E['c'][1])*k)
    print(p,out.shape,os.path.getsize(p)//1024,'KB','그림이 덮는 범위(cm) x0,y0,x1,y1 =',[round(v,3) for v in rect]);return rect
if __name__=='__main__':
    import sys
    for w in (sys.argv[1:] or list(EYE)):make(w)
