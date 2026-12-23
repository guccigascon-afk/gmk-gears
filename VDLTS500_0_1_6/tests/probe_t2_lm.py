#!/usr/bin/env python3 -I
"""T2 magnetising inductance and coupling: how far can the two placeholders (LM 10 H, K 0.99999) be off before it is audible, and what does the hardware allow?
Run from the project dir (CI layout, kit at ../gearmodkit):  python3 -I tests/probe_t2_lm.py > tests/probe_t2_lm.txt
LM = one primary winding [H] with both primaries in parallel (the netlist model). Ear rows: 10k load, 30 ips, SAT -, BIAS right.
Hardware rows: XLR VAC, 0.25 VAC in, SAT -, BIAS centre, pots max, no load (maker's table, forum topic 83 m377); on the real unit the DMM reads 9.4 / 8.5 / 7.5 V."""
import math, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GMK = ['python3', '-I', '../gearmodkit/kit/tools/gmk.py']
src = open(os.path.join(D, 'tests/probe_sweep_20261214.py'), encoding='utf-8').read().split('db = lambda')[0]
ns = {'__file__': os.path.join(D, 'tests/probe_sweep_20261214.py')}; exec(src, ns); cfg = ns['cfg']
T = tempfile.mkdtemp(); base = open(os.path.join(D, 'sync_map.tsv'), encoding='utf-8').read().rstrip('\n')
def sh(a):
    r = subprocess.run(a, cwd=D, capture_output=True, text=True); return r.stdout + r.stderr
def mp(lm, k):
    p = f'{T}/m_{lm}_{k}.tsv'; open(p, 'w').write(f'{base}\nT2_LM\t-\tprobe\tPLACEHOLDER\t{lm}\nT2_K\t-\tprobe\tPLACEHOLDER\t{k}\n'); return p
C = ['netlist/TS500.net', '--models', 'spice/models.lib', '--board', 'MAIN', '--gnd', '0V,GND', '--in', 'IN_HOT,IN_COLD', '--out', 'OUT_HOT,OUT_COLD']
def fr(lm, k):
    f = f'{T}/fr_{lm}_{k}.csv'; o = sh(GMK + ['spice', 'ac'] + C + ['--map', mp(lm, k), '--load', 'OUT_HOT,OUT_COLD=10k', '--set', cfg('HI', 'HI', 'LO'), '--f', '10:40000:24', '--csv', f])
    if not os.path.exists(f): raise SystemExit(o)
    return {float(l.split(',')[0]): [float(x) for x in l.split(',')[1:3]] for l in open(f) if l[0].isdigit()}, f
def thd(lm, spd, k=0.99999, f=40):
    o = sh(GMK + ['spice', 'thd'] + C + ['--map', mp(lm, k), '--set', cfg(spd, 'MID', 'LO'), '--f', str(f), '--levels', '-9.82'])
    l = [x for x in o.splitlines() if x.startswith('-9.82,')]
    if not l: raise SystemExit(o)
    return [float(x) for x in l[0].split(',')]
at = lambda d, f: d[min(d, key=lambda x: abs(math.log(x / f)))]
if __name__ == '__main__':
    P = ThreadPoolExecutor(3); LM = [10, 3, 2, 1, .5, .25, .125]; KS = [.99999, .9999, .9995, .999, .998]
    ref, rf = fr(10, .99999)
    print('# ngspice small signal, vs LM 10 H K 0.99999 | dB (deg) at 20, 40, 100 Hz | ear verdict')
    for lm, (d, f) in zip(LM, P.map(lambda x: fr(x, .99999), LM)):
        e = sh(GMK + ['ear', rf, f]).strip().splitlines()
        print(f'LM {lm:6} H  ' + '  '.join(f'{at(d, h)[0]-at(ref, h)[0]:+.3f} ({(at(d, h)[1]-at(ref, h)[1]+180)%360-180:+.1f})' for h in (20, 40, 100)) + '  | ' + e[-1])
    print('# LM 10 H, K varied: leakage seen from TP7 = (1-K) LM [mH] | dB (deg) at 5, 10, 20 kHz | ear verdict')
    for k, (d, f) in zip(KS, P.map(lambda x: fr(10, x), KS)):
        e = sh(GMK + ['ear', rf, f]).strip().splitlines()
        print(f'K {k:<8} {1e3*(1-k)*10:7.2f} mH  ' + '  '.join(f'{at(d, h)[0]-at(ref, h)[0]:+.3f} ({(at(d, h)[1]-at(ref, h)[1]+180)%360-180:+.1f})' for h in (5000, 10000, 20000)) + '  | ' + e[-1])
    print('# 40 Hz, 0.25 VAC in, class A output stage: XLR VAC (hardware 7.5" 9.4, 15" 8.5, 30" 7.5) and H2/H3 dBc')
    jobs = [(lm, s) for lm in LM for s in ('LO', 'MID', 'HI')]; R = dict(zip(jobs, P.map(lambda j: thd(*j), jobs)))
    for lm in LM: print(f'LM {lm:6} H  ' + '  '.join(f'{n} {.7746*10**(R[lm, s][1]/20):.2f} V {R[lm, s][3]:.0f}/{R[lm, s][4]:.0f}' for n, s in (('7.5"', 'LO'), ('15"', 'MID'), ('30"', 'HI'))))
