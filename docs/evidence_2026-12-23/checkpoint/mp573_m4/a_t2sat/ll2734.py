#!/usr/bin/env python3
"""LL2734 (Lundahl R091125, sha256 b14fb405.., 'based on the Neve LO1166A', SE, gapped for 100 mA): which T2_SAT keeps the maker's own maximum level usable?
Sheet: 1.0 H primary, 0.9 T at 100 mA DC, max primary signal 11.5 Vrms at 30 Hz = 0.6 T, source 10 ohm. Core law of the kit, i = LS/LM sinh((f0+f)/LS); f0 from the DC current through the unsaturated LM, as in the kit.
Another maker's part (C-core): an indication for VTB1847, not a measurement of it. The sheet gives no THD at its maximum level."""
import numpy as np
lam = 11.5 * 2 ** .5 / (2 * np.pi * 30) / .6 / 2; LM = 1.0 / 4; R = 10 + 8
print(f'flux linkage per half: {lam:.4f} Wb-turns per tesla; at 1.5 T (0.9 DC + 0.6 signal) {1.5 * lam:.4f}')
def thd(LS, f0, V=11.5 * 2 ** .5, f=30., n=1024, per=60):
    w = 2 * np.pi * f; h = 1 / f / n; g = lambda x: LS / LM * (np.sinh(np.clip((f0 + x) / LS, -60, 60)) - np.sinh(f0 / LS)) / 2
    x = -V / 2 / w; v = []
    for k in range(per * n):
        a = (V * np.sin(w * k * h) - R * g(x)) / 2; b = (V * np.sin(w * (k + 1) * h) - R * g(x + h * a)) / 2; x += h * (a + b) / 2
        if k >= (per - 1) * n: v.append(V * np.sin(w * (k + 1) * h) - R * g(x))
    S = np.abs(np.fft.rfft(v)); return 100 * S[2] / S[1], 100 * S[3] / S[1]
print('LS per half | sinh(x)/x at 1.5 T (magnetizing current over linear) | H2, H3 % at the maximum level')
for LS in (.0288539, .05, .08, .105, .142, .2):
    z = 1.5 * lam / LS; h = thd(LS, LM * 2 * .1); print(f'{LS:.4f} | {np.sinh(z) / z:.2f} | {h[0]:.2f} {h[1]:.2f}')
