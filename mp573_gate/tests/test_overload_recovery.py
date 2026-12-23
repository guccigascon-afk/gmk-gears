#!/usr/bin/env python3
"""MP573 (MIC10, trim 0 dB) after an overload burst: the DSP that ships must come back like ngspice with the same netlist, cards and base-emitter breakdown.
Usage: test_overload_recovery.py <gmk.py> [VBBE | BC550C=8.2,2N6488=6]          given: emit a header at that voltage (all transistors, or each its own) instead of testing the shipped one (sensitivity runs)

Signal as V-STRIP X hph: 1 kHz, 0 dBFS = +22 dBu (13.794 V peak); -12 dBFS, then 85.3 ms at +6 / +12 / +18 / +24 dBFS, then -12 dBFS again.
Reference: `gmk.py spice deck` from the cards WITHOUT the breakdown keys (ngspice's Gummel-Poon has none) plus one diode B-E per transistor written here:
BV=VBBE, N=NBBE, IBV=IBBE, on the inner junction (RB and RE drawn as resistors), plus the transformer cores T1_SAT / T2_SAT of sync_map (gmk's ngspice deck has linear transformers, the DSP has not):
flux f' = v_winding - R i - f/TAU in a 1 F node, excess current LS/LM (sinh((f+f0)/LS) - sinh(f0/LS)) - cosh(f0/LS) f/LM, f0 = LM x DC magnetising current. Recovery time = end of the last 5 ms window that is more than 1 dB from the final level.
PASS: |C++ - ngspice| recovery <= 10 ms or 10 %, level in every window after recovery <= 0.5 dB, 0 failed solves."""
import math, os, re, subprocess, sys, tempfile
import concurrent.futures as cf
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GMK = os.path.abspath(sys.argv[1]); ALT = sys.argv[2] if len(sys.argv) > 2 else None; ALT = {m: float(v) for m, v in (x.split('=') for x in ALT.split(','))} if ALT and '=' in ALT else float(ALT) if ALT else None
FULL, T1, T2, T3 = 13.794, 2048 / 48e3, 6144 / 48e3, 10240 / 48e3; TAIL = 1.0; TAU = 100.0; LEVELS = (6, 12, 18, 24)
SET = 'SW4?10=HI,RLY1?=LO,SW1=LO,RLY2?=LO,RLY3?=LO,P2=0.12039'
CIRC = ['--map', os.path.join(ROOT, 'docs', 'sync_map.tsv'), '--gnd', 'GND,0V', '--load', 'OUT_P,OUT_N=24k', '--rs', '150', '--in', 'IN_P,IN_N', '--out', 'OUT_P,OUT_N']
NET = os.path.join(ROOT, 'netlist', 'MP573_R2.net'); LIB = os.path.join(ROOT, 'spice', 'models_dk.lib'); td = tempfile.mkdtemp(prefix='mp573_ovl_'); P = lambda n: os.path.join(td, n)
KEYS = re.compile(r'\s+(VBBE|NBBE|IBBE)=([^\s)]+)')
SRC = r'''#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
int main(int, char** v) { const double fs = 384000, hot = 13.794 * std::pow(10, std::atof(v[1]) / 20), nom = 13.794 * std::pow(10, -.6), t1 = 2048 / 48e3, t2 = 6144 / 48e3, t3 = 10240 / 48e3; double x = 0.5;
    gmkdk::Model m; m.prepare(*mp573::configs[0], fs, &x); if (!m.dcok) return 9;
    for (long i = 0; i < long((t3 + 1.0) * fs); ++i) { const double t = i / fs, a = t < t1 ? .013794 : t < t2 ? nom : t < t3 ? hot : nom, y = m.process(a * std::sin(2 * M_PI * 1000 * t)); if (i % 4 == 0) std::printf("%.8f %.8g\n", t, y); }
    std::fprintf(stderr, "%ld", long(m.fails)); return 0; }
'''


def sh(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **k)
    if r.returncode: sys.exit(f'FAIL {" ".join(cmd[:6])}: {(r.stdout + r.stderr)[-800:]}')
    return r


def cards():
    out = {}
    for l in open(LIB, encoding='utf-8'):
        if l.upper().startswith('.MODEL'):
            out[l.split()[1]] = {k: float(v) for k, v in re.findall(r'(\w+)=([-+.\deE]+)', l)}
    return out


def core_lines(deck, extra):
    """behavioural saturating cores for the ngspice deck; the DC flux comes from an .op of the same deck"""
    fx = {c[0]: float(c[4]) for c in (l.rstrip('\n').split('\t') for l in open(os.path.join(ROOT, 'docs', 'sync_map.tsv'), encoding='utf-8')) if len(c) > 4 and re.fullmatch(r'T\d_(SAT|LM)', c[0])}
    wind = {T: re.findall(rf'(?m)^R{T}_(\S+) (\S+) {T}_\S+_m \S+\nL{T}_\S+ {T}_\S+_m (\S+) (\S+)$', deck) for T in ('T1', 'T2')}
    pr = ''.join(f'print i(L{T}_{w[0]})\n' for T in wind for w in wind[T])
    open(P('op.cir'), 'w', encoding='utf-8').write(deck.replace('.op\n.end', extra + f'.control\nset numdgt=12\nop\n{pr}quit 0\n.endc\n.end'))
    o = subprocess.run(['ngspice', '-b', 'op.cir'], cwd=td, capture_output=True, text=True, errors='replace').stdout; out = ''
    for T, ws in wind.items():
        assert len(ws) == 4, (T, ws); L1 = float(ws[0][3]); ls = fx[T + '_SAT']; assert L1 == fx[T + '_LM']
        im = sum(math.sqrt(float(w[3]) / L1) * float(re.search(rf'(?i)i\(l{T}_{w[0]}\) = (\S+)', o)[1]) for w in ws); f0 = L1 * im; a = f'(V(FX{T})+{f0:.10g})/{ls:g}'
        out += (f'BFX{T} 0 FX{T} I=V({T}_{ws[0][0]}_m,{ws[0][2]})\nCFX{T} FX{T} 0 1\nRFX{T} FX{T} 0 {TAU:g}\n'
                f'BCO{T} {ws[0][1]} {ws[0][2]} I={ls / L1:.12g}*(sinh(max(-50,min(50,{a})))-{math.sinh(f0 / ls):.12g})-{math.cosh(f0 / ls) / L1:.12g}*V(FX{T})\n')
        print(f'core {T}: LS {ls:g} LM {L1:g} DC magnetising current {im * 1e3:.3f} mA')
    return out


def env(d):
    t = np.arange(0, TAIL - 0.005, 0.005)
    return t, np.array([20 * math.log10(d[(d[:, 0] >= T3 + a) & (d[:, 0] < T3 + a + 0.005), 1].std() + 1e-6) for a in t])


def recovery(t, e):
    far = np.nonzero(np.abs(e - e[-20:].mean()) > 1.0)[0]
    return 1e3 * (t[far[-1]] + 0.005) if len(far) else 0.0


def main():
    c = cards(); vb = {n: ALT[n] if isinstance(ALT, dict) else ALT or p.get('VBBE', 0.0) for n, p in c.items()}
    if not all(vb.values()): print('FAIL cards without VBBE:', ', '.join(n for n, v in vb.items() if not v), '-> compared with VBBE 6 V'); vb = {n: v or 6.0 for n, v in vb.items()}; bad = ['cards without VBBE']
    else: bad = []
    open(P('plain.lib'), 'w', encoding='utf-8').write(KEYS.sub('', open(LIB, encoding='utf-8').read()))
    deck = sh([sys.executable, '-I', GMK, 'spice', 'deck', NET, '--models', P('plain.lib'), '--set', SET + ',P1A=0.5,P1B=0.5', *CIRC]).stdout
    q = re.findall(r'(?m)^Q(\S+) (\S+) (\S+) (\S+) (\S+)$', deck); assert len(q) == 6, q
    for r, C, b, e, m in q:                                  # RB and RE outside the transistor, so that the breakdown sits on the inner junction as in the DSP
        deck = deck.replace(f'Q{r} {C} {b} {e} {m}\n', f'Q{r} {C} {r}_b {r}_e {m}_I\nRB{r} {b} {r}_b {c[m]["RB"]:g}\nRE{r} {r}_e {e} {c[m]["RE"]:g}\nDBV{r} {r}_b {r}_e BV_{m}\n')
    extra = ''.join(f'.model BV_{m} D (IS=1e-30 N={c[m].get("NBBE", 1.0):g} BV={vb[m]:g} IBV={c[m].get("IBBE", 1e-5):g})\n' for m in c)
    extra += ''.join(re.sub(r'\s(RB|RE)=[^\s)]+', '', l.replace(f' {l.split()[1]} ', f' {l.split()[1]}_I ', 1)) for l in open(P('plain.lib'), encoding='utf-8') if l.upper().startswith('.MODEL'))
    extra += core_lines(deck, extra)
    inc = os.path.join(ROOT, 'dsp', 'source')
    if ALT:
        lib = KEYS.sub('', open(LIB, encoding='utf-8').read()); open(P('alt.lib'), 'w', encoding='utf-8').write(re.sub(r'(?m)^(\.MODEL (\S+) .*)\)\s*$', lambda m: f'{m[1]} VBBE={vb[m[2]]:g} NBBE=1 IBBE=1e-05)', lib))
        inc = P('alt'); os.makedirs(inc); sh([sys.executable, '-I', GMK, 'dk', 'emit', NET, '--models', P('alt.lib'), *CIRC, '--outdir', inc, '--name', 'mp573', '--config', 'MIC10=' + SET])
    open(P('m.cpp'), 'w').write(SRC); sh(['g++', '-std=c++17', '-O2', '-I', inc, P('m.cpp'), '-o', P('m')])

    def one(hot):
        amp = f'(time<{T1:.9f}?0.013794:(time<{T2:.9f}?{FULL * 10 ** -.6:.8f}:(time<{T3:.9f}?{FULL * 10 ** (hot / 20):.8f}:{FULL * 10 ** -.6:.8f})))*sin(6.283185307179586*1000*time)'
        t, n = re.subn(r'(?m)^V_IN(\d) (\S+) 0 0$', lambda m: f'BIN{m[1]} {m[2]} 0 V={"+-"[int(m[1])]}0.5*{amp}', deck); assert n == 2
        t = t.replace('.op\n.end', extra + f'.options method=trap\n.control\ntran 10u {T3 + TAIL} 0 10u\nlinearize\nset wr_singlescale\nset numdgt=8\nwrdata n{hot}.txt v(OUT_P,OUT_N)\nquit 0\n.endc\n.end'); assert extra in t
        open(P(f'n{hot}.cir'), 'w', encoding='utf-8').write(t); subprocess.run(['ngspice', '-b', f'n{hot}.cir'], cwd=td, capture_output=True)
        r = sh([P('m'), str(hot)]); return env(np.loadtxt(P(f'n{hot}.txt'))), env(np.array([l.split() for l in r.stdout.splitlines()], float)), int(r.stderr)
    print('burst dBFS | recovery ms ngspice / C++ | level dBV ngspice / C++ at 20, 50, 100, 170, 250, 400, 800 ms | failed solves')
    with cf.ThreadPoolExecutor(3) as ex:
        for hot, ((t, a), (_, b), f) in zip(LEVELS, ex.map(one, LEVELS)):
            ra, rb = recovery(t, a), recovery(t, b); after = t * 1e3 >= max(ra, rb); lv = float(np.abs(a - b)[after].max()); ix = [int(x / 5) for x in (20, 50, 100, 170, 250, 400, 800)]
            ok = abs(ra - rb) <= max(10.0, 0.1 * ra) and lv <= 0.5 and f == 0
            print(f'{"PASS" if ok else "FAIL"} {hot:+3d} | {ra:4.0f} / {rb:4.0f} |', ' '.join(f'{a[i]:.1f}/{b[i]:.1f}' for i in ix), f'| {f} | worst level after recovery {lv:.2f} dB')
            if not ok: bad.append(f'{hot:+d} dBFS')
    print('RESULT:', 'FAIL ' + ', '.join(bad) if bad else 'PASS'); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
