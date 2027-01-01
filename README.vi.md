# Bộ máy nhân vật phần 1: tư thế, biểu cảm, máy quay, trang phục (bản thử nghiệm)

[한국어](README.md) · [English](README.en.md) · [中文](README.zh.md) · [日本語](README.ja.md) · [Oʻzbekcha](README.uz.md) · [Русский](README.ru.md) · **Tiếng Việt**

Tác giả: Ahn Sangsun (Giám đốc M-Robo)

[Mở công cụ](https://adminmrobo.github.io/drawing_lab_engine_part01/index.vi.html) · [Tuyển tập: 24 bài học vẽ với bảy búp bê](https://adminmrobo.github.io/drawing_lab_engine_part01/collection.vi.html)

![](og.png)

Đổi tư thế, biểu cảm, máy quay và trang phục của búp bê 3D được dựng theo bảng toàn thân của từng nhân vật, rồi đưa kết quả cho AI vẽ tranh. Tranh 2D gốc có thể đặt cạnh hoặc chồng lên búp bê với cùng máy quay; tư thế, máy quay và chuyển động đều dẫn tới bài học tương ứng. Có bảy nhân vật: Haru, Moa, Sia, cô giáo vẽ, X1, X2, X3.

## Có thể làm gì

- 45 tư thế, 6 chuyển động, 24 biểu cảm chỉnh được cường độ
- Trang phục, độ rộng, độ dài, màu; chế độ xem chỗ vải chạm người
- Câu cho AI vẽ tranh, tô màu theo phần: trang phục, tư thế, biểu cảm, máy quay
- Tệp 3D, bộ ảnh ghép và video 5 giây

## Định dạng tệp

| Định dạng | Dùng ở | Đã kiểm tra |
|---|---|---|
| Búp bê cử động GLB | Blender, Unity, Unreal | Đã kiểm tra xương, chuyển động, màu trong Blender 5.3 |
| Búp bê nhẹ GLB | Roblox Studio | Mỗi mảnh tối đa 8 nghìn tam giác. Chỉ kiểm tra trong Blender, chưa mở trong Roblox |
| Cảnh USDZ, tư thế OBJ, chuyển động BVH | Houdini, Maya, Nuke, MotionBuilder | Đã kiểm tra trong Blender 5.3 |
| Bộ ảnh ghép, 120 khung hình | Công cụ ghép, ControlNet | Màu, không nền, chiều sâu, vùng nhân vật, nét vẽ |
| MP4 5 giây | Clip tham khảo cho AI video như Seedance | H.264, 24 khung/giây, 120 khung. Chưa thử trong AI video |

## Các tệp trong kho

|  |  |
|---|---|
| `index.html`, `ui.js`, `viewer.js` | Màn hình và điều khiển, không dùng thư viện ngoài |
| `*_doll.js` | Dữ liệu búp bê và trang phục, tải khi chọn nhân vật |
| `save.js` | Lưu tệp 3D, ảnh và video |
| `links.js`, `scenes/`, `faces.js`, `faces/` | Tranh gốc, thông số máy quay, liên kết bài học, biểu cảm |
| `l/`, `index.*.html`, `collection.*.html` | Các bản dịch, tạo bởi `build/i18n.py` từ `build/tr/` |
| `build/` | Mã tạo búp bê và trang |

## Nguồn và ghi chú

- Tranh gốc: tranh GPT của [Bài 18](https://adminmrobo.github.io/drawing_lab_18/) và Bài 19, tranh Qwen-Image-2.1 cục bộ của [thư viện tư thế](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/). Máy quay của Bài 19 và thư viện tư thế được khớp bằng mắt. Biểu cảm: [thư viện](https://adminmrobo.github.io/fruitfly-lab-expressions/) E01–E24.
- Ý tưởng kéo máy quay thành câu LoRA học từ [qwenmultiangle](https://github.com/amrrs/qwenmultiangle), ý tưởng cùng giá trị thì cùng cơ thể học từ [anime-body](https://github.com/aigamedev916/anime-body). Không dùng mã, mô hình hay tranh của hai nơi đó. Nhãn LoRA: [akhaliq (Apache-2.0)](https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA), [fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA).
- Trong thử nghiệm nhỏ với GPT (tám tranh, mỗi cách một tranh), đường viền của bốn tranh có búp bê trùng 83–88%, bốn tranh chỉ có câu trùng 48–57%.
- Bản quyền nhân vật: Ahn Sangsun. Tất cả nhân vật đều là người lớn.
- Bản dịch chưa được người bản ngữ kiểm tra.
