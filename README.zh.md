# 角色引擎 第1部：姿势与表情、镜头、服装（试用版）

[한국어](README.md) · [English](README.en.md) · **中文** · [日本語](README.ja.md) · [Oʻzbekcha](README.uz.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md)

作者 Ahn Sangsun（M-Robo 公司代表）

[打开工具](https://adminmrobo.github.io/drawing_lab_engine_part01/index.zh.html) · [总集篇：用七个人偶看 24 篇绘画课程](https://adminmrobo.github.io/drawing_lab_engine_part01/collection.zh.html)

![](og.png)

根据每个角色自己的全身设定图制作立体人偶，可以改变姿势、表情、镜头和服装，再把结果交给图像 AI。每个角色的原 2D 图可用相同镜头与人偶并排或叠合查看，姿势、镜头和动作都链接到讲解它们的课程。共有七个角色：Haru、茉雅、西娅、作画老师、X1、X2、X3。

## 可以做什么

- 45 种姿势、6 种动作、24 种可调强度的表情
- 服装、松量、长度和颜色，以及显示衣服贴身处的视图
- 按服装、姿势、表情、镜头分色的图像 AI 文字
- 3D 文件、合成用图组和 5 秒视频

## 文件格式

| 格式 | 用途 | 已确认 |
|---|---|---|
| 活动人偶 GLB | Blender、Unity、Unreal | 在 Blender 5.3 中确认骨骼、动作、颜色 |
| 轻量人偶 GLB | Roblox Studio | 每个部件不超过 8 千个三角形。仅在 Blender 确认，尚未在 Roblox 打开 |
| 场景 USDZ、姿势 OBJ、动作 BVH | Houdini、Maya、Nuke、MotionBuilder | 在 Blender 5.3 中确认 |
| 合成用图组、120 张画面 | 合成工具、ControlNet | 颜色、去背景、深度、人物区域、线稿 |
| 5 秒 MP4 | Seedance 等视频 AI 的参考视频 | H.264，每秒 24 张，共 120 张。尚未在视频 AI 中测试 |

## 仓库中的文件

|  |  |
|---|---|
| `index.html`、`ui.js`、`viewer.js` | 画面与控制按钮，不使用外部库 |
| `*_doll.js` | 人偶与服装数据，选择角色时加载 |
| `save.js` | 导出 3D 文件、图片和视频 |
| `links.js`、`scenes/`、`faces.js`、`faces/` | 原图、镜头数值、课程链接、表情 |
| `l/`、`index.*.html`、`collection.*.html` | 各语言版，由 `build/i18n.py` 用 `build/tr/` 生成 |
| `build/` | 制作人偶和页面的代码 |

## 出处与说明

- 原图：[研究室18](https://adminmrobo.github.io/drawing_lab_18/) 与研究室19 的 GPT 生成图，以及[姿势库](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/)的本地 Qwen-Image-2.1 生成图。研究室19 与姿势库的镜头由目测匹配。表情：[表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/) E01~E24。
- 拖动镜头转换成 LoRA 文字的想法来自 [qwenmultiangle](https://github.com/amrrs/qwenmultiangle)，数值相同则身体相同的想法来自 [anime-body](https://github.com/aigamedev916/anime-body)。未使用两者的代码、模型和图片。LoRA 标签：[akhaliq (Apache-2.0)](https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA), [fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA)。
- 在 GPT 的小型测试中（共八张，每种方法一张），附上人偶的四张与人偶轮廓重合 83~88%，仅用文字的四张为 48~57%。
- 角色著作权：Ahn Sangsun。所有角色均为成年人。
- 译文尚未经母语者校对。
