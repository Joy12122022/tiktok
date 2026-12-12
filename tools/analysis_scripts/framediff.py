import re, subprocess, sys, csv, statistics as st
vid, clips_csv = sys.argv[1], sys.argv[2]
n = int(vid.split('/')[-1][:3])
err = subprocess.run(["ffmpeg","-hide_banner","-i",vid,"-an","-vf",
  "scale=270:480,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
  "-f","null","-"],capture_output=True,text=True,encoding="utf-8",errors="replace").stderr
ts, d, t = [], [], None
for line in err.splitlines():
    m = re.search(r"pts_time:([0-9.]+)", line)
    if m: t = float(m.group(1)); continue
    m = re.search(r"YAVG=([0-9.]+)", line)
    if m: ts.append(t); d.append(float(m.group(1)))
clips = [r for r in csv.DictReader(open(clips_csv, encoding="utf-8-sig")) if int(r["stt"]) == n]
for r in clips:
    a, b = float(r["sharp_from"]), float(r["sharp_to"])
    seg = [x for tt, x in zip(ts, d) if a <= tt <= b]
    if len(seg) < 10: continue
    med = st.median(seg)
    dup = sum(1 for x in seg if x < 0.15 * med)
    # pattern of low-diff frames: positions mod 5 / mod 4
    lows = [i for i, x in enumerate(seg) if x < 0.15 * med]
    mod5 = {k: sum(1 for i in lows if i % 5 == k) for k in range(5)}
    gaps = [j - i for i, j in zip(lows, lows[1:])]
    print(f"#{n} c{r['clip']} {a:.1f}-{b:.1f}s frames={len(seg)} median_diff={med:.2f} max={max(seg):.2f} "
          f"near_dup={dup} ({100*dup/len(seg):.0f}%) gaps={st.mode(gaps) if gaps else '-'} mod5={mod5}")
    print("   diff seq:", " ".join(f"{x:.1f}" for x in seg[30:60]))
