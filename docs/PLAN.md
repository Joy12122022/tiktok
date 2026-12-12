# Plan kênh "Thời trang nữ" (cặp chị em AI), bản chỉ dùng ảnh

Cập nhật 12/12/2026 theo quyết định của Joy: **chỉ tạo ảnh, không làm video AI**. Plan phân tích cũ: [nauchanh_plan.md](nauchanh_plan.md). Nhật ký: [nauchanh_progress.md](nauchanh_progress.md).

## Mục tiêu trước mắt

**Tăng lượt xem và follow** trên FB Reels và TikTok. Chưa kiếm tiền, chưa gắn link.
Mốc đo sau 30 bài: views trung vị ≥ 10K/bài, ít nhất 1 bài ≥ 100K.

## Quy trình 1 bài

| Bước | Việc | Ai | Công cụ |
|---|---|---|---|
| 1 | Chọn 1 cảnh trong `CANH.md` (bối cảnh, trang phục, 3 tư thế, prompt dán sẵn) | Claude | — |
| 2 | **Ảnh 1:** đính kèm `characters/AB_ref.jpg` (A và B ghép cạnh nhau) + prompt cảnh, tỉ lệ 9:16 | Claude chạy tự động, hoặc Joy | Gemini (Nano Banana) |
| 3 | **Ảnh 2, 3:** trong cùng cuộc chat, "giữ nguyên người, đồ, cảnh, ánh sáng, chỉ đổi tư thế" | như trên | Gemini |
| 4 | Kiểm ảnh: đúng mặt A/B, tay chân, chữ trên áo, không gợi cảm | Claude | — |
| 5 | **Dựng trong CapCut** (khung ở mục dưới), xuất 1080×1920 | Joy | CapCut |
| 6 | Đăng FB Reels + TikTok, bật nhãn nội dung AI, gắn nhạc hot trong app | Joy | app |
| 7 | Ghi views 24 h / 72 h vào `KET_QUA.csv` | Joy gửi số, Claude ghi | — |

Claude chuẩn bị sẵn caption, hook và hashtag cho từng bài trong `DANG_BAI.md`.

## Khung dựng CapCut (dài 15–18 s)

- **3 ảnh × 5–6 s.** Mỗi ảnh **zoom chậm vào khoảng 110%** (keyframe đầu 100%, cuối 110%). Ảnh có chuyển động nhẹ, đồng thời **logo Gemini ở góc dưới phải bị đẩy ra ngoài khung**. Nếu logo vẫn còn thấy: phóng sẵn 112% hoặc dùng "Xóa đối tượng" của CapCut.
- Chuyển ảnh theo nhịp nhạc (cắt hoặc nháy trắng 0.2 s). Mở bằng mờ dần ra nét, kết bằng ám sepia rồi mờ dần.
- **Hook** giữa màn hình, chữ serif trắng có đổ bóng, hiện từ 0 s. **Watermark 2 tên** góc trên trái, chữ nhỏ.
- **Vùng an toàn:** mọi chữ nằm trong y 160–1420 và x < 940. Phía dưới bị tên kênh, caption và nút che.
- Lưu thành **template CapCut** sau bài đầu tiên, các bài sau chỉ cần thay ảnh và hook.
- TikTok có thể đăng thêm dạng **bài ảnh (photo mode)**: 3 ảnh + nhạc, không cần dựng.

## Lịch làm

| Thời gian | Việc |
|---|---|
| 12–14/12 | Claude: ghép `AB_ref.jpg`, viết `CANH.md` (20 cảnh), `HOOK.md` (50 câu), đặt 5 phương án tên. Joy chọn tên. Làm **bài mẫu số 1**, Joy dựng CapCut và lưu template |
| 15–18/12 | Tạo trang FB và TikTok mới. Làm sẵn ảnh cho 7 bài |
| 19/12–8/1 | Đăng **1 bài/ngày, 20:00**, cả FB và TikTok. Tỉ lệ cảnh: 60% sơ mi/áo dài, 20% áo Đoàn/đồ thể dục, 20% thời trang |
| hằng tuần | Claude so views theo nhóm cảnh và hook, bỏ những gì không ăn, nhân bản những gì ăn |
| từ 9/1 | Đạt mốc thì lên 2 bài/ngày và tính chuyện kiếm tiền |

## Nội dung (từ phân tích nauchanh)

- **Học đường Việt Nam** kéo views nhất: sơ mi đồng phục, áo dài trắng, áo Đoàn, đồ thể dục. Bối cảnh trường thật: tường vàng, cột gạch đỏ, cửa song sắt, sân trường, nhà xe, căng tin. Có cảnh xe máy ban đêm (giống #62, 144K).
- **Nắng chiều chiếu xiên**, trông như ảnh điện thoại thật, chỉnh màu nhẹ.
- **Hook "chị em"** trêu nhau hoặc hỏi người xem, 2–10 chữ, kèm 1 emoji, để kéo bình luận. Không chép nguyên câu của nauchanh.
- Đã phân tích đủ 5 kênh mẫu (12/12). Phương án chi tiết, gồm công thức 1 bài và cách thử 2 tuần: **[PHUONG_AN.md](PHUONG_AN.md)**.

## Quy tắc luôn giữ

- Gương mặt và tên riêng. Không dùng mặt, tên hay video của kênh khác.
- Nhân vật rõ là người trưởng thành (18+). Đồng phục giữ trong sáng: không gợi cảm, không góc máy nhạy cảm.
- **Luôn bật nhãn nội dung AI** khi đăng, kể cả khi đã che logo Gemini: TikTok và FB yêu cầu nhãn này với ảnh người do AI tạo trông như thật, và Gemini vẫn để lại dấu ẩn SynthID trong ảnh.
- Mỗi bài một cảnh mới, không lặp cảnh cũ.
- Repo GitHub public: không đưa ảnh/video của kênh khác lên.
