#!/usr/bin/env python3
"""T2_SAT (LS, Wb-turns per half-primary) of MP573: what the available measurements allow. numpy only; kit core law i = LS/LM sinh(f/LS).
1 Woods 2019 (sha256 cc9bd807..., Table 2, Table 3, Fig.52 p.137): Carnhill VTB1148, no DC, series primaries (16 ohm), 20 Hz, +10 dBu at the primary: THD+N 0.080 % in total.
2 LO1166/A test sheet (search excerpt only, sheet not opened): 1 % THD at 20 Hz at +31.4 dBu, secondary open, 1:1.68, 1.9 H. Source impedance not given: 0 and 150 ohm tried.
3 Construction (forum excerpts of a teardown, not opened): 311 turns per half, 0.003 inch gap paper, tongue about 19 x 20 mm; M-6 steel 1.85 T at 10 Oe (Cleveland-Cliffs CARLITE 05/2021, Table 2: 1848 x 10 Oe)."""
import numpy as np
def h3(vrms, f, LS, LM, R, n=512, per=40):             # % of the fundamental at the winding, source R in series with both half-primaries
    V = vrms * 2 ** .5; w = 2 * np.pi * f; h = 1 / f / n; fl = -V / 2 / w; v = np.zeros(n); g = lambda x: LS / LM * np.sinh(np.clip(x / LS, -50, 50)) / 2
    for k in range(per * n):
        e0, e1 = V * np.sin(w * k * h), V * np.sin(w * (k + 1) * h); d0 = (e0 - R * g(fl)) / 2; fl += h * (d0 + (e1 - R * g(fl + h * d0)) / 2) / 2
        if k >= (per - 1) * n: v[k - (per - 1) * n] = e1 - R * g(fl)
    S = np.abs(np.fft.rfft(v)); return 100 * S[3] / S[1]
def solve(t, *a):                                       # LS that gives H3 = t %
    lo, hi = .01, 1.0
    for _ in range(24):
        m = (lo * hi) ** .5; lo, hi = (m, hi) if h3(a[0], a[1], m, a[2], a[3]) > t else (lo, m)
    return lo
dbu = lambda x: .7746 * 10 ** (x / 20); LS0 = .0288539
print('1 VTB1148, +10 dBu primary, 20 Hz, measured THD+N 0.080 % (hysteresis and noise included, so LS below the solved value is excluded)')
for LM in (.33, .475): print(f'   LM {LM} H/half: LS {LS0} alone gives H3 {h3(dbu(10), 20, LS0, LM, 16):.3f} % ; LS >= {solve(.080, dbu(10), 20, LM, 16):.4f}')
print('2 LO1166/A, 1 % at 20 Hz, +31.4 dBu secondary')
for R in (14.2, 164.2): print(f'   source+DCR {R} ohm: LS = {solve(1.0, dbu(31.4) / 1.68, 20, .475, R):.3f}')
print('3 construction: f = N A B, extra steel MMF at 1.85 T against the gap line')
for gaps in (1, 2):
    N, A, lc, B, H = 311, 19e-3 * 20e-3 * .96, .114, 1.85, 796.; gap = B * gaps * 76.2e-6 / (4e-7 * np.pi); r = 1 + H * lc / gap; x = 1.0
    for _ in range(60): x -= (np.sinh(x) / x - r) / ((x * np.cosh(x) - np.sinh(x)) / x ** 2)
    print(f'   {gaps} gap(s) of 0.003 inch in the path: LS = {N * A * B / x:.3f}; linear L per half {N * N * A * 4e-7 * np.pi / (gaps * 76.2e-6):.2f} H')
f0 = .33 * 2 * .06383; fa = dbu(20) / 3.4 * 2 ** .5 / (2 * np.pi * 20)
print(f'model in use: DC flux {f0:.4f}, peak AC flux at +20 dBu out 20 Hz {fa:.4f}, LS {LS0} -> bias at {f0 / LS0:.2f} LS, peak {(f0 + fa) / LS0:.2f} LS')
