# Bước 3 — Phân tích sâu #6 và #4 (kèm 10 video gần nhất)

- Ảnh bằng chứng: `reference/nauchanh_reels/analysis/compare/b3_*.jpg`
- Số liệu chuyển động: `analysis/motion.csv`
- Script: `tools/analysis_scripts/`

## 1. Cấu trúc một video

| | #6 (17s) | #4 (21s) |
|---|---|---|
| Clip 1 | 0–3.8s: ngồi trên cỏ | 0–7.2s: ngồi bậc thềm |
| Clip 2 | 3.8–16s: đứng tựa lưng | 8.5–19s: đứng cạnh cột |
| Ảnh gốc | **2 ảnh khác nhau** (khác tư thế) | **2 ảnh khác nhau** (khác tư thế) |
| Giữ nguyên giữa 2 ảnh | mặt, tóc, đồ, cảnh, ánh sáng | mặt, tóc, đồ, cảnh, ánh sáng |
| Chi tiết bị lệch | logo áo khác nhau: c1 có số 10, c2 không có | kẹp tóc, búi hơi khác |

→ **Mỗi video gồm 1 bối cảnh, 2 ảnh gốc khác tư thế, mỗi ảnh cho chuyển động thành 1 clip.**

Để làm được 2 ảnh vẫn giống nhau như vậy, họ phải dùng model tạo ảnh có thể *sửa ảnh dựa trên ảnh tham chiếu* ("giữ nguyên người, đồ, cảnh, chỉ đổi tư thế"). Kiểu lệch nhỏ ở logo áo là đặc trưng của loại model này.

## 2. Chuyển động

- **Giai đoạn test (#99–94): chuyển động mạnh** (chỉ số trung vị 10.2), ví dụ nhảy, vẫy tay.
- **Từ #93 trở đi: chuyển động nhẹ** (chỉ số trung vị khoảng 3). Chỉ có lắc lư qua lại, nghiêng đầu, cười, chớp mắt, tóc bay nhẹ. Camera gần như đứng yên.
- Mức chuyển động **không ảnh hưởng views** (nhẹ: 13.5K, mạnh: 14K). Nhưng chuyển động nhẹ **ít lỗi hơn hẳn**: mặt không bị trôi, tay chân không méo. Ở #6, mặt từ 5.7s đến 14.5s vẫn giữ nguyên (xem `b3_chuyen_dong_006.jpg`).
- **Clip dài 11–20s:** clip chính của #6 dài 11s nhưng các tư thế lặp đi lặp lại theo chu kỳ (khung 6.5s ≈ 9.7s). Có hai khả năng: (a) clip ngắn được phát xuôi rồi phát ngược (boomerang) hoặc làm chậm; (b) model sinh clip dài với chuyển động lặp. Hiệu ứng zoom theo nhịp nhạc làm phép đo bị nhiễu nên chưa chứng minh chắc được. **Cách làm lại:** tạo 1 clip 5–10s chuyển động nhẹ, rồi làm chậm 0.7–0.8 lần và/hoặc thêm 1 đoạn phát ngược trong CapCut là đủ dài 12–14s.
- **Tốc độ khung hình:** #93, #87, #95 và một vài clip khác cứ 5 khung có 1 khung trùng. Nghĩa là nguồn 24fps đã được chuyển lên 30fps. Phần lớn video còn lại có nguồn 30fps (hoặc đã được nội suy). Có thể họ đã đổi công cụ video một lần quanh #93.

## 3. Chất ảnh khi zoom 100%

- **Độ phân giải thật:** thu nhỏ xuống 720p rồi phóng lại gần như không mất chi tiết (PSNR 37–46 dB) → video có chi tiết thật khoảng 720p, sau đó được upscale lên 1080p. Video gần đây (#6, #4, #8: 37–38 dB) có *nhiều chi tiết hơn* video cũ (#30, #77, #50: 43–46 dB) → đã nâng cấp model hoặc bộ upscale.
- **Da:** mịn, không thấy lỗ chân lông, có độ bóng nhẹ, nhìn như ảnh đã qua filter làm đẹp. Đây chính là cái "đẹp" mà khán giả Việt Nam thích. Không phải da thật kiểu nhiếp ảnh.
- **#6 (gương mặt Douyin):** mặt V-line, da trắng sứ, má hồng đậm trên gò má, lens xám xanh, eyeliner kéo dài, son đỏ hồng tán gradient. Tóc ash xoăn sóng lớn, sợi tóc rõ. Khuyên tròn.
- **#4 (kiểu ảnh thật):** cũng là gương mặt đẹp kiểu Douyin nhưng makeup nhẹ hơn, lens nâu, son đỏ cam, cười lộ răng tự nhiên. **Nắng xiên thật** đổ bóng cứng lên tường, bối cảnh trường cấp 3 Việt Nam thật (tường vàng, cột ốp gạch đỏ, cửa sổ song sắt, cột ăng-ten). Đây là điều khiến #4 "trông như thật".
- **Chi tiết dễ lỗi:**
  - Ngón chân trong dép ở #6 hơi méo nhưng chấp nhận được.
  - Logo trường trên áo #4 ("TRƯỜNG THPT…", "ĐOÀN TN") có chữ tiếng Việt *gần đọc được* → model vẽ chữ khá tốt.
  - Tay trong khung hình ít khi bị lỗi rõ.
- **Ánh sáng:** cả hai đều dùng **nắng thấp (golden hour) chiếu xiên một bên**, có bóng đổ dài. Đây là điểm chung của các video đẹp nhất.

## 4. Hậu kỳ (dấu hiệu CapCut)

- **Hiệu ứng theo nhịp nhạc:** #1 nháy mờ khoảng mỗi 0.4s (`b3_hieu_ung_nhay_001.jpg`), #6 zoom giật nhẹ theo beat.
- Mở video bằng mờ dần ra nét, kết thúc bằng ám sepia rồi mờ dần.
- **Chỉnh màu #6:** cỏ xanh ngả vàng, giảm bão hòa, nâng vùng tối, có vignette và hạt nhiễu → nhìn kiểu phim. **#4** gần như giữ màu tự nhiên, chỉ ấm hơn một chút.
- Bố cục chữ (xem bước 2): watermark 2 tên kiểu serif ở góc trên trái, hook ở giữa, lời bài hát chữ in hoa mảnh ở dưới.

## 5. So sánh #6 với #4: nên lấy gì từ mỗi video

| Yếu tố | Lấy từ #6 | Lấy từ #4 |
|---|---|---|
| Độ sắc nét, chi tiết tóc | ✔ | |
| Makeup | Má hồng và lens (giảm bớt độ đậm) | Son, nụ cười tự nhiên |
| Ánh sáng | Golden hour chiếu xiên | Golden hour chiếu xiên |
| Bối cảnh | | ✔ Trường học Việt Nam thật |
| Trang phục | | ✔ Đồng phục, áo dài |
| Chỉnh màu | Nhẹ tay, chỉ thêm grain và vignette | ✔ Màu gần tự nhiên |
| Chuyển động | ✔ Lắc nhẹ, cười, nghiêng đầu | ✔ |

## 6. Giả thuyết sơ bộ về công cụ (sẽ kiểm chứng ở bước 4)

| Khâu | Bằng chứng | Hướng nghi ngờ |
|---|---|---|
| Tạo ảnh | 2 ảnh cùng người, đồ, cảnh nhưng khác tư thế. Chữ tiếng Việt trên áo gần đọc được. Gương mặt Douyin rất đặc trưng | Model **sửa ảnh dựa trên ảnh tham chiếu**, thiên về thẩm mỹ châu Á: nhóm Seedream/Dreamina, Nano Banana (Gemini), GPT Image, Flux Kontext, Qwen Image Edit |
| Giữ mặt cố định | Mặt chỉ giống ở mức vừa phải giữa các video, nhưng giống hệt trong cùng một video | Dùng ảnh tham chiếu theo từng đợt, **không** train LoRA |
| Tạo video | Chuyển động nhẹ, mặt rất ổn định. Có giai đoạn nguồn 24fps, sau đó 30fps. Chi tiết thật khoảng 720p | Model image-to-video đời mới: Kling, Hailuo, Seedance, Veo, Wan… |
| Hậu kỳ | Hiệu ứng theo beat, mờ/sepia, font, lời bài hát | CapCut (gần như chắc chắn) |
