"""Hoàn thiện video xuất từ CapCut: phóng lên 1080x1920, chèn hook + watermark tên, giữ nhạc của mẫu.

python tools/finish.py <vào.mp4> <ra.mp4> --hook "Chọn cô búi hay cô xõa nè" [--hook-end 3] [--names "Tên A|Tên B"]

- Hook giữa màn hình (serif trắng, viền + bóng), mặc định hiện 0–3 s; --hook-end 0 = suốt bài.
- Watermark 2 tên góc trên trái, chữ nhỏ, suốt bài.
- Mọi chữ nằm trong vùng an toàn TikTok/Reels: y 160–1420, x < 940.
- Không chèn emoji lên video (libass không vẽ emoji màu): để emoji trong caption.
"""
import argparse, os, subprocess, sys, tempfile

FONT = "Cambria"  # serif có sẵn trên Windows, đủ dấu tiếng Việt


def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--hook", required=True)
    ap.add_argument("--hook-end", type=float, default=3.0)
    ap.add_argument("--names", default="")
    a = ap.parse_args()

    D = dur(a.src)
    hook_end = D if a.hook_end <= 0 else min(a.hook_end, D)
    hook = a.hook.replace("\n", "\\N")
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,{FONT},76,&H00FFFFFF,&H00FFFFFF,&H00202020,&H96000000,1,0,0,0,100,100,0,0,1,3,4,5,90,170,0,1
Style: Name,{FONT},38,&H00FFFFFF,&H00FFFFFF,&H00303030,&H80000000,0,1,0,0,100,100,0,0,1,1.5,2,7,70,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,{ts(0)},{ts(hook_end)},Hook,,0,0,0,,{{\\pos(470,1150)\\fad(250,300)}}{hook}
"""
    if a.names:
        n1, _, n2 = a.names.partition("|")
        ass += f"Dialogue: 0,{ts(0)},{ts(D)},Name,,0,0,0,,{{\\pos(70,190)}}{n1}\\N{n2}\n"

    tmp = tempfile.mkdtemp()
    ap_ = os.path.join(tmp, "t.ass")
    open(ap_, "w", encoding="utf-8").write(ass)
    # ffmpeg subtitles filter: escape ':' and '\' in the path
    esc = ap_.replace("\\", "/").replace(":", "\\:")
    vf = (f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
          f"unsharp=5:5:0.6:5:5:0.0,subtitles='{esc}'")
    # Giữ nhạc của mẫu CapCut nếu có (khi đăng TikTok thì tắt âm gốc, chọn nhạc của TikTok); không có thì thêm track im lặng.
    has_audio = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", a.src], capture_output=True, text=True).stdout.strip() != ""
    if has_audio:
        inputs, amap = ["-i", a.src], ["-map", "0:v", "-map", "0:a"]
    else:
        inputs = ["-i", a.src, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        amap = ["-map", "0:v", "-map", "1:a", "-shortest"]
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-vf", vf, *amap,
           "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-maxrate", "3.5M", "-bufsize", "7M",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", a.dst]
    subprocess.run(cmd, check=True)
    print(f"ok {a.dst} ({D:.1f}s, hook 0-{hook_end:.1f}s)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
