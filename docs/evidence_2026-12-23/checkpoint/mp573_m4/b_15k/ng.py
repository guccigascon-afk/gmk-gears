#!/usr/bin/env python3
"""ngspice twin of the shipped MP573 MIC10 (cores T1_SAT/T2_SAT and B-E breakdown as in tests/test_overload_recovery.py), sine from t = 0: is the circuit itself sensitive at 15 kHz?
usage: ng.py <gmk.py> <mp573_gate> <Hz> <dBFS> <seconds> <maxstep s,..> [trap|gear] [fixed] [xmu=0.45]   fixed = no truncation-error step control (trtol 1e12), so ngspice keeps the max step; xmu < 0.5 = damped trapezoid.
Each step runs twice, the second with the input x (1 + 1e-9)."""
import sys, os, re, subprocess, math, concurrent.futures as cf
import numpy as np
gmk, gate, f, db, T, steps = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), [float(x) for x in sys.argv[6].split(',')]
meth = sys.argv[7] if len(sys.argv) > 7 else 'trap'; fixed = ' '.join('trtol=1e12' if o == 'fixed' else o for o in sys.argv[8:]) + ' '; sys.path.insert(0, os.path.join(gate, 'tests')); sys.argv = ['x', gmk]
import test_overload_recovery as R
c = R.cards(); open(R.P('plain.lib'), 'w').write(R.KEYS.sub('', open(R.LIB).read()))
deck = R.sh([sys.executable, '-I', gmk, 'spice', 'deck', R.NET, '--models', R.P('plain.lib'), '--set', R.SET + ',P1A=0.5,P1B=0.5', *R.CIRC]).stdout
for r, C, b, e, m in re.findall(r'(?m)^Q(\S+) (\S+) (\S+) (\S+) (\S+)$', deck):
    deck = deck.replace(f'Q{r} {C} {b} {e} {m}\n', f'Q{r} {C} {r}_b {r}_e {m}_I\nRB{r} {b} {r}_b {c[m]["RB"]:g}\nRE{r} {r}_e {e} {c[m]["RE"]:g}\nDBV{r} {r}_b {r}_e BV_{m}\n')
x = ''.join(f'.model BV_{m} D (IS=1e-30 N={c[m]["NBBE"]:g} BV={c[m]["VBBE"]:g} IBV={c[m]["IBBE"]:g})\n' for m in c)
x += ''.join(re.sub(r'\s(RB|RE)=[^\s)]+', '', l.replace(f' {l.split()[1]} ', f' {l.split()[1]}_I ', 1)) for l in open(R.P('plain.lib')) if l.upper().startswith('.MODEL'))
x += R.core_lines(deck, x); deck = re.sub(r'reltol=\S+', 'reltol=1e-6', deck)
def run(a):
    h, eps = a; A = 13.794 * 10 ** (db / 20) * (1 + eps); n = f'g{h:g}_{eps:g}'
    t, k = re.subn(r'(?m)^V_IN(\d) (\S+) 0 0$', lambda m: f'BIN{m[1]} {m[2]} 0 V={"+-"[int(m[1])]}0.5*{A:.15g}*sin({2 * math.pi * f:.15g}*time)', deck); assert k == 2
    t = t.replace('.op\n.end', x + f'.options method={meth} {fixed}itl4=200\n.control\nset numdgt=15\ntran {h:g} {T} {T - .02} {h:g}\nlinearize\nset wr_singlescale\nwrdata {n}.txt v(OUT_P,OUT_N)\nrusage\nquit 0\n.endc\n.end')
    open(R.P(n + '.cir'), 'w').write(t); p = subprocess.run(['ngspice', '-b', n + '.cir'], cwd=R.td, capture_output=True, text=True, errors='replace')
    if not os.path.exists(R.P(n + '.txt')): return h, None, p.stdout[-600:] + p.stderr[-600:]
    return h, np.loadtxt(R.P(n + '.txt')), ''
def lines(t, y):                                                       # Fourier coefficients on the 1 kHz grid, last 20 ms
    g = np.arange(int(.02 * 3072000)) / 3072000 + T - .02; z = np.interp(g, t, y); S = 2 * np.abs(np.fft.rfft(z * np.blackman(len(z)))) / np.blackman(len(z)).sum(); q = np.arange(len(S)) * 50.0
    fu = S[np.abs(q - f) < 160].max(); m = (q > 20) & (q < 20000) & (np.abs(q - f) > 200); return 20 * math.log10(fu), 20 * math.log10(math.sqrt((S[m] ** 2).sum() / 1.7) / fu)
print(f'{f:g} Hz {db:+g} dBFS, 0-{T} s, last 20 ms; ngspice {meth} {fixed.strip()}, reltol 1e-6\nmax step | null of the pair 1e-9 apart, dB | fundamental dBV | rest of 20 Hz-20 kHz, dBc')
with cf.ThreadPoolExecutor(3) as ex:
    res = list(ex.map(run, [(h, e) for h in steps for e in (0.0, 1e-9)]))
for (h, a, m), (_, b, _) in zip(res[::2], res[1::2]):
    if a is None or b is None: print(f'{h * 1e6:.3f} us | no result: {m[-300:]}'); continue
    g = np.linspace(T - .0195, T - .0005, 60000); ya, yb = np.interp(g, a[:, 0], a[:, 1]), np.interp(g, b[:, 0], b[:, 1])
    fu, al = lines(a[:, 0], a[:, 1]); print(f'{h * 1e6:.3f} us | {20 * math.log10(np.std(ya - yb) / np.std(ya) + 1e-15):.0f} | {fu:.3f} | {al:.1f}', flush=True)
