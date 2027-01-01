# キャラクターエンジン 1部：ポーズと表情、カメラ、服（試験版）

[한국어](README.md) · [English](README.en.md) · [中文](README.zh.md) · **日本語** · [Oʻzbekcha](README.uz.md) · [Русский](README.ru.md) · [Tiếng Việt](README.vi.md)

文 Ahn Sangsun（株式会社M-Robo 代表）

[ツールを開く](https://adminmrobo.github.io/drawing_lab_engine_part01/index.ja.html) · [総集編：絵の講義24編を七体の人形で](https://adminmrobo.github.io/drawing_lab_engine_part01/collection.ja.html)

![](og.png)

それぞれの全身シートから寸法を測って作った立体人形のポーズ・表情・カメラ・服を変え、その姿を画像AIに渡す道具です。人物ごとの元の2Dの絵を、同じカメラで人形と並べたり重ねたりして見られます。ポーズ・カメラ・動きから、それを学べる講義へ移れます。キャラクターはハル、モア、シア、作画先生、X1、X2、X3の七人です。

## できること

- ポーズ45種、動き6種、強さを変えられる表情24種
- 服・ゆとり・長さ・色の変更と、服が体に触れる所の表示
- 服・ポーズ・表情・カメラを色分けした画像AI用の文
- 3Dファイル、合成用の絵、5秒の映像

## 保存形式

| 形式 | 使う所 | 確かめたこと |
|---|---|---|
| 動く人形 GLB | Blender、Unity、Unreal | Blender 5.3で骨・動き・色を確認 |
| 軽い人形 GLB | Roblox Studio | パーツごとに三角形8千個以下。Blenderでのみ確認し、Robloxではまだ開いていません |
| シーン USDZ、ポーズ OBJ、動き BVH | Houdini、Maya、Nuke、MotionBuilder | Blender 5.3で確認 |
| 合成用の絵、場面の絵120枚 | 合成ツール、ControlNet | 色、背景なし、深度、人物の領域、線画 |
| 5秒の MP4 | Seedanceなど映像AIの参考映像 | H.264、1秒24枚、120枚。映像AIではまだ試していません |

## リポジトリのファイル

|  |  |
|---|---|
| `index.html`、`ui.js`、`viewer.js` | 画面と操作。外部ライブラリなし |
| `*_doll.js` | 人形と服のデータ。人物を選ぶと読み込みます |
| `save.js` | 3Dファイル・絵・映像の保存 |
| `links.js`、`scenes/`、`faces.js`、`faces/` | 元の絵、カメラの値、講義へのリンク、表情 |
| `l/`、`index.*.html`、`collection.*.html` | 各言語版。`build/i18n.py`が`build/tr/`から作ります |
| `build/` | 人形とページを作るコード |

## 出典と注意

- 元の絵：[18編](https://adminmrobo.github.io/drawing_lab_18/)と19編はGPT生成、[ポーズライブラリ](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/)はローカルのQwen-Image-2.1生成です。19編とポーズライブラリのカメラは目で合わせた値です。表情：[表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/) E01〜E24。
- カメラを動かしてLoRAの文に変える考えは[qwenmultiangle](https://github.com/amrrs/qwenmultiangle)、値が同じなら同じ体になるという考えは[anime-body](https://github.com/aigamedev916/anime-body)から学びました。どちらのコード・モデル・絵も使っていません。LoRAのラベル：[akhaliq (Apache-2.0)](https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA), [fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA)。
- GPTでの小さな試験（全部で八枚、方法ごとに一枚）では、人形も渡した四枚の輪郭の重なりは83〜88%、文だけの四枚は48〜57%でした。
- キャラクターの著作権：Ahn Sangsun。キャラクターはすべて成人です。
- 翻訳はまだ母語話者の確認を受けていません。
