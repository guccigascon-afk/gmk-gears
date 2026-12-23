"""Reads harmonic levels off a Voxengo SPAN screenshot (850 px wide, 6 dB grid). Usage: python3 -I probe_span_digitise.py <png> ...
Images (not in the repo): forum topic 85, message 401. https://i.imgur.com/flTCxqi.png sha256 467572a2 (unit OFF), https://i.imgur.com/l1cjYuM.png sha256 26cc5ed9 (unit ON).
0 dB = first grid row, 1 px = 0.27 dB."""
import sys, numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('RGB')).astype(int)
    g = a[80:446, 80:320].mean(axis=(1, 2)); rows = [i + 80 for i in range(1, len(g) - 1) if g[i] > g[i - 1] + 2 and g[i] >= g[i + 1]]   # grid, left of the trace
    y0, px = rows[0], (rows[16] - rows[0]) / 96.0
    green = (a[:, :, 1] > a[:, :, 2] + 45) & (a[:, :, 1] > a[:, :, 0] + 5); lev = {}
    for x in range(22, 697):
        y = np.nonzero(green[84:443, x])[0]
        if len(y): lev[x] = (y0 - (y[0] + 84)) / px
    x1 = max(lev, key=lev.get); octave = 226.7 / np.log2(10)                                    # 1 kHz .. 10 kHz spans 226.7 px (axis labels)
    h = lambda n: max(lev.get(x, -99) for x in range(int(round(x1 + octave * np.log2(n))) - 3, int(round(x1 + octave * np.log2(n))) + 4))
    print(f, 'H1 %.1f dB |' % lev[x1], ' '.join('H%d %.1f' % (n, h(n) - lev[x1]) for n in range(2, 10)), 'dBc')
