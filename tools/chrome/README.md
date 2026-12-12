# Mẫu CapCut web (bản chép)

Bản chép từ `docs/scripts/chrome/` của thư mục `tiktok` (bản gốc ở đó; sửa ở bản gốc rồi chép lại).

- `18_capcut_template.txt`: phiên Claude con mở 1 mẫu CapCut web, nạp 3 ảnh vào 3 slot, xuất video.
- `_common.txt`: luật chung ghép vào đầu mọi prompt.
- `run_chrome.sh`: chạy prompt bằng `claude.exe --chrome` (model sonnet).

```bash
bash run_chrome.sh 18_capcut_template.txt URL=<link mẫu> P1=<ảnh 1> P2=<ảnh 2> P3=<ảnh 3> < /dev/null
python ../finish.py <video CapCut xuất ra> <ra.mp4> --hook "Chọn Linh\nhay Duyên nè" --names "Mỹ Linh|Mỹ Duyên"
```

Kết quả thử 12/12/2026: mẫu "[3] Beat 3 Ảnh" chạy được. Bản miễn phí xuất 720p, có nhạc của mẫu, không end card. File về `Downloads\tiktok\<số dự án>.mp4`.
