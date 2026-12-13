"""Các bước sau Gemini cho 1 bài (đọc tools/bai_data.py).

python tools/pack.py cc <bNN>               # cắt logo Gemini: img/1..3.png -> img/1..3_cc.jpg (1080x1920)
python tools/pack.py fin <bNN> <capcut.mp4> # chép video CapCut -> out/capcut.mp4, chèn hook + tên -> out/bNN_final.mp4,
                                            # đóng gói out/ngayDD_MM_baiN/: CHỈ bNN_final_clean.mp4 (xóa metadata,
                                            # không nén lại) + DANG_BAI.md (giờ, caption TikTok/FB, nhạc gợi ý)
python tools/pack.py pk <bNN>               # đóng gói lại từ out/bNN_final.mp4 có sẵn (vd. sau khi sửa caption/nhạc)
"""
import os, shutil, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bai_data import BAI
from canh_data import SCENES

ROOT = os.path.dirname(HERE)
NAMES = "Mỹ Linh|Mỹ Duyên"


def cc(b):
    from PIL import Image
    d = os.path.join(ROOT, "bai", b, "img")
    for k in (1, 2, 3):
        im = Image.open(os.path.join(d, f"{k}.png")).convert("RGB")
        w, h = im.size  # Gemini 1530x2720; logo ở góc dưới phải -> cắt bỏ mép phải và dưới, giữ 9:16
        box = (round(w * 0.0196), round(h * 0.0331), round(w * 0.8954), round(h * 0.9088))
        im.crop(box).resize((1080, 1920), Image.LANCZOS).save(os.path.join(d, f"{k}_cc.jpg"), quality=93)
    print(b, "cc ok")


def fin(b, src):
    info = BAI[b]
    n = int(b[1:])
    out = os.path.join(ROOT, "bai", b, "out")
    os.makedirs(out, exist_ok=True)
    cap = os.path.join(out, "capcut.mp4")
    if os.path.abspath(src) != os.path.abspath(cap):
        shutil.copy2(src, cap)
    final = os.path.join(out, f"{b}_final.mp4")
    subprocess.run([sys.executable, os.path.join(HERE, "finish.py"), cap, final,
                    "--hook", info["hook"], "--names", NAMES], check=True)
    pack(b)


def clean(src, dst):
    """Bỏ toàn bộ metadata (tag, encoder, handler), chép nguyên luồng hình/tiếng: chất lượng y hệt."""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-map", "0", "-c", "copy",
                    "-map_metadata", "-1", "-map_chapters", "-1",
                    "-metadata:s:v", "handler_name=", "-metadata:s:a", "handler_name=",
                    "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact", dst], check=True)


def pack(b):
    info = BAI[b]
    n = int(b[1:])
    out = os.path.join(ROOT, "bai", b, "out")
    final = os.path.join(out, f"{b}_final.mp4")
    dd, mm = info["ngay"].split("_")
    pk = os.path.join(out, f"ngay{info['ngay']}_bai{n}")
    os.makedirs(pk, exist_ok=True)
    clean(final, os.path.join(pk, f"{b}_final_clean.mp4"))
    old = os.path.join(pk, f"{b}_final.mp4")  # chỉ giữ bản clean trong thư mục đăng (Joy 12/12)
    if os.path.exists(old):
        os.remove(old)
    canh = SCENES[info["canh"] - 1]
    du = ""
    if info.get("du_phong"):
        du = "## Hook dự phòng (nếu muốn đăng lại / đổi caption)\n" + "\n".join(f"{i}. {h}" for i, h in enumerate(info["du_phong"], 1)) + "\n\n"
    md = f"""# Đăng ngày {dd}/{mm} – bài {n} ({canh[0].lower()}: {canh[1].lower()})

Video: `{b}_final_clean.mp4` (đã xóa metadata). Mẫu CapCut: {info['mau']}

## Giờ đăng
**{info['gio']} ngày {dd}/{mm}/2026**: TikTok và Facebook Reels cùng giờ.

## Caption TikTok
```
{info['tiktok']}
```

## Caption Facebook Reels
```
{info['fb']}
```

## Nhạc gợi ý
**{info['nhac']}**: tìm đúng tên trong mục Âm thanh. Nên chọn bản có nhiều video dùng nhất (thường là bản speed up / trend). Không có thì chọn bài đầu tiên trong "Đề xuất" của TikTok.

{du}## Khi đăng
- **TikTok:** tắt âm thanh gốc, chọn nhạc ở trên. Bật "Nội dung do AI tạo".
- **Facebook:** tắt âm thanh gốc, chọn cùng bài trong thư viện nhạc Reels. Bật nhãn AI.
"""
    open(os.path.join(pk, "DANG_BAI.md"), "w", encoding="utf-8").write(md)
    print(b, "->", pk)


if __name__ == "__main__":
    if sys.argv[1] == "cc":
        cc(sys.argv[2])
    elif sys.argv[1] == "fin":
        fin(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "pk":
        pack(sys.argv[2])
