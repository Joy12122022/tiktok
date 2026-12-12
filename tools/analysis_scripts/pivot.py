import subprocess, sys
vid, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
W, H, FPS = 36, 64, 10
raw = subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-to",str(b),"-i",vid,"-vf",
    f"fps={FPS},scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True).stdout
n = len(raw)//(W*H); fr = [raw[i*W*H:(i+1)*W*H] for i in range(n)]
def d(i,j): return sum(abs(x-y) for x,y in zip(fr[i],fr[j]))/(W*H)
K = range(4, 13)  # 0.4..1.2s each side
res=[]
for c in range(12, n-12):
    sym = sum(d(c-k, c+k) for k in K)/len(K)       # mirror: low if motion reverses at c
    fwd = sum(d(c-k, c+k-1) for k in K)/len(K)     # dummy normaliser
    lin = sum(d(c, c+k) for k in K)/len(K)         # how much it moves in k frames
    res.append((a+c/FPS, sym, lin, sym/max(lin,0.01)))
# local minima of ratio
piv=[]
for t,s,l,q in res[::3]: print(f"  {t:5.1f}s mirror={s:5.2f} move={l:5.2f} ratio={q:.2f} " + "#"*int(q*20))
print(vid.split('/')[-1][:3], f"{a}-{b}s  pivots (time, mirror/motion ratio; <0.45 = dao chieu):",
      ", ".join(f"{t:.1f}s({q:.2f})" for t,_,_,q in piv) or "none")
