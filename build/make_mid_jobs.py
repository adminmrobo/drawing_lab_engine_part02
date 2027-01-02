# 카메라 높이 중간(위 12도 hm, 아래 12도 lm) 묶음 GPT 요청문. 캐릭터마다 높이별 18장. 정면 그림과 위·아래 그림의 가운데를 그리게 한다.
import json,sys,os,shutil,re
whos=sys.argv[2:];outdir=sys.argv[1];os.makedirs(outdir+'/refs',exist_ok=True)
R='/home/claude/work/all4/refs/';G='/home/claude/drawing_lab_engine_part02/docs/view2d_selfie/refs/'
old={}
for l in open('/home/claude/drawing_lab_engine_part02/docs/view2d_selfie/jobs_local_all_angles.jsonl',encoding='utf-8'):
    j=json.loads(l);old[j['key']]=j
Y30="The character is seen by a camera placed about 30 degrees to her side: a mild three-quarter view. Her nose points a little toward the right edge of the image; both eyes are visible and we see her left ear."
STAY30="the same mild three-quarter view turned toward the right edge; it does not turn to face the viewer"
V={'hi':("The camera is placed above her head, raised about 25 degrees, and looks down at her: a high-angle (bird's-eye) view of the face. She is not turned left or right. Draw it with the usual rules for a face seen from above: the top of the head (crown) is visible and the skull looks large; the forehead is tall; the eyebrows sit close to the eyes; the eyes, nose and mouth sit low on the head and get smaller and closer together toward the chin; the face narrows toward a small pointed chin; the eye line, the mouth and the jaw follow curves that bend downward like a smile, wrapping around the round head; the ears sit higher than the eyes, with their tops above the eyebrow line; the chin overlaps the neck so that almost no neck is visible; the shoulders are seen from above, sloping and a little narrower, close under the chin. It must read clearly as a camera looking down, not as a front view with a big forehead.",'the same high-angle view seen from above; it does not tilt up to face the camera','seen from above'),
   'hm':("The camera is placed a little above her eye level, raised about 12 degrees, and looks slightly down at her: a mild high-angle view, the usual view from a webcam on top of a monitor. She is not turned left or right. Draw it as a gentle version of a face seen from above: a little of the top of the head (crown) shows; the forehead is a little taller than in a front view; the eyes, nose and mouth sit a little lower on the head; the face narrows a little toward the chin; the ears sit slightly higher than in a front view, with their tops at about the eyebrow line; the chin comes down close to the collar so the neck looks short, but a short strip of neck is still visible; the shoulders are seen slightly from above. It is clearly milder than a bird's-eye view and clearly not a straight front view.",'the same mild high-angle view seen from slightly above; it does not tilt up to face the camera','seen from slightly above'),
   'lm':("The camera is placed a little below her eye level, lowered about 12 degrees, and looks slightly up at her: a mild low-angle view, the usual view from a laptop camera or a phone on a desk stand. She is not turned left or right; her face points straight toward the viewer, but we look up at her a little. A narrow strip of the underside of the chin and jaw is visible; the top of the head is not visible; the forehead looks a little shorter than in a front view; the ears sit slightly lower than in a front view; the neck is fully visible and looks a little longer, and the shoulders and chest look a little larger. It is clearly milder than a strong view from below and clearly not a straight front view.",'the same mild low-angle view seen from slightly below; it does not tilt down to face the camera','seen from slightly below'),
   'lo':("The camera is placed below her chin, lowered about 25 degrees, and looks up at her: a low-angle view. She is not turned left or right; her face points straight toward the viewer, but we look up at her. The underside of the chin and jaw is visible, the top of the head is hidden, the forehead looks smaller, and the neck, shoulders and chest look larger.",'the same low-angle view seen from below; it does not tilt down to face the camera','seen from below')}
def age(w):return "late twenties" if w=='teacher' else "early twenties"
def conv(w,k,n):
    p=old[f'ang_{w}_y30_{k}']['prompt'].replace('Picture 1','reference image 1').replace('Picture 2','reference image 2')
    p=p.replace(Y30,V[n][0]).replace(STAY30,V[n][1]).replace("with the ear visible","with both ears visible")
    p=re.sub(r"\nThe character is an adult woman in her [a-z]+ twenties with an adult face and adult proportions\.","",p)
    p=p.replace("Background: clean smooth pure white, no shadow, no paper texture, no noise, no grain, nothing else in the image.","Background: plain pure white, no shadow, nothing else in the image.")
    p=p.replace("Copy its viewing angle, its facing direction, its head position and its size in the frame exactly, like tracing over it; redraw it as a clean anime illustration.","Use it for the camera height, the facing direction, the head position and the size in the frame; redraw it as a clean anime illustration, and where the mannequin disagrees with the drawing rules below (ear height, neck), follow the rules.")
    p=p.replace("The head outline, ear, neck and shirt do not move.","The head outline, ears, chin, shoulders and shirt stay at exactly the same pixels as in reference image 1.").replace("The face, neck and shirt do not move.","The face, ears, chin, shoulders and shirt stay at exactly the same pixels as in reference image 1; only hair is added on top.")
    assert '30 degrees' not in p and 'three-quarter' not in p and 'Picture' not in p,(w,k)
    return p+f"\nThe woman is an adult in her {age(w)}.\nNo text, letters, numbers or logos in the image."
def extra(w,n,body):
    return ("Same image as reference image 1: the same bald character, same viewing angle, same head position, same size, same outline, same T-shirt. Exactly one character, drawn once. Not a sheet, not a grid, not several views.\n"+body+
      f"\nThe head stays in {V[n][1]}. Keep the same framing.\nBackground: plain pure white, no shadow, nothing else in the image.\nThe woman is an adult in her {age(w)}.\nNo text, letters, numbers or logos in the image.")
TEHE="Change only the facial expression, drawn as it looks from this angle: a playful \"oops, silly me\" face: one eye closed in a cheerful wink, the other eye open and bright, a small smiling mouth with the tip of the tongue sticking out at one corner, a light blush on the cheeks, eyebrows relaxed and slightly raised. Use only the eyebrows, eyes, mouth, tongue and cheeks; no hands or arms enter the frame. The head outline, ears, chin, shoulders and shirt stay at exactly the same pixels as in reference image 1."
GEST={'G1_wave':'an open hand raised in a friendly wave: palm facing the camera, all five fingers spread and pointing up','G2_victory':'a V sign (peace sign): index and middle fingers raised and spread apart, the other fingers folded, palm facing the camera'}
EX=['E01_joy','E02_sadness','E03_anger','E04_surprise','E15_flustered']
PA=['P1_eyes_closed','P2_eyes_half','P3_wink','P4_mouth_small','P5_mouth_wide']
out=[]
for w in whos:
    h2='T01' if w=='teacher' else 'H29';side,hand=('left','her right hand') if w in('moa','teacher') else ('right','her left hand')
    for n in ('hm','lm'):
        have=False;far='hi' if n=='hm' else 'lo'
        def add(k,refs,p):out.append({"key":f"pit_{w}_{n}_{k}","size":"1024x1024","refs":refs,"part":"카메라 높이 중간","alt":f"{w} {'조금 위에서' if n=='hm' else '조금 아래에서'} {k}","prompt":p})
        if have:
            B=f"refs/pit_haru_{n}_B.png"
            shutil.copy(f"/home/claude/ext/pitch_hi2/hi/sf_haru_hi_B.png" if n=='hi' else "/home/claude/ext/pitch_haru/lo/sf_haru_lo_B.png",f"{outdir}/refs/pit_haru_{n}_B.png")
        else:
            B=f"out:pit_{w}_{n}_B";shutil.copy(G+f'guide_{w}_{n}.png',outdir+'/refs/');shutil.copy(R+f'front_{w}_B.png',outdir+'/refs/')
            shutil.copy(f'/home/claude/ext/pit1/{w}_{far}/sf_{w}_{far}_B.png',f'{outdir}/refs/far_{w}_{far}_B.png')
            add('B',[f'refs/guide_{w}_{n}.png',f'refs/front_{w}_B.png',f'refs/far_{w}_{far}_B.png'],conv(w,'B',n).replace("\nThe woman is an adult",f"\nReference image 3 is the same character drawn from a much stronger angle ({'far above' if n=='hm' else 'far below'}). The new picture sits halfway between reference image 2 (straight front) and reference image 3: same character, same art style, same T-shirt, same size in the frame.\nThe woman is an adult"))
        for k in PA+EX:
            if have and k in('P1_eyes_closed','P5_mouth_wide','E01_joy','E04_surprise'):continue
            add(k,[B],conv(w,k,n))
        add('E25_tehe',[B],extra(w,n,TEHE))
        for h in (['H00'] if not have else [])+[h2]:
            shutil.copy(R+f'wig_{w}_{h}.png',outdir+'/refs/')
            add(h+'_full',[B,f'refs/wig_{w}_{h}.png'],conv(w,h+'_full',n));add(h+'_only',[f"out:pit_{w}_{n}_{h}_full"],conv(w,h+'_only',n))
        for gk,gd in GEST.items():
            add(gk,[B],extra(w,n,f"Change only: one bare forearm and hand are added on the {side} side of the picture ({hand}), drawn as they look {V[n][2]} from this camera height. The forearm rises from the bottom edge of the picture, in front of her chest and shoulder, and the hand is held beside her face at cheek height, in the empty white area to the {side} of the head. The hand makes {gd}. Exactly one hand with five fingers, drawn clearly and completely inside the picture. The hand and forearm do not cover the face, the ears or the chin. Everything else stays at exactly the same pixels as in reference image 1: the face and its calm expression, the bald head outline, the ears, the chin, both shoulders, the T-shirt.").replace("same bald character, same viewing angle","same bald character, same face, same viewing angle"))
with open(outdir+'/jobs.jsonl','w',encoding='utf-8') as f:
    for j in out:f.write(json.dumps(j,ensure_ascii=False)+"\n")
from collections import Counter
print(len(out),Counter(j['key'].split('_')[1] for j in out),max(len(j['refs']) for j in out))
