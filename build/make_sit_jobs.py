# 의자에 앉은 온몸 묶음 GPT 요청문. 캐릭터마다 7장: 앉은 밑그림(머리카락 없음), 빈 의자, 눈 감음, 입 조금, 입 크게, 기본 머리(얹은 그림·머리카락만).
# 쓰는 법: python3 build/make_sit_jobs.py <꾸러미 폴더> haru moa sia teacher
import json,sys,os,shutil
from PIL import Image
outdir=sys.argv[1];whos=sys.argv[2:];os.makedirs(outdir+'/refs',exist_ok=True)
R='/home/claude/work/all4/refs/';L='/home/claude/drawing_lab_engine_part02/docs/view2d_layers/gpt_out/'
HAIR={'haru':'long straight pink hair to the waist with a navy-blue streak in the middle of the bangs and two round messy hair buns on top of the head','moa':'long ash-beige hair reaching the waist with soft wavy ends','sia':'long straight jet-black hair reaching the waist, no headdress','teacher':'a navy-blue straight chin-length bob with a side part, and a yellow pencil tucked behind her left ear'}
STYLE="Art style: high-quality modern anime illustration, clean confident lineart, soft cel shading with gentle gradients, crisp smooth edges."
CHAIR="a simple office desk chair: a light grey fabric seat, a medium-height light grey backrest that rises to her shoulder blades, no armrests, one grey center post and a five-spoke base with small wheels"
BG="Background: plain pure white, no floor line, no cast shadow, nothing else in the image."
END="No text, letters, numbers or logos in the image."
def age(w):return f"The woman is an adult in her {'late' if w=='teacher' else 'early'} twenties, about 7 heads tall."
SAME="Same image as reference image 1: the same character, the same sitting pose, the same chair, the same camera, the same position and size in the frame. Exactly one character, drawn once. Not a sheet, not a grid, not several views."
out=[]
for w in whos:
    Image.open(L+f'v00_{w}_L2_dress.webp').convert('RGB').save(f'{outdir}/refs/stand_{w}_dress.png');shutil.copy(R+f'wig_{w}_H00.png',outdir+'/refs/')
    def add(k,refs,p):out.append({"key":f"sit_{w}_{k}","size":"1024x1536","refs":refs,"part":"의자에 앉은 온몸","alt":f"{w} 의자에 앉은 온몸 {k}","prompt":p})
    B=f"out:sit_{w}_B"
    add('B',[f'refs/stand_{w}_dress.png'],"\n".join(["Illustration, vertical 2:3.",STYLE,
      "Layout: exactly one character, full body, sitting on a chair and facing the viewer straight on; the camera is at her eye level, directly in front of her. The whole figure and the whole chair fit inside the frame with a small margin: the top of the head near the top edge, the feet and the chair base near the bottom edge, centered left to right. Not a sheet, not a grid, not several views.",
      "Pose: she sits upright in the middle of the seat with her back resting lightly on the backrest, knees together and pointing toward the viewer, lower legs straight down, both bare feet flat on the ground side by side; both hands rest on her thighs, arms relaxed. Head straight, looking at the viewer with a calm face and a gentle closed-mouth smile.",
      f"Chair: {CHAIR}. The backrest is visible behind her upper arms and shoulders.",
      "Reference image 1 shows the same character standing. Keep her face, bald head, skin color, body proportions, T-shirt and shorts exactly; only the pose changes from standing to sitting.",
      "Character: the same bald character as reference image 1: no hair at all and no accessories, both ears visible; plain light lavender-grey short-sleeve T-shirt, dark grey shorts; barefoot.",BG,age(w),END]))
    add('chair',[B],"\n".join(["Same image as reference image 1, with the person taken away. Not a sheet, not a grid, not several views.",
      f"Change only this: remove the person completely and show the same chair alone and empty: {CHAIR}. The chair keeps exactly the same position, size, angle and colors, at exactly the same pixels as in reference image 1. The parts of the seat and backrest that were hidden behind her are now drawn in full.",
      "No person, no clothes, no objects on the chair.",BG,END]))
    FACE="Everything else stays at exactly the same pixels as in reference image 1: the head outline, ears, neck, body, arms, hands, legs, feet, clothes and the chair. Keep the same framing."
    for k,d in (('P1_eyes_closed','both eyes gently closed; the eyebrows and the mouth stay exactly the same'),('P4_mouth_small','the mouth slightly open as if speaking softly; the eyes and eyebrows stay exactly the same'),('P5_mouth_wide','the mouth wide open as if speaking loudly, upper teeth and tongue visible; the eyes and eyebrows stay exactly the same')):
        add(k,[B],"\n".join([SAME,f"Change only the face: {d}.",FACE,BG,age(w),END]))
    add('H00_full',[B,f'refs/wig_{w}_H00.png'],"\n".join([SAME,"Reference image 2 shows a wig alone, seen from the front. Use it only for the hair design: the hair colors, the bangs shape, the buns, ties and hair accessories.",
      f"Change only this: put that hairstyle on the bald head: {HAIR[w]}. Long hair falls naturally behind her shoulders and in front of the backrest.",
      "The face, ears, neck, body, arms, hands, legs, feet, clothes and the chair stay at exactly the same pixels as in reference image 1; only hair is added on top. Keep the same framing.",BG,age(w),END]))
    add('H00_only',[f"out:sit_{w}_H00_full"],"\n".join(["Same image as reference image 1, but only the hair remains: the hairstyle drawn alone like a wig floating in the air, at exactly the same position, size and angle. Not a sheet, not a grid, not several views.",
      "The face, neck, ears, body, clothes and the chair are removed and replaced by pure white. Show the whole hair including the strands that were hidden behind the head, neck, shoulders and body. Hair accessories that sit in the hair stay.","Keep the same framing.",BG,END]))
with open(outdir+'/jobs.jsonl','w',encoding='utf-8') as f:
    for j in out:f.write(json.dumps(j,ensure_ascii=False)+"\n")
print(len(out),max(len(j['refs']) for j in out))
