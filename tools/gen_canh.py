"""Sinh docs/CANH.md và prompt Gemini cho 1 bài từ tools/canh_data.py.

python tools/gen_canh.py                 # chỉ viết lại docs/CANH.md
python tools/gen_canh.py <số cảnh> <bNN>  # thêm bai/bNN/p1.txt (ảnh 1, đính AB_ref) và p23.txt (ảnh 2, 3, đính ảnh 1)

Chạy Gemini (từ docs/scripts/chrome của repo tiktok):
  bash run_chrome.sh 7_gemini_image.txt N=1 'REF=thoi_trang_nu\\characters\\AB_ref.jpg' OUT=ttn_bNN_a PROMPTS=@../../../thoi_trang_nu/bai/bNN/p1.txt
  # chọn ảnh 1 tốt nhất -> bai/bNN/img/1.png, rồi:
  bash run_chrome.sh 7_gemini_image.txt N=2 'REF=thoi_trang_nu\\bai\\bNN\\img\\1.png' OUT=ttn_bNN_b PROMPTS=@../../../thoi_trang_nu/bai/bNN/p23.txt
"""
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canh_data import CHAR, STYLE, MOOD, SCENES, ORDER

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def p1(s):
    grp, name, place, outfit, light, poses = s
    return (f"Tạo hình ảnh. The reference image shows two different women: {CHAR} Keep both faces, hair, makeup and "
            f"earrings exactly as in the reference, two separate people, do not merge them. Ignore the white t-shirts and "
            f"jeans in the reference. {STYLE} WOMAN A and WOMAN B are {outfit}. Location: {place}. {poses[0]} {MOOD} {light}")


def p23(s, k):
    grp, name, place, outfit, light, poses = s
    return (f"Tạo hình ảnh. The reference image is the first photo of two women: WOMAN A has a black messy bun and silver "
            f"hoop earrings, WOMAN B has long dark-brown waves and pearl earrings. Keep both women, their faces, hair, "
            f"makeup, earrings, outfits, the location and the lighting exactly the same as in the reference. Only change "
            f"the pose and framing: {poses[k]} {MOOD} {STYLE}")


def write_md():
    L = ["# 20 cảnh cho kênh cặp chị em",
         "",
         "Sinh tự động từ `tools/canh_data.py` (sửa ở đó rồi chạy `python tools/gen_canh.py`, đừng sửa tay file này).",
         "Mỗi cảnh có 3 ảnh: **1** toàn thân, trang phục rõ · **2** tương tác · **3** cận mặt.",
         "Ảnh 1 đính `characters/AB_ref.jpg`. Ảnh 2 và 3 đính ảnh 1 đã chọn, để giữ đúng người, đồ, cảnh.",
         "",
         "**Thứ tự đăng gợi ý:** " + " → ".join(str(n) for n in ORDER) +
         ". Cảnh 19 (Noel) rơi vào khoảng 24/12 nếu bắt đầu đăng từ 19/12. Cảnh 20 (Tết) để tháng 1–2.",
         "Cảnh 7 là **bối cảnh \"nhà\"**: được dùng lại, mỗi lần đổi trang phục và tư thế.",
         "",
         "| # | Nhóm | Cảnh | Ảnh 1 | Ảnh 2 | Ảnh 3 |",
         "|---|---|---|---|---|---|"]
    for i, s in enumerate(SCENES, 1):
        grp, name, place, outfit, light, poses = s
        L.append(f"| {i} | {grp} | {name} | {poses[0]} | {poses[1]} | {poses[2]} |")
    L += ["", "## Prompt đầy đủ", ""]
    for i, s in enumerate(SCENES, 1):
        L += [f"### {i}. {s[0]}: {s[1]}", "", "**Ảnh 1** (đính `AB_ref.jpg`):", "", "```", p1(s), "```", "",
              "**Ảnh 2** (đính ảnh 1):", "", "```", p23(s, 1), "```", "",
              "**Ảnh 3** (đính ảnh 1):", "", "```", p23(s, 2), "```", ""]
    open(os.path.join(ROOT, "docs", "CANH.md"), "w", encoding="utf-8").write("\n".join(L))


def write_post(n, b):
    s = SCENES[n - 1]
    d = os.path.join(ROOT, "bai", b)
    os.makedirs(os.path.join(d, "img"), exist_ok=True)
    head = "Each prompt below is complete; type it exactly as written."
    open(os.path.join(d, "p1.txt"), "w", encoding="utf-8").write(f"{head}\nPrompt 1: {p1(s)}\n")
    open(os.path.join(d, "p23.txt"), "w", encoding="utf-8").write(
        f"{head}\nPrompt 1: {p23(s, 1)}\nPrompt 2: {p23(s, 2)}\n")
    print(f"{b}: cảnh {n} ({s[1]}) -> p1.txt, p23.txt")


if __name__ == "__main__":
    write_md()
    print("docs/CANH.md ok")
    if len(sys.argv) == 3:
        write_post(int(sys.argv[1]), sys.argv[2])
