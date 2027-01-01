# Character Engine Part 1: pose, expression, camera, clothes (test version)

[한국어](README.md) · **English** · [中文](README.zh.md) · [日本語](README.ja.md) · [Oʻzbekcha](README.uz.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md)

By Ahn Sangsun (CEO, M-Robo Inc.)

[Open the tool](https://adminmrobo.github.io/drawing_lab_engine_part01/index.en.html) · [Collection: 24 drawing lessons on seven dolls](https://adminmrobo.github.io/drawing_lab_engine_part01/collection.en.html)

![](og.png)

Change the pose, expression, camera and clothes of 3D dolls built from each character's own full-body sheet, then hand the result to an image AI. Each character's original 2D art can be viewed beside the doll or overlaid on it with the same camera, and every pose, camera and motion links to the lesson that teaches it. There are seven characters: Haru, Moa, Sia, the Drawing Teacher, X1, X2 and X3.

## What you can do

- 45 poses, 6 motions, 24 expressions with adjustable strength
- Clothes, looseness, length and colors; a view that shows where cloth touches the body
- Text for image AI, colored by part (clothes, pose, expression, camera)
- 3D files, compositing images and a 5-second video

## File formats

| Format | Used in | Checked |
|---|---|---|
| Moving doll GLB | Blender, Unity, Unreal | Bones, motions and colors checked in Blender 5.3 |
| Light doll GLB | Roblox Studio | At most 8,000 triangles per part. Checked only in Blender, not yet in Roblox |
| Scene USDZ, pose OBJ, motion BVH | Houdini, Maya, Nuke, MotionBuilder | Checked in Blender 5.3 |
| Compositing images, 120 frames | Compositing tools, ControlNet | Color, no background, depth, figure area, lines |
| 5-second MP4 | Reference clip for video AI such as Seedance | H.264, 24 fps, 120 frames. Not yet tried in a video AI |

## Files in this repository

|  |  |
|---|---|
| `index.html`, `ui.js`, `viewer.js` | Screen and controls. No external libraries |
| `*_doll.js` | Doll and clothing data, loaded per character |
| `save.js` | Exports 3D files, images and video |
| `links.js`, `scenes/`, `faces.js`, `faces/` | Original art, camera values, lesson links, expressions |
| `l/`, `index.*.html`, `collection.*.html` | Translated editions, made by `build/i18n.py` from `build/tr/` |
| `build/` | Code that makes the dolls and pages |

## Sources and notes

- Original art: GPT images from [Lab 18](https://adminmrobo.github.io/drawing_lab_18/) and Lab 19, and local Qwen-Image-2.1 images from the [pose library](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/). Cameras for Lab 19 and the pose library were matched by eye. Expressions: [library](https://adminmrobo.github.io/fruitfly-lab-expressions/) E01–E24.
- The idea of turning a dragged camera into LoRA text comes from [qwenmultiangle](https://github.com/amrrs/qwenmultiangle), and the idea that the same values give the same body from [anime-body](https://github.com/aigamedev916/anime-body). No code, models or images from either were used. LoRA labels: [akhaliq (Apache-2.0)](https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA), [fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA).
- In a small test with GPT (eight images, one per method), the four images made with the doll overlapped its outline by 83–88%; the four made from text only, by 48–57%.
- Character copyright: Ahn Sangsun. All characters are adults.
- This translation has not been checked by a native speaker yet.
