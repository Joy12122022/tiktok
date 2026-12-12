# Bộ công cụ đề xuất cho mẫu AI riêng

Ngày lập: 2026-12-08. Giá lấy từ các bài tổng hợp tháng 11/2026 và **thay đổi thường xuyên**. Kiểm tra lại trang giá chính thức trước khi mua.

## Yêu cầu rút ra từ bước 2–3

| Yêu cầu | Lý do |
|---|---|
| Sửa ảnh dựa trên **nhiều ảnh tham chiếu** (giữ người, đồ, cảnh, chỉ đổi tư thế) | Mỗi video cần 2 ảnh gốc giống nhau (bước 3, mục 1) |
| Thẩm mỹ châu Á / Douyin sẵn có | Gương mặt kiểu #6 và #4 |
| Vẽ được chữ tiếng Việt trên áo (logo trường, "ĐOÀN TN") | Bối cảnh học đường Việt Nam |
| Image-to-video chuyển động nhẹ, mặt ổn định, khoảng 720p là đủ | Nguồn của kênh gốc chỉ khoảng 720p rồi upscale |
| Dựng video có hiệu ứng theo beat, chữ, nhạc | Hậu kỳ kiểu CapCut |

## Bộ đề xuất

| Khâu | Công cụ chính | Dự phòng / bổ sung |
|---|---|---|
| **Tạo ảnh nhân vật và bối cảnh** | **Seedream 5.0** (trong Dreamina): gương mặt châu Á đẹp sẵn, nhận đến khoảng 10 ảnh tham chiếu, rẻ khi làm số lượng lớn | **Nano Banana 2** (app Gemini): giữ nhân vật ổn định nhất. Dùng để đổi tư thế, sửa lỗi nhỏ, tạo bộ ảnh tham chiếu |
| **Ảnh → video** | **Seedance 2.x** (cũng trong Dreamina): giữ danh tính nhân vật tốt | **Kling 3.0**: rẻ hơn tính theo giây, chuyển động tự nhiên |
| **Dựng và hậu kỳ** | **CapCut desktop**: hiệu ứng beat, mờ/sepia, font, lời bài hát, upscale | — |
| **Giữ mặt cố định** | Bộ **ảnh tham chiếu nhân vật** (mặt thẳng, góc 3/4, toàn thân) dùng cho mọi lần tạo. **Không cần LoRA hay ComfyUI** | Chỉ cân nhắc LoRA nếu sau này cần mặt giống tuyệt đối |

### Vì sao chọn Dreamina làm trung tâm

- **Một tài khoản dùng được cả 3 khâu** (Seedream, Seedance, CapCut cùng hệ ByteDance), nên dễ học và dễ quản lý chi phí.
- Seedream và Seedance có sẵn thẩm mỹ Douyin. Kênh gốc rất có thể dùng đúng hệ này: gương mặt Douyin, 2 ảnh cùng cảnh, hậu kỳ CapCut. Đây vẫn là giả thuyết, bước 4 sẽ kiểm chứng.
- Có **credit miễn phí hằng ngày** để thử trước khi trả tiền.

## Phương án thay thế: hệ Gemini hoặc hệ Grok (bạn muốn thử, 2026-12-08)

Grok 4.7 và Gemini 4 Neon là **model trò chuyện**, tự chúng không tạo ảnh hay video. Nhưng app của chúng có model tạo hình đi kèm:

| | Hệ Gemini (app Gemini, gói Google AI Pro khoảng $20/tháng) | Hệ Grok (grok.com/imagine) |
|---|---|---|
| Ảnh | **Nano Banana 2** (mặc định) / Nano Banana Pro. Nhiều nguồn đánh giá giữ nhân vật ổn định nhất | **grok-imagine-image-2.0**: sửa ảnh với tối đa 5 ảnh tham chiếu |
| Video | **Gemini Omni Flash** (đứng đầu bảng bình chọn mù arena tháng 11/2026), Veo 3.1 | **grok-imagine-video-1.5**: dài tối đa 15s, 720p/1080p. Có chế độ First frame / Loop / Reference |
| Điểm mạnh với công thức này | Giữ mặt giữa 2 ảnh gốc rất tốt | **Clip 15s liền** → không cần làm chậm hay phát ngược. Có sẵn chế độ Loop |
| Cần kiểm chứng | Gương mặt có ra kiểu Douyin không, hay ra kiểu "Tây hóa" | Chất mặt châu Á, độ ổn định mặt trong 15s |
| Model chat dùng vào việc gì | Gemini 4 Neon: viết hook, lên ý tưởng kịch bản (không bắt buộc) | Grok 4.7: tương tự |

→ Bước 4 sẽ chạy **cùng một bộ prompt** trên hệ Gemini và hệ Grok (thêm Dreamina nếu được), rồi so sánh với #4 và #6. Bộ prompt: `nauchanh_step4_testkit.md`.

## Chi phí ước tính (cần kiểm tra lại)

- Dreamina: Basic **$15/tháng** (khoảng 1,575 credit), Standard **$36/tháng** (khoảng 3,885 credit). Có credit miễn phí mỗi ngày, số lượng tùy quốc gia.
- Seedance 2.5 tốn khoảng 37 credit/giây. Một video gồm 2 clip × 5s ≈ 370 credit, cộng thêm ảnh. **Gói Basic chỉ đủ khoảng 3–4 video/tháng** nếu dùng 2.5. Cách tiết kiệm: dùng Seedance 2.0 hoặc bản Mini, xuất 720p rồi upscale bằng CapCut.
- Kling 3.0 Standard khoảng $0.07/giây → khoảng $0.7 cho 10s video. Rẻ hơn nếu cần đăng mỗi ngày.
- Nano Banana 2 trong app Gemini: có lượt dùng miễn phí. Google AI Pro khoảng $20/tháng nếu cần nhiều hơn.
- **Gợi ý khởi đầu:** dùng gói miễn phí để thử ở bước 4 → nếu đạt thì mua Dreamina Standard ($36), hoặc Basic + Kling theo lượt.

## Quy trình 1 video (bản nháp, hoàn thiện ở bước 5)

1. **Chuẩn bị 1 lần:** bộ ảnh tham chiếu cho 2 nhân vật (Seedream/Nano Banana).
2. **Ảnh gốc 1:** nhân vật A + B + ảnh bối cảnh tham chiếu + prompt (bối cảnh, trang phục, golden hour) → chọn ảnh đẹp nhất.
3. **Ảnh gốc 2:** sửa ảnh 1 thành "giữ nguyên người, đồ, cảnh, đổi tư thế".
4. **2 clip 5s** (Seedance/Kling) với prompt chuyển động nhẹ: lắc lư, cười, nghiêng đầu, tóc bay nhẹ, camera đứng yên.
5. **CapCut:** làm chậm 0.75 lần hoặc nối đoạn phát ngược, mở mờ dần, kết thúc sepia, zoom theo beat, hook, watermark tên, lời bài hát, nhạc hot. Tổng dài khoảng 20s.

## Nguồn tham khảo

- https://www.atlascloud.ai/blog/guides/best-ai-image-editing-models-2026
- https://linocut.ai/blogs/multi-reference-ai-image-models/
- https://chatimg.ai/en/blog/flux-2-vs-gpt-image-2-vs-seedream-vs-nano-banana
- https://openrouter.ai/blog/insights/image-to-video-models-compared/
- https://www.atlascloud.ai/blog/guides/ai-image-to-video-models-compared
- https://www.heygen.com/blog/best-image-to-video-ai-tools
- https://wavespeed.ai/blog/cost-and-billing/dreamina-pricing-2026/
- https://www.zemith.com/nl/learn/dreamina-pricing
- https://dreamina.capcut.com/pricing/dreamina-price
