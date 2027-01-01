# 캐릭터 엔진 2부 · 버튜버 특집 (제작 중)

> **캐릭터 엔진 2부 · 버튜버 특집 · 제작 중 (2027-01-01)**
> 2부는 1부와 따로 가는 독립된 편입니다. 주제는 버튜버 수준의 캐릭터 디자인입니다.
> 기본 화면은 2D 그림 파츠이고, 앵글을 바꿀 때만 3D 인형을 거쳐 다시 2D 그림으로 돌아옵니다. 일반판과 꼬마판 상반신도 같은 방법으로 만듭니다.
> 3D 인형의 출발점은 [캐릭터 엔진 1부](https://github.com/adminmrobo/drawing_lab_engine_part01)의 `face-v2` 브랜치(커밋 b550573)에서 가져왔습니다. 그 뒤의 작업은 이 저장소에서만 합니다.
> 작업 과정은 [`docs/vtuber_log.md`](docs/vtuber_log.md)에 차례대로 적혀 있습니다. 아래 본문과 다른 언어 문서, 페이지 안의 글은 아직 1부에서 가져온 그대로라서 2부에 맞게 다시 써야 합니다.


**한국어** · [English](README.en.md) · [中文](README.zh.md) · [日本語](README.ja.md) · [Oʻzbekcha](README.uz.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md)

글: 안상선 ((주)M-Robo 대표)

각자의 전신 시트에서 치수를 재어 세운 입체 인형의 자세, 표정, 카메라, 옷을 바꿔 그 모습을 그림 AI에 건네는 도구입니다. 인물마다 자신의 원래 2D 그림을 같은 카메라로 나란히 또는 겹쳐 보고, 그 자세와 카메라와 동작을 배운 글로 갈 수 있습니다. 지금은 캐릭터1(하루), 캐릭터2(모아), 캐릭터3(시아), 캐릭터4(작화선생), 캐릭터5(X1), 캐릭터6(X2), 캐릭터7(X3)이 있습니다.

| 파일 | 내용 |
|---|---|
| `index.html`, `ui.js`, `viewer.js` | 화면과 조절 단추. 외부 라이브러리 없음 |
| `cast.js` | 인물마다 다른 글과 옷 구성 |
| `haru_doll.js`, `moa_doll.js`, `sia_doll.js`, `teacher_doll.js`, `x1_doll.js`, `x2_doll.js`, `x3_doll.js` | 인형과 옷 데이터. 인물을 고를 때 불러옴 |
| `save.js` | 3D 파일(GLB, 로블록스용 GLB, USDZ, OBJ, BVH), 합성용 그림, 5초 영상(MP4) 저장 |
| `results/` | 인형 그림을 함께 준 것과 문장만 준 것의 GPT 결과 비교(네 장면, 2026-12-30) |
| `docs/persona_review.md` | 페르소나 검사와 고친 것, 남은 것 |
| `poses.js` | 자세 값과 동작 순서. 18편의 자세 코드에 일상 자세를 더함 |
| `rig.js` | 인형의 관절 |
| `links.js`, `scenes/` | 자세 45가지, 원래 그림(캐릭터1 58장, 캐릭터2 54장, 캐릭터3 58장, 캐릭터4 54장, 캐릭터5~7 각 32장)의 카메라 값과 배운 글 주소 |
| `faces.js`, `faces/` | 표정 24가지의 값과 원래 표정 그림([표정 라이브러리](https://adminmrobo.github.io/fruitfly-lab-expressions/) E01~E24) |
| `build/face.py` | 표정값 원본 |
| `build/cast3d.py`, `build/sia3d.py`, `build/teacher3d.py`, `build/x3d.py` | 인물마다 다른 몸 치수, 머리, 장식, 대표 옷 |
| `build/body3d.py` | 몸과 머리카락, 하루 치수 |
| `build/wear3d.py` | 옷장 |
| `build/over_cast.py`, `build/pack.py` | 시트와 윤곽 겹쳐 보기, 데이터 묶기 |
| `build/scenes.py`, `build/fit.py` | 원래 그림을 모으고 인형과 크기를 맞추기 |

캐릭터5~7은 캐릭터1의 몸과 옷을 함께 쓰고 머리와 장식만 따로 만듭니다(`x3d.py x1 x2 x3` → `pack.py x1`). 캐릭터6의 남자 몸은 화면에서 어깨를 넓히고 골반과 가슴을 줄여 만들며, 폭은 눈으로 맞춘 값입니다.

만들기: 하루는 `body3d.py` → `wear3d.py` → `pack.py haru`, 모아, 시아, 작화선생은 `cast3d.py moa` → `pack.py moa`처럼 이름을 붙임

## 총집편과 지식 색인
- [총집편](https://adminmrobo.github.io/drawing_lab_engine_part01/collection.html): 그림 강의와 자료 24편의 원리를 일곱 인형으로 보여 줍니다(168장). 인형을 누르면 그 장면이 열립니다.
- 첫 페이지 아래의 지식 색인과 온톨로지·서지 꾸러미: 항목 52개, 관계 92개, 문헌 9개. 원본은 `kg/`, 만드는 코드는 `build/mkkg.py`와 `build/rt/`입니다.

- 외국어판: 영어, 중국어, 일본어, 우즈베크어, 러시아어, 베트남어. `build/i18n.py`가 `build/tr/`의 번역으로 `index.*.html`, `l/`을 만들고, `build/collect.py`가 총집편을 일곱 언어로 만듭니다. 원어민 검수는 아직 받지 않았습니다.
- 강의 번역판 522쪽에도 인형 부분을 여섯 언어로 넣었습니다. 번역은 `build/tr/e.txt`(번호는 `units_dolls.json` 순서), 넣는 코드는 `build/add_dolls.py`(각 강의 저장소의 `build/`에도 같은 파일)입니다.
- 다시 만들기: 한국어 화면을 고치면 `i18n.py` → `collect.py`. 새 문장은 `tr/`에 번역을 더하지 않으면 "번역 없음"으로 알려 줍니다.

## 저장 형식

| 형식 | 쓰는 곳 | 확인한 것 |
|---|---|---|
| 움직이는 인형 GLB | 블렌더, 유니티, 언리얼 | 블렌더 5.3에서 뼈, 동작, 색 확인 |
| 가벼운 인형 GLB | 로블록스 스튜디오 | 조각마다 삼각형 8천 개 이하, 꼭짓점마다 뼈 4개 이하. 블렌더에서만 확인했고 로블록스에서는 아직 열어 보지 않음 |
| 장면 USDZ, 지금 자세 OBJ, 움직임 BVH | 후디니, 마야, 누크, 모션빌더 등 | 블렌더 5.3에서 확인 |
| 합성용 그림, 장면 그림 120장 | 합성 도구, ControlNet | 색, 배경 없는 그림, 깊이, 인물 영역, 선 |
| 5초 영상 MP4 | Seedance 등 영상 AI의 참고 영상 | H.264, 1초 24장, 120장. 영상 AI에 넣어 보는 시험은 아직 하지 않음 |

원래 그림: [18편 포즈·격투](https://adminmrobo.github.io/drawing_lab_18/)와 19편은 GPT 생성, [포즈 라이브러리](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/)는 로컬 Qwen-Image-2.1 생성입니다. 19편과 포즈 라이브러리 그림의 카메라는 눈으로 맞춘 값입니다.

참고: 카메라를 끌어 LoRA 문장으로 바꾸는 생각은 [qwenmultiangle](https://github.com/amrrs/qwenmultiangle), 값이 같으면 같은 몸이 나온다는 생각은 [anime-body](https://github.com/aigamedev916/anime-body)에서 배웠습니다. 두 곳의 코드, 모델, 그림은 쓰지 않았습니다. LoRA 이름표: [akhaliq](https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA), [fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA). 캐릭터 저작권: 안상선.
