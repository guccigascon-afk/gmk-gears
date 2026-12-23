"""XS1100 primary inductance (two primaries in parallel) from the maker's Audio Precision response plot.
usage: python3 -I xs1100_lm.py XS1100_PLOT.pdf   (sha256 b9132ecf..., needs pdftoppm, Pillow)
Hookup on the maker's sheet: ratio 1:1, so primaries in parallel (104 || 120 ohm), secondaries in series (120 ohm).
Droop of a series R / shunt L: |H|^2 = 1/(1+(R/wL)^2), R = (Rs+Rp) || (Rsec+Rload). Rs and Rload are not printed on the plot."""
import math, os, subprocess, sys, tempfile
from PIL import Image
d = tempfile.mkdtemp(); subprocess.run(['pdftoppm', '-r', '330', '-png', sys.argv[1], d + '/p'], check=True)
im = Image.open(d + '/' + os.listdir(d)[0]).convert('RGB'); k = 3.0            # 330 dpi = 3x the 110 dpi picture used for the axes
def blue(p): return p[2] > 150 and p[0] < 110 and p[1] < 110
x0, x1 = 99 * k, 1108 * k                                                       # 10 Hz, 50 kHz
y5, ym5 = 219 * k, 721.5 * k                                                    # +5 dB, -5 dB
def fx(f): return x0 + (x1 - x0) * math.log10(f / 10) / math.log10(5000)
def db(f):
    v = []
    for x in range(int(fx(f)) - 4, int(fx(f)) + 5):
        v += [y for y in range(int(430 * k), int(490 * k)) if blue(im.getpixel((x, y)))]
    return 5 - 10 * (sum(v) / len(v) - y5) / (ym5 - y5) if v else None
ref = db(1000); Rp = 104 * 120 / 224
print(f'1 kHz {ref:+.3f} dB; droop re 1 kHz:', ', '.join(f'{f} Hz {db(f) - ref:+.3f}' for f in (10.5, 15, 20, 30)))
for f in (10.5, 15, 20):
    a = db(f) - ref; out = []
    for Rs, Rl in ((0, 600), (40, 600), (0, 1e5), (40, 1e5)):
        R = 1 / (1 / (Rs + Rp) + 1 / (120 + Rl))
        L = [R / (2 * math.pi * f * math.sqrt(10 ** (-(a + e) / 10) - 1)) if a + e < -0.005 else float('inf') for e in (-0.03, 0, 0.03)]
        out.append(f'Rs {Rs:g} load {Rl:g}: {L[1]:.1f} H ({L[0]:.1f}..{L[2]:.1f})')
    print(f'{f} Hz:', ' | '.join(out))
