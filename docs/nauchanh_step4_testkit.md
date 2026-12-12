# Bước 4 — Bộ prompt thử nghiệm (Gemini / Grok / Dreamina)

Mục tiêu: dựng lại **1 video kiểu #4** (trường học Việt Nam, nắng chiều) với **2 nhân vật riêng**, chạy cùng prompt trên từng công cụ rồi so sánh.
Prompt viết bằng tiếng Anh vì model hiểu chính xác hơn. Giải thích tiếng Việt nằm trong ngoặc.

## Nhân vật (bản nháp, bạn đổi tên tùy ý)

Cố ý khác Nâu Chảnh / Khổng Yên Quỳnh: khác màu tóc, có nốt ruồi, có lúm đồng tiền, có mái thưa.

| | **A — "búi"** (tinh nghịch, hay làm mặt chảnh) | **B — "xõa"** (dịu dàng) |
|---|---|---|
| Tóc | Đen, búi cao rối, **mái thưa (see-through bangs)**, vài lọn tóc hai bên mặt | **Nâu hạt dẻ**, dài quá ngực, xoăn sóng lớn, rẽ ngôi lệch |
| Mặt | Mặt trái xoan hơi tròn, mắt to hai mí, **nốt ruồi nhỏ dưới mắt trái** | Mặt V-line, mắt hơi xếch, **lúm đồng tiền** |
| Makeup | Son đỏ cherry tán gradient, má hồng trên gò má, lens nâu | Son hồng đất, má hồng nhẹ, lens xám nâu |
| Phụ kiện | Khuyên tròn nhỏ | Khuyên giọt nước |

## Prompt 1 — Bộ ảnh tham chiếu nhân vật (làm 1 lần cho mỗi nhân vật)

Công cụ: Nano Banana 2 (app Gemini) / Grok Imagine (ảnh) / Seedream.

```
Photorealistic character reference sheet of one Vietnamese woman, age 22.
Three views side by side on a plain light-grey background: front close-up portrait, three-quarter view, full body standing.
Face: soft oval face slightly round, large double-eyelid eyes, small beauty mark under the left eye, natural straight brows.
Hair: black hair in a high messy bun with see-through wispy bangs and loose face-framing strands.
Makeup: Douyin-style, cherry-red gradient lips, rosy blush high on the cheekbones, brown contact lenses, thin eyeliner.
Small silver hoop earrings. Plain white t-shirt and light jeans.
Soft natural daylight, smooth skin with a light beauty filter but still realistic, sharp focus, consistent identity in all three views.
```

Với nhân vật B, đổi các dòng Face / Hair / Makeup:

```
Face: V-line face, slightly upturned almond eyes, cute dimples when smiling.
Hair: long chestnut-brown hair past the chest, big loose waves, side part.
Makeup: dusty-rose gradient lips, light pink blush, grey-brown contact lenses. Small teardrop earrings.
```

→ Chọn bộ ảnh đẹp nhất của mỗi nhân vật, lưu vào `characters/A/` và `characters/B/`. **Từ đây trở đi, lần tạo nào cũng đính kèm 2 bộ ảnh này.**

## Prompt 2 — Ảnh gốc 1 (ngồi)

Đính kèm đúng thứ tự: 1. ảnh A, 2. ảnh B, 3. `refs/3_boi_canh_truong.jpg`, 4. `refs/4_trang_phuc.jpg`, 5. `refs/5_tu_the_ngoi.jpg` (không bắt buộc). Ảnh trong `refs/` cắt từ #4, mặt, watermark và chữ đã được làm mờ.

```
Image 1 is woman A (messy bun), image 2 is woman B (long chestnut waves): keep their faces, hair and makeup exactly.
Image 3 is only a location reference, image 4 is only an outfit reference, image 5 is only a pose and framing reference. Ignore any people, faces or blurred areas in images 3 to 5.
Candid smartphone photo, vertical 9:16.
They sit side by side on the concrete steps of an old Vietnamese school building: pale yellow walls, a pillar covered in glossy red vertical tiles, white windows with iron bars, a bit of blue sky.
Both wear a Vietnamese school-style uniform: white short-sleeve polo shirt with navy collar trim and a small embroidered school logo, navy track pants with two white side stripes, white sneakers.
A leans toward B with a playful smile, B looks off to the side with a soft smile.
Late-afternoon golden-hour sun from the left, warm light on their faces, long hard shadows on the wall.
Shot slightly from above, natural phone-camera look, realistic skin with light beauty filter, no text, no watermark.
```

## Prompt 3 — Ảnh gốc 2 (đứng)

Đính kèm: 1. ảnh gốc 1, 2. ảnh A, 3. ảnh B, 4. `refs/6_tu_the_dung.jpg` (không bắt buộc).

```
Image 1 is the first photo. Images 2 and 3 are women A and B. Image 4 is only a pose reference: ignore its blurred areas and its people.
Keep both women, their faces, hair, makeup, outfits, the location and the golden-hour lighting exactly the same as in the first image.
Only change the pose: now they stand next to the red tiled pillar, full body, vertical 9:16.
A puts one hand on her hip and makes a cheeky pouting face at the camera, B rests her head lightly on A's shoulder and smiles.
Same camera height, same phone-photo look, no text, no watermark.
```

## Prompt 4 — Chuyển động (áp dụng cho từng ảnh gốc)

Công cụ: Gemini Omni Flash / Veo, Grok Imagine video (chọn **First frame**), Seedance hoặc Kling.

```
Subtle, natural idle motion only. The two women sway gently, small head tilts, soft smiles and natural blinks, A gives a tiny playful pout, hair strands move slightly in a light breeze.
Camera completely static, no zoom, no cuts. Keep faces, outfits and background identical to the first frame. No new people or objects.
```

- **Độ dài:** Grok thử luôn **10–15s** (để kiểm tra mặt có giữ được không). Các công cụ khác thử 5–8s.
- **Độ phân giải:** 720p là đủ (kênh gốc cũng chỉ khoảng 720p).
- **Grok:** thử thêm chế độ **Loop** cho clip 2.

## Bảng chấm điểm (điền sau khi chạy)

Chấm 1–5 cho từng tiêu chí. Mốc so sánh: khung hình #4 `analysis/004/c1_best.jpg` và #6 `analysis/006/c1_best.jpg`.

| Tiêu chí | Gemini | Grok | Dreamina |
|---|---|---|---|
| Mặt đẹp kiểu Douyin (giống #6) | | | |
| Trông như ảnh chụp thật (giống #4) | | | |
| Ảnh gốc 1 và 2 giống người, đồ, cảnh | | | |
| Chữ / logo trên áo hợp lý | | | |
| Tay chân không lỗi | | | |
| Mặt không trôi trong video | | | |
| Chuyển động tự nhiên | | | |
| Bị từ chối / chặn nội dung? | | | |
| Chi phí cho 1 video | | | |

**Cách gửi kết quả cho mình:** lưu ảnh và video vào `tests/<tên công cụ>/`. Mình sẽ chạy script cắt khung hình và so sánh cạnh nhau với #4 và #6.
