# Bước 2 — Phân tích theo giai đoạn: nauchanh_reels

Dữ liệu: `reference/nauchanh_reels/analysis/` (gồm `overview_*.jpg`, `compare/`, `tags.csv`, `meta.csv`).
Views là số chụp tại một thời điểm: video mới chưa đủ thời gian lên views, nên khi so sánh, ưu tiên so các video đăng gần nhau.

## 1. Kênh tiến hóa qua 5 giai đoạn

| Giai đoạn | Video | Trông như thế nào | Views trung vị |
|---|---|---|---|
| **Test** | 99–94 | #97–95 là "búp bê Hàn": mặt tròn trẻ con, má hồng dưới mắt rất đậm, chu môi, tóc xám bob hoặc tết, nền tường tối, ánh sáng phẳng. Nhìn rõ là AI, trông như hoạt hình. #94 bikini ở biển, mặt khác hẳn. #98 cầu lông. #99 quay thật | 4.5K |
| **Chốt mẫu** | 93–84 | Đổi sang mặt "nữ thần Douyin" (mô tả ở mục 3). Tóc ash xoăn dài, đồng phục thể dục học sinh Việt Nam, selfie góc cao, cầm ly cà phê đá. Watermark tên "Nâu Chảnh" xuất hiện | 47K |
| **Đỉnh views** | 83–50 | Cả hai cô đều tóc đen. Nhìn **như ảnh chụp điện thoại thật**: ánh sáng tự nhiên, trời âm u, trường học Việt Nam thật, có học sinh phía sau. Trang phục là sơ mi đồng phục, áo dài, áo Đoàn | 40K (đỉnh 144K) |
| **Đa dạng hóa** | 49–13 | Chuyển sang thời trang: vest, hoodie, trench coat, streetwear. Bối cảnh phố hoặc studio. Mặt đôi khi bị nhòe, chất lượng không đều | 10K |
| **Đỉnh chất lượng** | 12–1 | Hai nhóm xen kẽ nhau: (a) tóc ash, đồ thể thao, chỉnh màu điện ảnh (#12, 10, 8, 6, 3); (b) tóc đen, áo dài/sơ mi kiểu ảnh thật (#5, 4, 2, 1) | 9K |

## 2. Nội dung nào kéo views (số liệu từ `tags.csv`)

Cùng giai đoạn #93–1:

| Nhóm | Số video | Views trung vị | Cao nhất |
|---|---|---|---|
| **Học đường** (sơ mi, áo dài, áo Đoàn, đồ thể dục) | 51 | **25K** | 144K |
| Thời trang / streetwear | 33 | 10K | 107K |
| Đồ thể thao (áo bóng đá, bóng chuyền) | 9 | 9.5K | 84K |

**10 video gần nhất** (đăng gần nhau nên so sánh công bằng):

| Kiểu | Views trung vị | Video |
|---|---|---|
| Tóc đen, áo dài/sơ mi, kiểu ảnh thật | **14K** | #4 93K, #5 28K, #2 14K |
| Tóc ash, đồ thể thao, chỉnh màu điện ảnh | 8.3K | #6 6K, #8 9.5K, #10 9.4K, #3 5.5K |

**Kết luận thẳng thắn:** video #6 *đẹp nhất về hình*, nhưng thuộc nhóm views thấp trong cùng thời kỳ. Video #4 (sơ mi trường, hai cô tóc đen, nhìn như ảnh thật) được 93K. Nên công thức nên lấy **chất lượng hình như #6** kết hợp **nội dung và độ thật như #4 và nhóm 83–50**.

Top 8 video toàn kênh: #62 (áo dài + xe máy ban đêm, 144K), #59 (áo Đoàn, 128K), #50 (sơ mi, 116K), #57 (107K), #4 (93K), #81 (sơ mi, 92K), #63 (đồ thể dục, 90K), #77 (áo bóng chuyền, 84K). **7/8 video là bối cảnh học đường Việt Nam.**

## 3. Thay đổi quyết định ở #93 (bước chốt mẫu)

So sánh #97/95 với #93/92 (xem `compare/mat_099-084.jpg`):

| | Test (#97–95) | Chốt (#93–92) |
|---|---|---|
| Mặt | Tròn, trẻ con, kiểu hoạt hình | Mặt V-line, sống mũi cao, mắt cáo hơi xếch, lens xám nâu |
| Makeup | Má hồng đậm *dưới mắt*, môi chu | Má hồng *trên gò má*, son đỏ cherry tán gradient, chân mày ngang |
| Tóc | Xám bạc, bob hoặc tết | Ash nâu khói, xoăn sóng lớn, dài qua vai |
| Góc máy | Ngang tầm mắt, chụp toàn thân trước tường | **Selfie từ trên cao**, cô gái ngước lên, thấy toàn thân thu nhỏ dần xuống chân |
| Bối cảnh | Tường tối, không rõ ở đâu | Nơi có thật (sàn đá TTTM, sân trường), có đạo cụ đời thường (ly cà phê đá) |
| Trang phục | Thời trang Hàn | **Đồng phục thể dục học sinh Việt Nam** (áo polo trắng viền xanh đen, quần 3 sọc) |
| Danh tính | Không có | Watermark tên nhân vật → bắt đầu xây nhân vật |

→ Thứ chốt được không chỉ là gương mặt. Đó là **gương mặt Douyin + bối cảnh Việt Nam đời thường + góc selfie + tên nhân vật**.

## 4. Nhân vật: nhận ra nhờ kiểu tóc, không phải khuôn mặt

- **Nhân vật A (búi):** búi cao rối, có tóc mái và vài lọn tóc hai bên, mặt tròn đầy hơn, hay chu môi hoặc làm mặt "chảnh".
- **Nhân vật B (xõa):** tóc dài xoăn sóng thả, mặt oval, cười hiền.
- Màu tóc thay đổi giữa ash và đen tùy đợt. Khuôn mặt **chỉ giống ở mức vừa phải** giữa các video: #83, #62, #50 khá giống nhau, còn #8, #6, #3 khác rõ.
- → Người này **không khóa danh tính chặt** (có lẽ không dùng LoRA nhân vật). Họ giữ cố định *phong cách* (makeup, kiểu tóc, cặp đôi, watermark tên). Khán giả vẫn chấp nhận.
- **Bài học cho mình:** làm được giống hơn họ thì tốt (khóa mặt bằng LoRA hoặc ảnh tham chiếu), nhưng điều bắt buộc là *dấu hiệu nhận diện bằng kiểu tóc* cộng với *động lực cặp đôi*.

## 5. Kịch bản / text (công thức hook)

- Mô típ xuyên suốt: **"hai chị em / sinh đôi"** trêu chọc nhau, nói trực tiếp với người xem.
- Hook đặt giữa màn hình, 2–10 chữ, dùng tiếng lóng tuổi teen, kèm 1 emoji. Ví dụ:
  - "Mai là 20-10 rồi đó, cái bà chị kia tay để đâu đấy" (144K)
  - "Thích trốn k" (128K)
  - "Kịch khung" (116K)
  - "Sau giờ học thì làm gì" (107K)
  - "Cô nào cũng giống nhau thôi khỏi chọn" (93K)
  - "Mấy ông bớt tán tỉnh tui méc vợ mấy ông đấy" (92K)
  - "Nhà có cặp sinh đôi, rước giùm cái đi để chật nhà quá" (70K)
- Hook hay dùng **câu hỏi hoặc thách thức người xem** ("Tếu không", "Thích nhõn không", "Chọn có 01 hay 01") để kéo bình luận.
- Bố cục chữ trên video:
  - Watermark 2 tên ở góc trên trái (chữ serif trắng, nhỏ)
  - Hook ở giữa màn hình (serif trắng có đổ bóng)
  - Lời bài hát chữ in hoa mảnh ở phía dưới
- Nhạc: nhạc pop Việt đang hot trên Reels, kèm lời bài hát trên màn hình.

## 6. Hậu kỳ

- Khoảng 17% thời lượng là hiệu ứng: mờ dần lúc mở, ám sepia rồi mờ dần lúc kết thúc, lỗi hình tách màu RGB (#83, #59), chuyển cảnh lỗ đen (#68, #83).
- Mỗi video thường là **1 bối cảnh, 2 clip** (cùng bộ đồ, khác tư thế), tổng dài khoảng 20s.
- Giai đoạn 83–50 (views cao) gần như giữ màu tự nhiên. Giai đoạn 12–1 chỉnh màu đậm hơn (xanh-vàng, ám ấm, vignette).

## 7. Quyết định mang sang bước 3–5

1. **Gương mặt:** kiểu "Douyin" của #93/#6 (V-line, son gradient, má hồng gò má, lens), nhưng là **gương mặt riêng**.
2. **Độ thật:** nhắm tới kiểu *ảnh chụp điện thoại thật* (#4, #62, #50), không làm kiểu da mịn búp bê (#97).
3. **Nội dung chính:** học đường Việt Nam (áo dài trắng, sơ mi đồng phục, áo Đoàn, đồ thể dục), xen một ít thời trang.
4. **Định dạng:** cặp đôi có hai kiểu tóc tương phản (búi/xõa), watermark tên, hook "chị em".
5. **Tránh:** gợi cảm (#94), làm "búp bê" (#97–95), video một mình không có câu chuyện, đồ thể thao làm chủ đề chính.
6. **Bước 3 cần trả lời:** dùng công cụ gì để có chất da/tóc như #6 và #4, clip 13s được làm thế nào, chuyển động ra sao.
