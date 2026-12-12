import re, subprocess, csv, statistics as st, glob
from concurrent.futures import ThreadPoolExecutor
clips = list(csv.DictReader(open("analysis/clips.csv", encoding="utf-8-sig")))
def one(vid):
    n = int(vid.replace("\\","/").split("/")[-1][:3])
    err = subprocess.run(["ffmpeg","-hide_banner","-i",vid,"-an","-vf",
      "scale=180:320,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
      "-f","null","-"],capture_output=True,text=True,encoding="utf-8",errors="replace").stderr
    ts, d, t = [], [], None
    for line in err.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m: t = float(m.group(1)); continue
        m = re.search(r"YAVG=([0-9.]+)", line)
        if m: ts.append(t); d.append(float(m.group(1)))
    rows = []
    for r in clips:
        if int(r["stt"]) != n or float(r["duration"]) < 2: continue
        a, b = float(r["sharp_from"]), float(r["sharp_to"])
        seg = [x for tt, x in zip(ts, d) if a <= tt <= b]
        if len(seg) < 15: continue
        med = st.median(seg)
        dup = sum(1 for x in seg if x < 0.15 * med) / len(seg)
        rows.append((med, dup))
    if not rows: return n, None, None
    return n, round(st.median(m for m, _ in rows), 2), round(max(dp for _, dp in rows), 2)
with ThreadPoolExecutor(6) as p:
    res = sorted(p.map(one, glob.glob("video/*.mp4")))
with open("analysis/motion.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["stt", "motion_median", "dup_ratio"]); w.writerows(res)
views = {int(r["stt"]): float(r["views"].replace("K","").replace(",","."))*(1000 if "K" in r["views"] else 1)
         for r in csv.DictReader(open("analysis/meta.csv", encoding="utf-8-sig"))}
for lo, hi in [(94,99),(84,93),(50,83),(13,49),(1,12)]:
    xs = [r for r in res if lo <= r[0] <= hi and r[1] is not None]
    print(f"#{hi}-{lo}: motion median={st.median(x[1] for x in xs):.1f}  co khung trung lap (24->30fps): {[x[0] for x in xs if x[2] and x[2] > 0.1]}")
xs = [r for r in res if r[1] is not None and r[0] <= 93]
lo_m = [views[r[0]] for r in xs if r[1] < 4]; hi_m = [views[r[0]] for r in xs if r[1] >= 4]
print(f"#93-1 chuyen dong nhe (<4): n={len(lo_m)} views median={st.median(lo_m):.0f} | manh (>=4): n={len(hi_m)} views median={st.median(hi_m):.0f}")
