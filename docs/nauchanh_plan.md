# Plan phân tích nauchanh_reels → công thức tạo mẫu AI

Nguồn: `reference/nauchanh_reels/` (99 video + thumbnail + index.csv). Số 99 là video cũ nhất, số 1 là mới nhất.

## 0. Kết quả khảo sát nhanh (đã làm)

Đã xem contact sheet 99 thumbnail, metadata một số video, và xem chi tiết video #6.

| Giai đoạn | Video | Đặc điểm | Views (trung vị / cao nhất) |
|---|---|---|---|
| Test | 99–94 | #99 là ảnh/video thật. #98 một cô gái chơi cầu lông. #97–95 hai cô tóc xám kiểu búp bê Hàn. #94 bikini một mình. Độ phân giải 576p→720p | 4.5K / 8.4K |
| Chốt mẫu | 93–84 | #93: một cô tóc ash, selfie góc cao, đồng phục thể thao. Từ #92 thành cặp đôi cố định, có watermark tên "Nâu Chảnh / Khổng Yên Quỳnh". Lên 1080p từ #90 | 47K / 70K |
| Đỉnh views | 83–50 | Bối cảnh trường học Việt Nam: áo dài trắng, sơ mi đồng phục, áo Đoàn xanh | 40K / **144K (#62)** |
| Đa dạng hóa | 49–11 | Thử streetwear, hoodie, vest, áo ba lỗ. Views giảm | 10K / 76K |
| Đỉnh chất lượng | 10–1 | Quay lại đồ thể thao (áo số 10), tóc ash, chỉnh màu kiểu phim | 9K / 93K (#4) |

Nhận xét chính:
- **Chất lượng hình và views không đi cùng nhau.** Views cao nhất đến từ *nội dung* (học sinh Việt Nam, áo dài, đồng phục), còn chất lượng hình cao nhất là 10 video gần đây. Video mới có thể chưa đủ thời gian để lên views. Bản công thức cuối nên lấy **hình của 10 video gần nhất + nội dung của nhóm 83–50**.
- **Cấu trúc video #6 (17s):** 2 clip ghép lại. Clip 1 (0–3.8s) hai cô ngồi trên cỏ, mở bằng hiệu ứng mờ dần ra nét. Clip 2 (3.8–16s) hai cô đứng tựa lưng nhau, chỉ cử động nhẹ (lắc người, cười, chớp mắt), cuối clip ám vàng rồi mờ dần kiểu sepia. Text gồm: caption "Tếu không 😆", lời bài hát chữ in hoa mảnh, và watermark tên hai nhân vật. Kiểu cử động này đặc trưng của image-to-video (tạo ảnh trước rồi cho chuyển động).
- **Gương mặt #6:** makeup kiểu Douyin (son đỏ tán gradient, má hồng cao, mắt hai mí, lens xám nâu). Nhân vật 1 tóc ash xoăn dài, nhân vật 2 tóc đen búi rối có tóc mái hai bên, đeo khuyên tròn. Nắng chiều thấp chiếu xiên, bóng đổ dài, màu cỏ hơi giảm bão hòa, có hạt nhiễu (grain).
- Số clip trong mỗi video khác nhau. #99, #94, #10 chỉ có 1 clip. #6, #1, #93, #97 có 2 clip. #90, #60 có 3 clip. #30, #4 có thêm chuyển cảnh flash nhanh.

## 1. Trích xuất dữ liệu (chạy script, không cần xem bằng mắt) — ĐÃ XONG 2026-12-08

Script: `tools/extract_reels.py <thư mục reels>` (chỉ cần ffmpeg). Chưa làm: tự đọc chữ trên video (OCR) và nhận diện tên bài nhạc. Hai việc này sẽ làm bằng mắt ở bước 2.

Kết quả lưu vào `reference/nauchanh_reels/analysis/`.
1. Metadata của 99 video (độ phân giải, fps, độ dài, bitrate) ghép với views, xuất ra `meta.csv`.
2. Phát hiện điểm cắt cảnh. Ghi số clip và độ dài từng clip của mỗi video. Độ dài clip giúp đoán model video (thường 5s hoặc 10s mỗi clip).
3. Lấy keyframe:
   - Contact sheet 1fps cho từng video.
   - 1 frame nét nhất ở giữa mỗi clip, độ phân giải gốc. Frame đầu clip gần như chính là ảnh gốc trước khi cho chuyển động.
   - Ảnh crop mặt cận cảnh của từng nhân vật.
4. Text trên video: caption, lời bài hát, watermark. Đọc từ frame.
5. Âm thanh: tách nhạc, ghi tên bài nếu nhận ra được.

## 2. Phân tích theo giai đoạn (tôi xem ảnh) — ĐÃ XONG, xem `docs/nauchanh_step2.md`

Để tiết kiệm, không xem kỹ cả 99 video như nhau:
- **Xem kỹ** (contact sheet + crop mặt): 99–84 (giai đoạn test và chốt) và 10–1.
- **Xem lướt** (mỗi clip 1 frame): 83–11, riêng top views (#62, 59, 50, 57, 81, 63, 77, 23) thì xem kỹ.

Chấm từng video theo cùng một bảng tiêu chí: độ giống mặt so với nhân vật chuẩn, độ thật của da, ánh sáng, góc máy, tư thế, trang phục, bối cảnh, kiểu chuyển động, lỗi AI (tay, chân, chữ hoặc logo trên áo), cách chỉnh màu, độ dài và số clip.

Các so sánh đặt cạnh nhau cần làm:
- #94 với #93 với #92: điều gì thay đổi lúc chốt mẫu.
- #84 với #50 với #10 với #6: mặt và chất ảnh tiến hóa thế nào.
- Top views với video views thấp cùng thời kỳ: nội dung nào kéo views.

## 3. Phân tích sâu #6 và 10 video gần nhất

- Trích 10fps để xem chuyển động: chuyển động nằm ở đâu, mặt có bị trôi giữa đầu và cuối clip không, ngón tay và dép có bị biến dạng không.
- Zoom 100% vào da, tóc, mắt, tay, chữ trên áo để nhận dấu vết của model tạo ảnh.
- So frame đầu với frame cuối mỗi clip để đánh giá độ ổn định khuôn mặt, từ đó đoán model video.
- Kiểm tra dấu hiệu upscale hoặc làm nét mặt (face restore).

## 4. Dựng lại quy trình sản xuất (giả thuyết kèm bằng chứng)

Không thể biết chắc người này dùng công cụ gì. Mỗi bước sẽ ghi giả thuyết, dấu hiệu nhận biết, và cách kiểm chứng.
- **Tạo ảnh:** model nào, và giữ mặt cố định bằng cách nào (LoRA nhân vật, ảnh tham chiếu, hay ghép mặt). Bằng chứng: mặt ổn định đến đâu qua khoảng 90 video, cách hai nhân vật luôn đi cùng nhau.
- **Tạo video:** model image-to-video nào. Bằng chứng: độ dài clip, kiểu cử động, mức trôi mặt.
- **Hậu kỳ:** CapCut hay app khác (font chữ, hiệu ứng mờ vào/ra, lời bài hát, upscale lên 1080p).

## 5. Sản phẩm cuối (để làm thẳng, không phải thử vòng vo)

1. **Bộ hồ sơ nhân vật:** mặt, tóc, makeup, dáng người, tủ đồ, bối cảnh, ảnh tham chiếu mẫu.
2. **Mẫu prompt:** prompt ảnh, prompt chuyển động cho video, negative prompt. Viết theo cú pháp của công cụ bạn dùng.
3. **Shot list chuẩn:** góc máy, tư thế, bối cảnh đã ra views cao.
4. **Quy trình hậu kỳ:** khung video 15–20s gồm 2–3 clip, cách đặt text, nhạc, chỉnh màu.
5. **Checklist kiểm tra lỗi** trước khi đăng.
6. **Bảng phân tích nội dung so với views.**

## 6. Kiểm chứng

Tạo 3–5 ảnh thử bằng công cụ của bạn, đặt cạnh frame của #6. Chỉnh prompt đến khi đạt chất lượng tương đương, rồi mới làm video.

## Lưu ý

- Nên tạo **gương mặt và tên nhân vật riêng**: dùng lại công thức (phong cách, ánh sáng, góc máy, nội dung) nhưng không sao chép mặt hay tên của Nâu Chảnh / Khổng Yên Quỳnh. Làm vậy tránh bị report vì đạo nội dung và giúp kênh có bản sắc riêng.
- Nhân vật phải trông rõ là người trưởng thành (18+). Nội dung đồng phục học sinh thì giữ ở mức trong sáng, không gợi dục. Gắn nhãn nội dung AI theo chính sách của Facebook/TikTok.
