# Quy trình làm 1 bài (tự động) – Cặp chị em Mỹ Linh & Mỹ Duyên

Cập nhật 12/12/2026. Khi Joy nói "làm tiếp N bài", Claude làm đúng các bước dưới, **không hỏi lại**, chỉ dừng khi gặp lỗi ở mục "Dừng khi".

Mỗi bài gồm 3 ảnh Gemini, 1 mẫu CapCut web (mỗi bài **một mẫu khác nhau**), hook và tên chèn lên video, nhạc chọn khi đăng. Joy tự đăng.

## 0. Chuẩn bị
1. Chọn cảnh tiếp theo theo `ORDER` trong `tools/canh_data.py`, bỏ các cảnh đã có trong `tools/bai_data.py`.
2. Thêm bài vào `tools/bai_data.py` với các trường:
   - `canh`, `ngay` (`DD_MM`), `gio` (20:00).
   - `mau`: link mẫu CapCut **3 ảnh**, chưa dùng ở bài nào. Mẫu 1 ô ảnh không dùng được.
   - `hook`: lấy từ `docs/HOOK.md`, dòng chưa dùng. Trên video không dùng emoji.
   - `tiktok`, `fb`: caption. **Không ghi "Ảnh tạo bằng AI"** và không ghi giá.
   - `nhac`: tên bài + ca sĩ, nhạc Việt hợp không khí cảnh. Mỗi bài một bài nhạc khác nhau.
3. Viết prompt: `python tools/gen_canh.py <số cảnh> bNN`, ra `bai/bNN/p1.txt` và `p23.txt`.

## 1. Ảnh Gemini (tài khoản tuyenle410, `gemini.google.com/u/3`)
Chạy từ thư mục `docs/scripts/chrome/` của `tiktok`, bằng Bash tool và `run_in_background`, không dùng `&`:
```bash
bash run_chrome.sh 7_gemini_image.txt N=2 'REF=thoi_trang_nu\characters\AB_ref.jpg' OUT=ttn_p1_ PROMPTS=@<file p1 gộp 2 bài> < /dev/null
bash run_chrome.sh 7_gemini_image.txt N=2 'REF=thoi_trang_nu\bai\bNN\img\1.png' OUT=ttn_bNN_ PROMPTS=@../../../thoi_trang_nu/bai/bNN/p23.txt < /dev/null
```
- Chạy **tối đa 2 tab một lần**, và chỉ một lượt Gemini một lúc. Nhiều hơn sẽ gặp lỗi đính kèm hoặc CAPTCHA.
- Ảnh về `Downloads\tiktok\<OUT><k>.png`. Kiểm từng ảnh có đủ **1530×2720** không. Ảnh 576×1024 là bản xem trước, phải tải lại.
- **Xem từng ảnh trước khi dùng.** Các lỗi đã gặp:
  - kiến trúc gãy (cột lệch);
  - người bị cắt ngang và có dải nền trống;
  - gầm bàn trống, không thấy chân;
  - tải nhầm ảnh tham chiếu.

  Ảnh lỗi thì viết `bai/bNN/p3_fix.txt` (N=1) để tạo lại. Ảnh lỗi cũ giữ lại với tên `*_loi_*.png`.
- Ảnh đạt thì chép (không di chuyển) vào `bai/bNN/img/1.png`, `2.png`, `3.png`.

## 2. Cắt logo Gemini
`python tools/pack.py cc bNN` tạo `img/1..3_cc.jpg` (1080×1920, đã bỏ logo).

## 3. CapCut web
```bash
bash run_chrome.sh 18_capcut_template.txt 'URL=<mau>' 'P1=thoi_trang_nu\bai\bNN\img\1_cc.jpg' 'P2=...\2_cc.jpg' 'P3=...\3_cc.jpg' < /dev/null
```
- Chỉ chạy **một lượt CapCut một lúc**, vì tên file xuất theo phút có thể trùng.
- File xuất về `Downloads\tiktok\<YYYYMMDDHHMM>.mp4`, thường có thêm bản `(1)`. Lấy file mới nhất và kiểm tra 1080×1920, có âm thanh.
- Editor mẫu có thể tải chậm 2–4 phút (template 18 đã chờ đủ). **Mẫu nào lỗi (kẹt "Đang tải…", "Lỗi máy chủ", không có 3 ô ảnh) thì đổi ngay sang mẫu 3 ảnh khác, không chờ, không hỏi Joy** (Joy 13/12). Ghi mẫu lỗi vào comment trong `bai_data.py` để không dùng lại.
- Mẫu đã chạy tốt: 7134535957277101313, 7123992034213481730, 7142640502049934593, 7159038621411020033, 7119670846171516162, 7118493806659505410, 7205912365819284737.
- Mẫu lỗi, không dùng: 7116726378795388161 (3 ảnh – thanh xuân), 7548311726597442869, 7632581841152707841, 7644148485050076437 (KỈ YẾU), 6996052119962799362 (chỉ 1 ô ảnh), 7337132320710839560 (chặn khu vực VN), 7278508346133482753 (kẹt).
- Tìm mẫu mới: WebSearch `capcut template "3 ảnh"` trên capcut.com, dùng link dạng `https://www.capcut.com/templates/<id>`.

## 4. Hoàn thiện và đóng gói
`python tools/pack.py fin bNN "<đường dẫn mp4 CapCut>"` sẽ:
- dùng `finish.py` để scale 1080p nét, chèn hook (0–3 s) và tên "Mỹ Linh / Mỹ Duyên", giữ nhạc mẫu, ra `out/bNN_final.mp4`;
- tạo `out/ngayDD_MM_baiN/` chỉ gồm:
  - `bNN_final_clean.mp4`: đã xóa toàn bộ metadata, chép nguyên luồng nên không giảm chất lượng;
  - `DANG_BAI.md`: giờ đăng, caption TikTok, caption FB, **nhạc gợi ý**, lưu ý khi đăng.

Sửa caption hoặc nhạc thì chạy `python tools/pack.py pk bNN` để đóng gói lại.

Xem 1 dải khung hình của video cuối (ffmpeg `tile`) để kiểm hook, tên, không có end card hay watermark.

## 5. Báo Joy
Báo theo bảng: bài, ngày đăng, đường dẫn thư mục đăng, tên nhạc. Đánh dấu hook đã dùng trong `docs/HOOK.md`.

## Dừng khi
- Gemini hiện CAPTCHA (`google.com/sorry`) hoặc báo hết lượt: **không vượt CAPTCHA**, báo Joy giải tay hoặc chờ.
- CapCut đòi đăng nhập, trả phí, mở app, hoặc lỗi máy chủ kéo dài.
- Tab bị kẹt hộp thoại "Rời trang?": nhờ Joy đóng tay.

## Luật nội dung
Hai nhân vật là người lớn khoảng 22 tuổi. Nội dung lành mạnh, không gợi cảm. Không dùng tên, mặt hay hook của kênh khác. Không reupload. Khi đăng luôn bật nhãn AI của nền tảng. Metadata đã xóa không thay được nhãn này.
