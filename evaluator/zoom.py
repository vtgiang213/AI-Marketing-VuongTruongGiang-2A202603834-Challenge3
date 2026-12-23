"""Phóng to: python zoom.py <video> <ảnh ra.jpg> <giây,giây,...> [x0 y0 x1 y1 theo tỉ lệ 0-1]. Tối đa 8 mốc."""
import sys, cv2, numpy as np
v, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')][:8]
b = [float(x) for x in sys.argv[4:8]] or [0, 0, 1, 1]
c = cv2.VideoCapture(v); fps, n = c.get(5), int(c.get(7)); o = []
for t in ts:
    c.set(1, min(n - 1, round(t * fps))); ok, f = c.read()
    if not ok: continue
    h, w = f.shape[:2]; f = f[int(b[1] * h):int(b[3] * h), int(b[0] * w):int(b[2] * w)]
    s = min(900 / f.shape[1], 700 / f.shape[0]); f = cv2.resize(f, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    g = np.zeros((726, 900, 3), np.uint8); g[26:26 + f.shape[0], :f.shape[1]] = f
    cv2.putText(g, f'{t:.2f}s', (6, 19), 0, .6, (255, 255, 255), 1); o.append(g)
k = 1 if len(o) == 1 else 2; o += [np.zeros_like(o[0])] * (-len(o) % k)
cv2.imwrite(out, np.vstack([np.hstack(o[i:i + k]) for i in range(0, len(o), k)]), [1, 90]); print(out)
