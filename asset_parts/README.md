# 3D asset part 구성 — 캐릭터1~4

기준 전신 그림(티셔츠·반바지 차림, 앞·뒤)과 캐릭터 엔진 2부의 인형(커밋 3637457, 티셔츠·반바지·하루 뒷머리를 고친 뒤)을 **같은 이름의 파츠**로 나눈 자료입니다.

## 폴더
```
<haru|moa|sia|teacher>/
  sheet.png            한눈에 보는 구성표
  <이름>_parts.glb     파츠별 3D (관절 이름 아래에 파츠가 달림)
  2d_front/ 2d_back/   투명 바탕 파츠 그림 (원본과 같은 크기)
  parts.json           파츠 이름, 그림 위치(px), 크기(cm), 기준점, 관절, 삼각형 수
  face_color.png       얼굴 색 그림(눈·입)
```

## 파츠 이름 (L·R은 캐릭터 기준 왼쪽·오른쪽)
| 묶음 | 이름 |
|---|---|
| 얼굴 | face, eye_L/R, ear_L/R(3D. 2D 귀는 앞 그림에서는 face에 들어 있고, 시아 뒤 그림만 ear로 따로 있음), neck(2D만. 3D는 torso에 들어 있음) |
| 머리카락 | hair_front, hair_side_L/R, hair_back, hair_base(3D만), 하루는 hair_bun_L/R · hair_ahoge |
| 장식 | 모아 ribbon_L · headband(프릴 머리띠), 시아 earring_L/R, 작화선생 pencil_L |
| 몸 | torso(3D만), upperarm, forearm, hand, thigh, shin, foot 각각 _L/R |
| 옷 | tee, shorts. `tee_filled.png`는 앞에서 머리카락에 가린 곳을 주변 색으로 메운 것(뒤는 가린 넓이가 41~73%라 메우지 않음) |

## 3D 규격
- 단위 m, Y 위, +Z 앞, +X 캐릭터 왼쪽. 팔을 약 40도 내린 쉬는 자세
- 파츠의 기준점은 관절 자리(`J_L_UpperArm` 등). 관절 이름은 엔진의 뼈 이름과 같음
- 파츠는 통째로 움직이는 덩어리이며 피부 가중치는 없음. 부드럽게 굽는 인형은 엔진 페이지의 GLB 저장을 씀
- 외곽선과 눈썹은 들어 있지 않음

## 알아 둘 점
- 머리카락의 앞·옆·뒤 경계는 그림에 선으로 나뉘어 있지 않아 눈으로 정한 값
- 뒤 그림은 엔진 저장소의 `sheet_<이름>.webp`에서 가져옴. 시아(11줄)와 작화선생(14줄)의 잘린 정수리는 로컬 라이브러리 운동복 시트(L3345, L3347)의 뒷모습으로 메움
- 뒤 그림의 좌표는 위로 늘린 만큼 내려감: `parts.json`의 `back_pad_top_px`(하루 0, 모아 16, 시아 11, 작화선생 14)
- 머리띠와 연필은 기준 전신 그림에 없음. 2D는 로컬 라이브러리 L3346(머리띠)과 표정 라이브러리 `teacher_sheet.png`(연필, 앞만)에서 크기를 맞춰 옮김. 출처는 `parts.json`의 `source_2d`
- 머리 앞뒤 두께와 귀 자리는 옆모습 시트와 견주어 봄: [SIDE_CHECK.md](SIDE_CHECK.md). 몸통·다리의 두께는 아직 그림으로 확인하지 못함
- 몸통은 옷 밖으로 비치지 않게 옷 안쪽만 0.6cm 줄였고, 반바지 밑단은 두 다리로 나눔

## 다시 만들기
`build_parts/`의 seg.py(2D 나누기), part3d.py(3D 나누기), extra.py(다른 시트에서 옮겨 온 것), export.py(저장), shot.py와 sheet.py(구성표), blender_check.py(블렌더에서 열어 확인). 경로는 작업 환경 기준이라 맞춰 써야 합니다.
