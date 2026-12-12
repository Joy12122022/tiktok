"""Extract analysis data from a folder of downloaded reels (ffmpeg only, no extra Python libs).

Usage:
    python tools/extract_reels.py reference/nauchanh_reels

Expects <dir>/video/NNN_<id>.mp4 and optionally <dir>/index.csv (stt,reel_id,views,link).
Writes <dir>/analysis/:
    meta.csv              one row per video (tech info, views, clip count)
    clips.csv             one row per clip (start/end/duration, sharpest time)
    NNN/sheet.jpg         1 fps contact sheet with timestamps
    NNN/cK_start.jpg      first frame of clip K (closest to the source still image)
    NNN/cK_best.jpg       sharpest frame of clip K (full resolution)
    NNN/cK_end.jpg        last frame of clip K (compare with start to see face drift)
    NNN/audio.m4a         audio track
    overview_<a>-<b>.jpg  sharpest frame of every clip, for skimming a range of videos
"""
import csv
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FONT = "C\\:/Windows/Fonts/arialbd.ttf"
SCDET_THRESHOLD = 12      # scene score above this is a cut
MERGE_GAP = 0.6           # cuts closer than this form one transition (flash / glitch effects)
MIN_CLIP = 0.6            # segments shorter than this are transitions, not clips


def run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(path):
    out = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)])
    return json.loads(out.stdout)


def scene_cuts(path):
    err = run(["ffmpeg", "-hide_banner", "-i", str(path), "-an", "-vf",
               f"scdet=threshold={SCDET_THRESHOLD}", "-f", "null", "-"]).stderr
    return [float(t) for t in re.findall(r"lavfi\.scd\.time: ([0-9.]+)", err)]


def detail_samples(path):
    """(time, detail) pairs at 4 fps. Detail = JPEG size of the frame at fixed quality:
    blurred / dark / faded frames (intro-outro effects) compress small, sharp frames large."""
    with tempfile.TemporaryDirectory() as tmp:
        run(["ffmpeg", "-v", "error", "-i", str(path), "-an", "-vf", "fps=4,scale=540:-2",
             "-q:v", "3", str(Path(tmp) / "%04d.jpg")])
        files = sorted(Path(tmp).glob("*.jpg"))
        return [((i) / 4, f.stat().st_size) for i, f in enumerate(files)]


def loudness(path):
    err = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128", "-f", "null", "-"]).stderr
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", err)
    return float(m[-1]) if m else None


def build_clips(cuts, duration):
    groups = []
    for c in sorted(cuts):
        if groups and c - groups[-1][-1] < MERGE_GAP:
            groups[-1].append(c)
        else:
            groups.append([c])
    # each transition group occupies [first cut, last cut]
    bounds = [0.0]
    for g in groups:
        bounds += [g[0], g[-1]]
    bounds.append(duration)
    clips = []
    for i in range(0, len(bounds), 2):
        s, e = bounds[i], bounds[i + 1]
        if e - s >= MIN_CLIP:
            clips.append((round(s, 3), round(e, 3)))
    return clips, len(groups)


def grab(path, t, out, width=None):
    vf = ["-vf", f"scale={width}:-2"] if width else []
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.3f}", "-i", str(path),
         "-frames:v", "1", "-q:v", "3", *vf, str(out)])


def contact_sheet(path, duration, out):
    rows = max(1, math.ceil(duration / 6))
    run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-vf",
         f"fps=1,scale=270:480,drawtext=fontfile='{FONT}':text='%{{pts\\:hms}}':"
         f"fontcolor=yellow:fontsize=20:x=6:y=6:box=1:boxcolor=black@0.6,tile=6x{rows}",
         "-frames:v", "1", "-q:v", "4", str(out)])


def process(video, out_root, views):
    num = video.name.split("_")[0]
    d = out_root / num
    d.mkdir(parents=True, exist_ok=True)
    info = probe(video)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    duration = float(info["format"]["duration"])
    num_, den = (int(x) for x in v["r_frame_rate"].split("/"))

    cache = d / "cuts.json"
    if cache.exists():
        cuts = json.loads(cache.read_text())
    else:
        cuts = scene_cuts(video)
        cache.write_text(json.dumps(cuts))
    clips, transitions = build_clips(cuts, duration)
    samples = detail_samples(video)

    if not (d / "sheet.jpg").exists():
        contact_sheet(video, duration, d / "sheet.jpg")
    for old in d.glob("c*_*.jpg"):
        old.unlink()
    clip_rows = []
    for k, (s, e) in enumerate(clips, 1):
        inside = [(t, sz) for t, sz in samples if s + 0.1 <= t <= e - 0.1] or [((s + e) / 2, 0)]
        best_t, best_sz = max(inside, key=lambda x: x[1])
        sharp = [t for t, sz in inside if sz >= 0.85 * best_sz]
        s_sharp, e_sharp = min(sharp), max(sharp)
        grab(video, s_sharp, d / f"c{k}_start.jpg")
        grab(video, best_t, d / f"c{k}_best.jpg")
        grab(video, e_sharp, d / f"c{k}_end.jpg")
        clip_rows.append({"stt": int(num), "clip": k, "start": s, "end": e,
                          "duration": round(e - s, 2), "best_time": best_t,
                          "sharp_from": s_sharp, "sharp_to": e_sharp,
                          "sharp_ratio": round((e_sharp - s_sharp) / max(e - s, 0.01), 2),
                          "detail_kb": round(best_sz / 1024, 1)})
    if a:
        run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vn", "-c:a", "copy", str(d / "audio.m4a")])

    tags = {**info["format"].get("tags", {}), **v.get("tags", {})}
    meta = {
        "stt": int(num), "file": video.name, "views": views.get(int(num), ""),
        "width": v["width"], "height": v["height"], "fps": round(num_ / den, 2),
        "duration": round(duration, 2),
        "bitrate_kbps": round(int(info["format"].get("bit_rate", 0)) / 1000),
        "vcodec": v["codec_name"], "acodec": a["codec_name"] if a else "",
        "loudness_lufs": loudness(video) if a else "",
        "clips": len(clips), "transitions": transitions,
        "clip_durations": " ".join(f"{e - s:.1f}" for s, e in clips),
        "raw_cuts": " ".join(f"{c:.2f}" for c in cuts),
        "tags": "; ".join(f"{k}={val}" for k, val in tags.items()
                          if k not in ("language", "handler_name", "vendor_id")),
    }
    print(f"#{num} {v['width']}x{v['height']} {duration:.1f}s clips={meta['clip_durations']}", flush=True)
    return meta, clip_rows


def overview(out_root, metas, clip_rows, lo, hi):
    """Grid of the sharpest frame of every clip for videos lo..hi, oldest first."""
    items = [r for r in sorted(clip_rows, key=lambda r: (-r["stt"], r["clip"])) if lo <= r["stt"] <= hi]
    if not items:
        return
    views = {m["stt"]: m["views"] for m in metas}
    with tempfile.TemporaryDirectory() as tmp:
        for i, r in enumerate(items, 1):
            src = out_root / f"{r['stt']:03d}" / f"c{r['clip']}_best.jpg"
            label = f"#{r['stt']} c{r['clip']}  {views[r['stt']]}".replace(",", ".")
            run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf",
                 "scale=216:384:force_original_aspect_ratio=decrease,pad=216:384:(ow-iw)/2:(oh-ih)/2,"
                 f"drawbox=x=0:y=0:w=216:h=26:color=black@0.7:t=fill,"
                 f"drawtext=fontfile='{FONT}':text='{label}':fontcolor=yellow:fontsize=17:x=6:y=4",
                 str(Path(tmp) / f"{i:03d}.jpg")])
        cols = 10
        rows = math.ceil(len(items) / cols)
        run(["ffmpeg", "-v", "error", "-y", "-i", str(Path(tmp) / "%03d.jpg"), "-vf",
             f"tile={cols}x{rows}", "-frames:v", "1", "-q:v", "4",
             str(out_root / f"overview_{hi:03d}-{lo:03d}.jpg")])


def main():
    root = Path(sys.argv[1])
    out_root = root / "analysis"
    out_root.mkdir(exist_ok=True)
    views = {}
    idx = root / "index.csv"
    if idx.exists():
        with open(idx, encoding="utf-8") as f:
            views = {int(r["stt"]): r["views"] for r in csv.DictReader(f)}
    videos = sorted((root / "video").glob("*.mp4"))
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(lambda p: process(p, out_root, views), videos))
    metas = sorted((m for m, _ in results), key=lambda m: m["stt"])
    clip_rows = [c for _, cs in results for c in cs]
    for name, rows in (("meta.csv", metas), ("clips.csv", sorted(clip_rows, key=lambda r: (r["stt"], r["clip"])))):
        with open(out_root / name, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    top = max(m["stt"] for m in metas)
    for hi in range(top, 0, -25):
        overview(out_root, metas, clip_rows, max(1, hi - 24), hi)


if __name__ == "__main__":
    main()
