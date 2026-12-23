# patch_kit.py KITDIR: replace fit_diode/zener/bjt/jfet by the ngspice-in-the-loop fitter, keep the CLI output format
import sys
p=sys.argv[1]+'/tools/fit_curve.py'; s=open(p).read(); n0=len([l for l in s.splitlines() if l.strip()])
i=s.index('def _diode_iv('); j=s.index('TRIODE_LO, TRIODE_HI')
src=open('/tmp/claude-0/s/965460109556/scratchpad/replace/work/ngfit2.py').read()
body=src[src.index('SPEC={'):src.index("if __name__=='__main__'")].replace('def fit(kind,d,pol=','def fit_device(kind,d,pol=')
s=s[:i]+'# ngspice is the device model: the fit and curve-check use the same law\n'+body+'\n\n'+s[j:]
a=s.index("    if mode == 'diode':\n"); b=s.index("    else:\n        d = _read_csv(csv_p, 3)\n        small = None")
s=s[:a]+"""    if mode in SPEC:
        two = mode in ('diode', 'zener')
        d = _read_csv(csv_p, 2 if two else 3, 4 if mode == 'bjt' else None)[:, :2 if two else 4 if mode == 'bjt' else 3]
        body, _, mx = fit_device(mode, d, opt['--pol'].upper(), float(opt['--t']))
        lab = '' if two else 'Vbe' if mode == 'bjt' else 'Vgs'
        rng = f"{d[:,0].min():g}..{d[:,0].max():g}V" if two else f"{lab}[{d[:,0].min():g},{d[:,0].max():g}]V"
        print(f"* gmk: UNVERIFIED src={opt['--src']} fit_range={rng} max_err={mx:.2f}%")
        card = f".MODEL {opt['--name']} {body}"
        print(card)
"""+s[b:]
s=s.replace("    vt = 1.38064852e-23 / 1.6021766208e-19 * (float(opt['--t']) + 273.15)\n",'',1)
open(p,'w').write(s); print('non-blank lines',n0,'->',len([l for l in s.splitlines() if l.strip()]))
