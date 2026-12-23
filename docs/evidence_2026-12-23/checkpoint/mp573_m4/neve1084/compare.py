"""Measured H2/H3 of a Neve 1084 (thesis Fig. 9-11) beside the MP573 model. Usage: compare.py <dir of model runs m_*.txt from h23.cpp>"""
import csv, sys, pathlib, numpy as np
here = pathlib.Path(__file__).parent
def load(f, lo, hi):
    R = [r for r in csv.reader(open(here / f)) if r and not r[0].startswith('#')]; H = R[0]; o = {}
    for i in range(0, len(H), 2):
        p = np.array([[float(r[i]), float(r[i + 1])] for r in R[2:] if len(r) > i + 1 and r[i]]); o[H[i]] = p[(p[:, 1] < hi) & (p[:, 1] > lo) & (p[:, 0] > 3) & (p[:, 0] < 24000)]
    return o
d = {**load('fig9_fig10.csv', -90.01, -29), **load('fig11.csv', -90.01, -29)}; pc = load('fig14_percent.csv', -.1, 1.3)
def model(n):
    return {float(l.split()[0]): [float(v) for v in l.split()[1:]] for l in open(pathlib.Path(sys.argv[1]) / f'm_{n}.txt') if l[0].isdigit()}
runs = {n: model(n) for n in ('e60_0.01', 'e50_0.01', 'e60n_0.01', 'e60l_0.01', 'e60_0.03', 'e60l_0.02')}
for h, name in ((0, 'H2'), (1, 'H3')):
    print(f'\n{name} dB   measured, median within +-1/2 octave (10..90 % spread)              | model'); print('Hz     vintage                modern tantalum        modern film            | ' + '  '.join(runs))
    for f in (20, 30, 50, 80, 100, 200, 300, 500, 1000, 2000, 3000, 5000):
        c = []
        for k in ('F9', 'F10', 'F11'):
            p = d[f'{k}_{name}']; q = p[abs(np.log2(p[:, 0] / f)) <= .5, 1]; c.append('%.1f (%.0f..%.0f)' % tuple(np.percentile(q, [50, 10, 90])))
        print(f'{f:<6}', *(x.ljust(22) for x in c), '|', *(f'{m[f][h]:.1f}'.ljust(len(n) + 1) for n, m in runs.items()))
at = lambda p, f: np.interp(np.log(f), np.log(p[:, 0]), p[:, 1])
print('\nThesis against itself, vintage card: dB plot (Fig. 9) and percent plot (Fig. 14)')
for h in ('H2', 'H3'):
    for f in (50, 100, 300, 1000, 3000):
        a, b = at(d['F9_' + h], f), at(pc['F14_' + h], f); print(h, f, 'Hz: %.1f dB = %.4f percent; percent plot %.4f' % (a, 100 * 10 ** (a / 20), b))
