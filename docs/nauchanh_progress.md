# Tiến độ: phân tích nauchanh_reels → tạo mẫu AI riêng

Cập nhật lần cuối: 2026-12-08

**Mục tiêu:** đi thẳng tới một mẫu AI đẹp như video #6, nội dung kéo views như #4, mà không phải thử vòng vo như kênh gốc.

> **Từ 12/12/2026, plan làm tiếp nằm ở [PLAN.md](PLAN.md)** Joy chốt hướng **chỉ dùng ảnh**: 2–3 ảnh Gemini → dựng CapCut → đăng FB Reels + TikTok, mục tiêu trước mắt là views và follow. Các bước video AI (Grok, Veo, Seedance) bên dưới tạm dừng.

**Tài liệu liên quan:**
- Plan tổng: [nauchanh_plan.md](nauchanh_plan.md)
- Báo cáo bước 2: [nauchanh_step2.md](nauchanh_step2.md)
- Dữ liệu: `reference/nauchanh_reels/analysis/`
- Script: `tools/extract_reels.py`

## Quyết định đã chốt

| Ngày | Quyết định |
|---|---|
| 2026-12-08 | Tạo **gương mặt và tên nhân vật riêng**. Chỉ học theo công thức, không sao chép mặt hay tên Nâu Chảnh / Khổng Yên Quỳnh |
| 2026-12-08 | Hình đẹp như #6 + nội dung và độ thật như #4 (học đường Việt Nam, kiểu ảnh chụp điện thoại thật) |
| 2026-12-08 | Định dạng: cặp đôi hai kiểu tóc tương phản (búi / xõa), watermark tên, hook "chị em" |
| 2026-12-12 | Tên nhân vật: **A (búi) = Mỹ Linh, B (xõa) = Mỹ Duyên** |
| 2026-12-08 | Tránh: nội dung gợi cảm, phong cách búp bê, video một mình không có câu chuyện. Nhân vật phải rõ là người trưởng thành (18+) |

## Các bước

- [x] **0. Khảo sát nhanh.** Xem contact sheet 99 thumbnail và video #6. Xác nhận 5 giai đoạn của kênh.
- [x] **1. Trích xuất dữ liệu.** Gồm `meta.csv`, `clips.csv`, `NNN/` (sheet, khung hình đầu/nét nhất/cuối của mỗi clip, audio) và 4 ảnh `overview_*.jpg`.
  - Chưa làm: tự đọc chữ trên video (OCR), nhận diện tên bài nhạc.
- [x] **2. Phân tích theo giai đoạn.** Xem `nauchanh_step2.md`, `tags.csv`, `compare/`.
  - Kết quả chính: học đường có views trung vị 25K, gấp khoảng 2.5 lần thời trang và thể thao. Trong 10 video gần nhất, #6 (tóc ash, đồ thể thao) thuộc nhóm views thấp, còn #4 (tóc đen, sơ mi) đạt 93K.
- [x] **3. Phân tích sâu #6 và #4.** Xem `nauchanh_step3.md`.
  - [x] Chuyển động: giai đoạn test chuyển động mạnh, từ #93 chỉ lắc nhẹ. Mặt không bị trôi trong clip
  - [x] Zoom 100%: da mịn kiểu filter làm đẹp, nắng golden hour chiếu xiên, chữ tiếng Việt trên áo gần đọc được
  - [x] Clip khoảng 13s: tư thế lặp theo chu kỳ, có thể là boomerang hoặc làm chậm (chưa chứng minh chắc). Cách làm lại: clip 5–10s rồi làm chậm hoặc phát ngược
  - [x] 2 clip = 2 ảnh gốc khác tư thế, cùng người, đồ, cảnh → model sửa ảnh dựa trên ảnh tham chiếu
  - [x] Upscale: chi tiết thật khoảng 720p, phóng lên 1080p. Video gần đây sắc nét hơn
  - [x] Lấy độ nét và makeup của #6, bối cảnh, trang phục và màu tự nhiên của #4
- [ ] **4. Dựng lại quy trình sản xuất.** Bộ prompt đã sẵn ở `nauchanh_step4_testkit.md`. Bản HTML có nút Copy: `nauchanh_step4_testkit.html` (bản online: https://claude.ai/artifact/AqsXh4rnbNKphPHu5x4XLc). **Chờ bạn chạy** trên hệ Gemini (Nano Banana 2 + Omni Flash/Veo) và hệ Grok (Grok Imagine), rồi lưu kết quả vào `tests/<công cụ>/`. Giả thuyết về công cụ tạo ảnh, cách giữ mặt cố định, công cụ làm video, hậu kỳ. Mỗi giả thuyết kèm bằng chứng và cách kiểm chứng.
- [ ] **5. Sản phẩm cuối.**
  - [ ] Hồ sơ nhân vật riêng cho 2 nhân vật (mặt, tóc, makeup, tủ đồ, tên)
  - [ ] Mẫu prompt ảnh, prompt chuyển động và negative prompt. ⚠ Cần biết bạn dùng công cụ nào
  - [ ] Danh sách cảnh quay chuẩn (góc máy, tư thế, bối cảnh học đường)
  - [ ] Thư viện hook "chị em" và quy trình hậu kỳ (bố cục chữ, nhạc, hiệu ứng, video 20s gồm 2 clip)
  - [ ] Checklist kiểm tra lỗi trước khi đăng
- [ ] **6. Kiểm chứng.** Tạo 3–5 ảnh thử, đặt cạnh khung hình của #6 và #4, chỉnh prompt đến khi đạt.

## Câu hỏi đang chờ bạn trả lời

- ~~Bạn dùng công cụ AI nào?~~ Bạn chưa có công cụ. Đã đề xuất bộ công cụ ở `nauchanh_toolstack.md` (Dreamina: Seedream + Seedance, kèm Nano Banana 2, Kling 3.0, CapCut). **Chờ bạn xác nhận** và cho biết: ngân sách mỗi tháng, số video mỗi tuần.

## Nhật ký

- **2026-12-08:** Lập plan. Làm xong bước 0, 1, 2. Sửa script vì cách chọn khung nét ban đầu lấy nhầm đoạn hiệu ứng mờ.
- **2026-12-08:** Bạn đã tạo ref sheet v1 cho A và B (lưu ở `characters/A/v1`, `characters/B/v1`). Nhận xét: mặt giống nhau ở cả 3 góc, da thật, nhưng mặt tròn kiểu cô gái bình thường, chưa đạt kiểu Douyin như #6. B trông già hơn 22. Đã viết prompt nhân vật bản 2 và prompt nâng cấp từ v1 (trong trang HTML).
- **2026-12-08:** Ref v2: **A v2 đạt** (`characters/A/v2/A_v2.jpg`, đã có kiểu Douyin). B v2a/v2b vẫn trông khoảng 26–28 tuổi, mặt dưới rộng. Đã thêm prompt "B theo phong cách A" (dùng A v2 làm mẫu phong cách).
- **2026-12-08:** **Chốt nhân vật:** A = `characters/A_final.jpg` (v2), B = `characters/B_final.jpg` (v3, làm bằng prompt "B theo phong cách A"). Lưu ý: bản `woman_b_douyin_refined_sheet` đầu tiên bị lỗi, ảnh toàn thân là A, vì model đã bê luôn người trong ảnh mẫu phong cách. Ở bước 2, cần kiểm tra ảnh ref bối cảnh và tư thế có bị "lây" người sang kết quả không.
- **2026-12-08:** Bước 4, ảnh gốc ngồi trên **Grok** (3 bản, bạn chọn v2 = `tests/grok/goc1_ngoi.jpg`). Đúng người A/B, đúng đồ và bối cảnh, tay không lỗi. Ánh sáng phẳng, chưa có golden hour. Tư thế hai cô cùng nhìn camera nên hơi cứng. Logo áo là huy hiệu kiểu Tây. Điểm: Douyin 4, giống ảnh thật 3, giữ người 4.5, logo 3, tay 5. Đã thêm prompt "Sửa ánh sáng + tư thế tự nhiên".
- **2026-12-08:** Grok: ảnh gốc đứng (`tests/grok/goc2_dung.jpg`) giữ đúng người, đồ và cảnh so với ảnh ngồi → **khả năng quan trọng nhất đạt**. Clip 1 (`tests/grok/clip1_ngoi.mp4`): 6s, 24fps, **chỉ 480x848**, mặt không trôi, có chu môi đúng prompt. Chuyển động rất nhẹ (0.39, nauchanh khoảng 3 nhưng có cộng hiệu ứng). Âm thanh gần như im lặng. Video được làm từ ảnh v2 chưa sửa ánh sáng.
- **2026-12-08:** Xong bước 3. Thêm `analysis/motion.csv` và `tools/analysis_scripts/`. Phát hiện cách làm "1 bối cảnh, 2 ảnh gốc khác tư thế", nguồn video chỉ khoảng 720p rồi upscale, và hiệu ứng CapCut theo nhịp nhạc.
