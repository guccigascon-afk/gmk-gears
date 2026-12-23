"""LO1166 T2_SAT estimate from its construction (groupdiy thread 79926, table image sha256 65de61be..., opened by the coordinator: docs/evidence_2026-12-23/family_search.tsv on branch docs/family-search).
313+312 / 522+521 turns, EI75, 54 laminations of 0.34 mm, gap paper 0.0762 mm, 1.57 H with the primaries in series (meter level, frequency, DC not given).
GUESS: tongue 25 mm (EI75 scrapless, width / 3), magnetic path 150 mm, knee of M-6 steel 1.85 T at 10 Oe (Cleveland-Cliffs CARLITE 05/2021, sha256 554b307b...). LO1166 is not the VTB1847 of the MP573."""
import numpy as np
mu0, N, A, g, lc, B, H = 4e-7 * np.pi, 313, .025 * 54 * .34e-3, 76.2e-6, .150, 1.85, 796.
print(f'area {A * 1e4:.2f} cm2')
for n in (1, 2):
    L = mu0 * (2 * N) ** 2 * A / (n * g); r = 1 + H * lc / (B * n * g / mu0); x = 1.
    for _ in range(80): x -= (np.sinh(x) / x - r) / ((x * np.cosh(x) - np.sinh(x)) / x ** 2)
    need = L / 1.57 * n * g - n * g
    print(f'{n} gap(s) in the path: L with ideal steel {L:.2f} H (measured 1.57: ' + (f'steel mu_r {lc / need:.0f}' if need > 0 else 'more than the gap allows, 6 % over') + f') | LS {N * A * B / x:.3f} per half primary')
