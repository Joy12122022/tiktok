# maianh_reels: họ giữ gương mặt bằng cách nào (12/12/2026)

Dữ liệu: 159 reel, views trung vị 7.3K, cao nhất 154K. Đã xem 5 video top (1 khung/giây) và so khung hình của 5 video khác nhau.

## Kết luận: không phải ghép mặt, mà là nhân vật AI hoàn toàn

| Dấu hiệu | Thấy gì | Ý nghĩa |
|---|---|---|
| Phòng "cửa gỗ tối + tường đá" lặp lại ở nhiều video | Vân đá **khác nhau** giữa các video | Không phải phòng thật. Mỗi lần AI vẽ lại cùng một mô tả bối cảnh |
| Video ngoài phố (top40, giống phố Tràng Tiền) | Chữ trên biển hiệu bị méo ("EN PHO…") | Lỗi chữ đặc trưng của AI |
| Mặt, kính gọng mảnh, dây chuyền cỏ 4 lá đen, tóc búi thấp | Giữ giống nhau ở mọi video | Có bộ ảnh tham chiếu nhân vật cố định |
| Độ phân giải 1440×2560 hoặc 1312×2332, dài 10–20 s | Kích thước lẻ | Xuất từ AI rồi upscale lên 2K |
| Nhảy, quay lưng rồi quay lại, hát nhép | Động tác phức tạp, tự nhiên | Image-to-video đời mới, có thể dùng **video nhảy mẫu để điều khiển động tác** (motion control) |

## Quy trình đoán được

1. **Bộ ảnh nhân vật cố định:** mặt, kính, dây chuyền, kiểu tóc. Giống cách mình đã làm A_final / B_final.
2. **Ảnh gốc mỗi video:** đính kèm ảnh nhân vật + prompt "mặc [bộ đồ mới], đứng trước cửa gỗ tối cạnh tường đá marble". Bối cảnh cố định thành thương hiệu. Công cụ hợp: Nano Banana, Seedream.
3. **Cho chuyển động:** image-to-video bằng Kling, Seedance hoặc Grok, prompt "nhảy theo trend". Hoặc dùng chế độ motion control: đưa ảnh nhân vật + 1 video nhảy mẫu, nhân vật làm theo động tác (Kling Motion Control, Wan Animate, Viggle).
4. **Hậu kỳ:** upscale 2K, nhạc trend.

## Bài học cho kênh mình (bản chỉ dùng ảnh)

- **Đồ vật nhận diện cố định** quan trọng không kém gương mặt: maianh luôn có kính và dây chuyền. Nên cho A và B mỗi người 1–2 món cố định (ví dụ A luôn đeo khuyên tròn bạc và kẹp tóc, B luôn đeo khuyên ngọc trai) và ghi vào mọi prompt.
- **1 bối cảnh "nhà"** lặp lại xen với bối cảnh mới giúp người xem nhận ra kênh ngay từ khung đầu.
- Không học phần trang phục gợi cảm của maianh.

## Lưu ý

- Không ghép mặt lên video của người thật (deepfake). Nếu sau này dùng motion control, chỉ lấy động tác từ video mình có quyền dùng, và luôn gắn nhãn AI.
