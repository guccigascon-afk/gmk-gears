# patch_batch.py KITDIR: curve-check runs ngspice once for all points (diode, zener, bjt, jfet, triode); '@i' marks each point, 'destroy all' stops a failed op from printing the previous value
import sys,re
p=sys.argv[1]+'/tools/fit_curve.py'; s=open(p).read(); n=lambda s:len([l for l in s.splitlines() if l.strip()]); n0=n(s)
a=s.index("          for idx, row in enumerate(data):\n            cir = os.path.join(td, f'p{idx}.cir')"); b=s.index("        has_any_hfe = any(",a)
new='''            two = kind in ('diode', 'zener'); sgn = -1 if pol.upper() == 'P' else 1
            if two: head, names, pr, inst = 'V1 a 0 0', ('V1',), 'i(V1)', f'D1 a 0 {model_name}'
            elif kind == 'bjt': head, names, pr, inst = 'VB b 0 0\\nVC c 0 0', ('VB', 'VC'), 'i(VC) i(VB)', f'Q1 c b 0 {model_name}'
            elif kind == 'jfet': head, names, pr, inst = 'VG g 0 0\\nVD d 0 0', ('VG', 'VD'), 'i(VD)', f'J1 d g 0 {model_name}'
            else:
                import dk_engine as _dk
                lib_p = os.path.join(td, 't.lib'); open(lib_p, 'w', encoding='utf-8').write(model_card + '\\n')
                tp = dict(_dk.TRIODE_DEF); tp.update(_dk.parse_models(lib_p)[model_name.upper()][1])
                head, names, pr = 'VG g 0 0\\nVP p 0 0', ('VG', 'VP'), 'i(VP)'
                inst = f'B1 p 0 I={{(V(p,0) > 0) ? (2/{tp["KG1"]:g})*pwr(max((V(p,0)/{tp["KP"]:g})*ln(1+exp(min({tp["KP"]:g}*(1/{tp["MU"]:g}+V(g,0)/sqrt({tp["KVB"]:g}+V(p,0)*V(p,0))),50))),0),{tp["EX"]:g}) : 0}}'
            ctl, pts = [], []
            for i, row in enumerate(data):
                x, meas, ib = list(row[:len(names)]), row[len(names)], row[3] if kind == 'bjt' and len(row) >= 4 else None
                if kind in ('bjt', 'jfet') and sgn < 0 and x[1] > 0:
                    x, meas = [-abs(x[0]) if kind == 'bjt' else abs(x[0]), -abs(x[1])], -abs(meas); ib = None if ib is None else -abs(ib)
                lab = f'V={x[0]:g}V' if two else ','.join(f'{q}={y:g}' for q, y in zip({'bjt': ('Vbe', 'Vce'), 'jfet': ('Vgs', 'Vds')}.get(kind, ('Vg', 'Va')), x))
                pts.append((lab, meas, ib)); ctl += [*(f'alter {q} = {y:g}' for q, y in zip(names, x)), 'destroy all', f'echo @{i}', 'op', f'print {pr}']
            card = '' if kind == 'triode' else f'.option tnom={temp_c:g}\\n.temp {temp_c:g}\\n{model_card}\\n'
            cir = os.path.join(td, 'batch.cir')
            open(cir, 'w', encoding='utf-8').write('\\n'.join(['* verify', card + head, inst, '.control', *ctl, '.endc', '.end', '']))
            ng = shutil.which('ngspice_con') or shutil.which('ngspice')
            _to = float(os.environ.get('GMK_TIMEOUT', '60') or '60')
            try: r = subprocess.run([ng, '-b', cir], capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=td, timeout=_to)
            except subprocess.TimeoutExpired:
                print(f'FAIL timeout after {_to:g}s (ngspice)', file=sys.stderr); sys.exit(3)
            if r.returncode > 1 or (r.returncode != 0 and 'error' in (r.stderr or '').lower()):
                print(f'FAIL curve-check: ngspice exited with rc={r.returncode}: {(r.stderr or r.stdout).strip()[:200]}', file=sys.stderr); return False
            got = {int(q.split('\\n', 1)[0]): [-float(y) for y in re.findall(r'^i\\(v\\w\\) = (\\S+)', q, re.M)] for q in r.stdout.split('@')[1:]}
            nan = float('nan')
            for i, (lab, meas, ib) in enumerate(pts):
                v = got.get(i, [])
                val = v[0] if v else nan
                hfe = kind == 'bjt' and ib is not None and abs(ib) > 0
                if not v or (hfe and len(v) < 2): rows_out.append((lab, meas, nan, nan, nan, None)); continue
                h = None
                if hfe:
                    hd, hs = abs(meas / ib), abs(v[0] / v[1]) if abs(v[1]) > 1e-18 else nan
                    h = (hd, hs, abs(hs - hd) / max(hd, 1e-12) * 100.0)
                rows_out.append((lab, meas, val, val - meas, abs(val - meas) / max(abs(meas), 1e-12) * 100.0, h))
'''
s=s[:a]+new+s[b:]; open(p,'w').write(s); print('non-blank',n0,'->',n(s))
