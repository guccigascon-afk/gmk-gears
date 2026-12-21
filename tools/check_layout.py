#!/usr/bin/env python3
"""Layout sanity for gmk-gears. rc=0 PASS, rc=1 FAIL. Run from repo root: python3 -I tools/check_layout.py"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JUNK = re.compile(r'(^|/)(\.gmk_bak|__pycache__|telemetry\.jsonl)(/|$)|(^|/)build[^/]*/|\.(pyc|o|obj|so|dll|dylib)$')
GEAR_DIRS = ('mp573_gate', 'vstripx_src', 'VDLTS500_0_1_6', 'rude_tube_proj_src', 'rude_tube_variants', 'rude_tube_raw', 'parked')
PARKED = ('parked/ab528_gate', 'parked/vstripx')  # restored from kit history 21/12; must not be dropped


def tracked():
    out = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8', 'surrogateescape')
    return [p for p in out.split('\0') if p]


def main():
    fails = []
    files = tracked()
    for p in files:
        if JUNK.search(p):
            fails.append(f'junk tracked: {p}')
    tops = {p.split('/')[0] for p in files if '/' in p}
    for d in tops:
        if d.startswith('rude_tube_proj_') and d != 'rude_tube_proj_src':
            fails.append(f'variant outside rude_tube_variants/: {d}')
    for d in GEAR_DIRS:
        if d not in tops:
            fails.append(f'missing gear dir: {d}')
    for d in PARKED:
        if not any(p.startswith(d + '/') for p in files):
            fails.append(f'missing parked project: {d}')
    # every gear dir named in README / ci.yml must exist
    text = ''
    for f in ('README.md', '.github/workflows/ci.yml'):
        text += open(os.path.join(ROOT, f), encoding='utf-8').read()
    for m in set(re.findall(r'\b(mp573_gate|vstripx_src|VDLTS500_0_1_6|rude_tube_[a-z0-9_]+)(?=[/\s`)|,])', text)):
        if m.startswith('rude_tube_') and not os.path.isdir(os.path.join(ROOT, m)) \
                and not os.path.isdir(os.path.join(ROOT, 'rude_tube_variants', m)) and '{' not in m and not m.endswith('_'):
            if not m.startswith(('rude_tube_45502', 'rude_tube_proj_')):
                fails.append(f'referenced but absent: {m}')
        elif m in ('mp573_gate', 'vstripx_src', 'VDLTS500_0_1_6') and not os.path.isdir(os.path.join(ROOT, m)):
            fails.append(f'referenced but absent: {m}')
    for f in fails:
        print('FAIL', f)
    print('check_layout:', 'FAIL' if fails else 'PASS', f'({len(files)} files)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
