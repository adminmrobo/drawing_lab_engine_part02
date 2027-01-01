# Personaj dvigateli, 1-qism: poza, ifoda, kamera, kiyim (sinov versiyasi)

[한국어](README.md) · [English](README.en.md) · [中文](README.zh.md) · [日本語](README.ja.md) · **Oʻzbekcha** · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md)

Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari)

[Vositani ochish](https://adminmrobo.github.io/drawing_lab_engine_part01/index.uz.html) · [Toʻplam: yetti qoʻgʻirchoq bilan 24 ta rasm darsi](https://adminmrobo.github.io/drawing_lab_engine_part01/collection.uz.html)

![](og.png)

Har bir personajning toʻliq boʻy varagʻidan oʻlchab yasalgan 3D qoʻgʻirchoqning pozasi, ifodasi, kamerasi va kiyimini oʻzgartirib, natijani rasm AIga berasiz. Asl 2D rasmni xuddi shu kamerada qoʻgʻirchoq yonida yoki ustida koʻrish mumkin; poza, kamera va harakatlar ularni oʻrgatadigan darsga bogʻlangan. Personajlar yettita: Haru, Moa, Sia, rasm ustozi, X1, X2, X3.

## Nimalar qilish mumkin

- 45 poza, 6 harakat, kuchi sozlanadigan 24 ifoda
- Kiyim, kenglik, uzunlik va ranglar; mato tanaga tegadigan joylar koʻrinishi
- Kiyim, poza, ifoda va kamera boʻyicha rangga ajratilgan rasm AI matni
- 3D fayllar, kompozit uchun rasmlar va 5 soniyali video

## Fayl formatlari

| Format | Qayerda | Tekshirilgani |
|---|---|---|
| Harakatlanuvchi GLB | Blender, Unity, Unreal | Suyak, harakat va ranglar Blender 5.3 da tekshirilgan |
| Yengil GLB | Roblox Studio | Har boʻlagi 8 mingtagacha uchburchak. Faqat Blenderda tekshirilgan, Robloxda hali ochilmagan |
| Sahna USDZ, poza OBJ, harakat BVH | Houdini, Maya, Nuke, MotionBuilder | Blender 5.3 da tekshirilgan |
| Kompozit rasmlar, 120 kadr | Kompozit vositalari, ControlNet | Rang, fonsiz, chuqurlik, personaj sohasi, chiziqlar |
| 5 soniyali MP4 | Seedance kabi video AI uchun namuna | H.264, soniyasiga 24 kadr, 120 kadr. Video AIda hali sinalmagan |

## Ombordagi fayllar

|  |  |
|---|---|
| `index.html`, `ui.js`, `viewer.js` | Ekran va boshqaruv. Tashqi kutubxonasiz |
| `*_doll.js` | Qoʻgʻirchoq va kiyim maʼlumoti, personaj tanlanganda yuklanadi |
| `save.js` | 3D fayl, rasm va videoni saqlash |
| `links.js`, `scenes/`, `faces.js`, `faces/` | Asl rasmlar, kamera qiymatlari, dars havolalari, ifodalar |
| `l/`, `index.*.html`, `collection.*.html` | Tarjima nashrlari: `build/i18n.py` ularni `build/tr/` dan yaratadi |
| `build/` | Qoʻgʻirchoq va sahifalarni yaratadigan kod |

## Manbalar va izohlar

- Asl rasmlar: [18-laboratoriya](https://adminmrobo.github.io/drawing_lab_18/) va 19-laboratoriyaning GPT rasmlari hamda [pozalar kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/)ning mahalliy Qwen-Image-2.1 rasmlari. 19-laboratoriya va pozalar kutubxonasi kamerasi koʻz bilan moslangan. Ifodalar: [kutubxona](https://adminmrobo.github.io/fruitfly-lab-expressions/) E01–E24.
- Kamerani tortib LoRA matniga aylantirish gʻoyasi [qwenmultiangle](https://github.com/amrrs/qwenmultiangle)dan, bir xil qiymat bir xil tana berishi gʻoyasi [anime-body](https://github.com/aigamedev916/anime-body)dan oʻrganilgan. Ularning kodi, modeli va rasmlari ishlatilmagan. LoRA yorliqlari: [akhaliq (Apache-2.0)](https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA), [fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA).
- GPTdagi kichik sinovda (jami sakkizta rasm, har usulda bittadan) qoʻgʻirchoq bilan yaratilgan toʻrtta rasmning konturi 83–88%, faqat matndan yaratilganlari 48–57% ustma-ust tushdi.
- Personajlar mualliflik huquqi: Ahn Sangsun. Barcha personajlar voyaga yetgan.
- Tarjimani hali ona tilida soʻzlovchi tekshirmagan.
