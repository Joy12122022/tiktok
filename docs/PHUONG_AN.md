# Phương án đề xuất: "Cặp chị em học đường", bài ảnh edit (12/12/2026)

Dựa trên phân tích 5 kênh: [nauchanh_step2.md](nauchanh_step2.md), [maianh_phan_tich.md](maianh_phan_tich.md), [yuiky_phan_tich.md](yuiky_phan_tich.md), [honoka_tomai_phan_tich.md](honoka_tomai_phan_tich.md).

## Một câu

**Nhân vật và nội dung của nauchanh + cách edit ảnh của honoka**: mỗi bài là 3 ảnh Gemini của cặp A/B trong bối cảnh học đường Việt Nam, dựng CapCut thành video 15–18 s có hook "chị em" và lời bài hát Việt chạy chữ.

## Vì sao chọn

- **Học đường + cặp đôi** là nhóm kéo views nhất đã đo được (nauchanh: trung vị 25K, 7/8 video top).
- **Ảnh gần như tĩnh vẫn ăn**: honoka chủ yếu là ảnh/clip gần như đứng yên + lời Việt + hiệu ứng, vẫn trung vị 11K, đỉnh 28K. Không cần làm video AI.
- **Nhân vật cố định mới ra follow**: 3 kênh không có nhân vật (honoka, tomai, yuiky) có views nhưng không có bản sắc. Mục tiêu của mình là follow, nên cần A và B nhận ra ngay.
- **Rẻ và nhanh:** 3 ảnh Gemini + 1 template CapCut, khoảng 20–30 phút/bài.
- **An toàn:** tự tạo 100%, không gợi cảm, không đăng lại của ai. Không bị gỡ vì bản quyền như 3 kênh gom.

## Công thức 1 bài

| Phần | Cách làm | Học từ |
|---|---|---|
| Nhân vật | Mỹ Linh (A: búi, khuyên tròn bạc) + Mỹ Duyên (B: tóc nâu xoăn, khuyên ngọc trai). Hai món này có trong mọi ảnh | nauchanh, maianh |
| Bối cảnh | Trường học Việt Nam: hành lang tường vàng, bậc thềm, cột gạch đỏ, sân cờ, nhà xe, căng tin. Cứ 3 bài thì 1 bài quay lại **bối cảnh "nhà"** (bậc thềm cột đỏ) | nauchanh, maianh |
| Trang phục | Áo dài trắng, sơ mi đồng phục, áo Đoàn xanh, đồ thể dục. Màu nổi chiếm phần lớn ảnh đầu | nauchanh, yuiky |
| Ánh sáng | Nắng chiều chiếu xiên, kiểu ảnh điện thoại thật | nauchanh |
| 3 ảnh | Ảnh 1: cả hai, toàn thân, trang phục rõ. Ảnh 2: tương tác (trêu nhau, tựa vai). Ảnh 3: cận mặt, nhìn camera | nauchanh |
| Dựng | Mỗi ảnh 5–6 s, zoom chậm 100→110% (đẩy logo Gemini ra khung). Mở mờ dần, cắt theo nhịp, 1 lần chuyển đen trắng hoặc chia 4 ô, kết sepia | honoka, nauchanh |
| Chữ | Watermark 2 tên góc trên trái. **Hook** 0–3 s giữa màn hình. Sau đó **lời bài hát Việt** chạy theo nhạc. Tất cả trong y 160–1420, x < 940 | nauchanh, honoka |
| Nhạc | Nhạc Việt đang trend trên Reels/TikTok, gắn trong app | honoka |
| Caption | 1 câu hỏi kéo bình luận ("Chọn cô nào nè?") + 3–4 hashtag. Bật nhãn AI | nauchanh |

Kiểu edit theo trend CapCut (beat giật / dreamy lời Việt / ngày ấy vs bây giờ): xem [TREND_CAPCUT.md](TREND_CAPCUT.md).

## Thử 2 tuần (14 bài, 1 bài/ngày lúc 20:00, FB Reels + TikTok)

- Tuần 1: 7 bài, 7 bối cảnh/trang phục khác nhau. Một nửa dùng **hook giữa màn hình suốt bài** (kiểu nauchanh), một nửa dùng **hook 3 s rồi lời bài hát** (kiểu honoka).
- Tuần 2: dồn vào kiểu chữ và trang phục thắng ở tuần 1.
- Ghi views 24 h, 72 h, follow mới vào `KET_QUA.csv`.

**Mốc sau 14 bài:** views trung vị ≥ 5K và có ít nhất 1 bài ≥ 30K → giữ công thức, lên 2 bài/ngày. Không đạt → đổi bối cảnh/trang phục trước, đổi nhân vật sau cùng.

## Việc cần chuẩn bị

1. ✅ Tên nhân vật (Joy chốt 12/12): **A (búi) = Mỹ Linh**, **B (xõa) = Mỹ Duyên**. Watermark: `Mỹ Linh` / `Mỹ Duyên`.
   - ✅ Tính cách (Joy 13/12): **Linh vui vẻ, dễ thương** (cười tươi, nháy mắt, chu môi, giơ tay chữ V); **Duyên lạnh lùng, sang chảnh** (mặt điềm tĩnh, cười nửa miệng, cằm hơi nâng, dáng thẳng, không cười to). Ghép vào mọi prompt qua `MOOD` trong `tools/canh_data.py`. Hook và caption nên khai thác sự đối lập này.
   - ✅ Trang phục đi chơi (Joy 13/12): theo kiểu Gen Z bây giờ, không mặc đồ "già" (cardigan, váy midi, váy linen dài). Thỉnh thoảng có áo/đầm cúp ngực khi đi cà phê. Nhân vật luôn là người lớn ~22 tuổi; ảnh không gợi dục, không tập trung vào ngực. Đồ học sinh chỉ dùng cho cảnh trường học.
2. ✅ [CANH.md](CANH.md): 20 cảnh có prompt dán sẵn (sinh từ `tools/canh_data.py`).
3. ✅ [HOOK.md](HOOK.md): 50 câu hook chị em.
4. Template CapCut từ bài 1 (Joy).
5. **Tài khoản Gemini riêng cho kênh này** để không hết hạn mức giữa chừng.

## Không làm

- Không gợi cảm, không cosplay hở như maianh, honoka, tomai, yuiky.
- Không đăng lại hay ghép mặt lên video/ảnh của người khác.
- Không dùng tên, mặt hay câu hook nguyên văn của nauchanh.
