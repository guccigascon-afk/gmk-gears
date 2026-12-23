W='/tmp/claude-0/s/965460109556/scratchpad/replace/'
p=W+'work/cov_rows.py'; s=open(p,encoding='utf8').read()
for a,b in (("; SELTEST","; 13 kit tests: same verdicts on original and patched copy, test_slim_portable fails on both; full selftest with patches not run"),
 ("'JAFIT'","'yes (jafit, JAmodel_Python, PyOpenMagnetics; pyjam read only)'"),("'JACMD'","'jafit: 464 evaluations in 600 s, 19 convergence errors, best 2.1394 = start point; JAmodel_Python on the same loop: DE 24 s, error 3.41 % of Bmax, parameters off the known truth; PyOpenMagnetics: custom material accepted, L follows permeability, leakage doubtful (report 15)'"),
 ("'GPL-3, run only'","'jafit GPL-3 run only; JAmodel_Python, pyjam, PyOpenMagnetics MIT'"),("'JAVER'","'KEEP kit core; no tool gives curve + leakage + capacitance from datasheet numbers'"),
 (" A2VT)",", analog-to-vst)"),(" A2VC","; analog-to-vst: cargo test 9 passed, own clip circuit null -105 dB, no tube/JFET/transformer in its solver"),
 (" PBT)",", DawDreamer)"),(" PBC","; DawDreamer blocks 1..4096 differ by 1.19e-07; state kept over stop/start found (blocksize_verdict.txt)"),(" PBV","; OPTION DawDreamer (GPL-3, run only) for block tests"),
 ("KEEP gmk abx; OPTION","abx was removed in feat/kit-diet: use os-pick; OPTION")):
    if a not in s: print('missing',a)
    s=s.replace(a,b)
open(p,'w',encoding='utf8').write(s)
q=W+'proposal_items.tsv'; L=[l.split('\t') for l in open(q,encoding='utf8').read().rstrip('\n').split('\n')]
R={'OpenMagnetics':('done','OPTION, not proven. PyOpenMagnetics 1.8.0 MIT: custom lamination material accepted, L 17.2/27.4/39.0 mH for mu 4000/8000/16000 (work/om/xf.py). Capacitance returned, not checked. Leakage doubtful: interleaving changed it by 4 % or less'),
'pyjam':('done','REJECT. Both MIT. JAmodel_Python: DE 24 s, 3.41 % of Bmax on the Altair loop, true parameters not recovered; at the truth its loop is 29.67 % off (convention or start state not resolved). pyjam read only (2021)'),
'lcapy':('done','REJECT. Matches ngspice ac within 6e-08 dB; 3 planted netlist faults: it reads the same faulty netlist and agrees again. netgen finds these (work/lc/lc.py)'),
'Hypothesis':('queued','not run. Next: wrap work/closedloop.py parameters in @given and compare with the 5 fixed seeds'),
'pyloudnorm':('done','REJECT by reading, not run: the kit has no loudness code, only one RMS-match line in abx, which feat/kit-diet removes; 0 lines deleted'),
'optuna':('done','scipy is enough: joint fit 5.3 s, RC-stage gain error rms 2.95 to 0.30 dB (-0.36..+0.66), Ia median 2.68 to 2.94 %. optuna 41 s, gain rms 0.24 but Ig2 median 183 % (Ig2 was not in its cost). Fitted on the 100k rows only, the 220k rows stay 2.2 to 4.2 dB low, so use both blocks. Next: check card work/ef/joint.lib with gmk.py spice ac (not done)'),
'RapidCheck':('queued','not run; dsp-props (BSD-3) already has a block-split check. Next: only if dsp-props is rejected'),
'schemdraw':('queued','only cloned (schemdraw 761f92d, netlistsvg d3518f1 MIT). Next: draw REDD47_R1.net with netlistsvg'),
'Electrona':('done','REJECT. No licence file. Reads .utd files and ranks tubes by summed error; no vari-mu law or fit. Sample .utd files are type 5749'),
'dsp-props':('done','OPTION, README read, not run. 8f77061, BSD-3, alpha; dp.streaming checks random block splits; found pedalboard issue 539'),
'JAES 2021':('done','Partly read. Its parameters were fitted to measurements on a Fasel inductor; needs vin/vout of a real part. Whether B-H curves can replace that is GUESS'),
'Holters & Z':('queued','not read: dafx.de reset the connection. Next: https://dafx16.vut.cz/dafxpapers/08-DAFx-16_paper_10-PN.pdf'),
'ADAA':('queued','not read, not tried: dafx.de reset the connection. Next: the hsu-hh.de copy, then P1_OD2'),
'wdf_compiler':('queued','not read. Next: https://dafx26.mit.edu/assets/papers/DAFx26_paper_23.pdf'),
'trailofbits':('queued','c8b8821 cloned, licence CC-BY-SA-4.0, both named plugins exist, contents not read. Next: read dl/trailofbits_skills/plugins/{differential-review,mutation-testing}')}
for l in L[1:]:
    if l[-1]!='queued': continue
    for k,(st,r) in R.items():
        if k in l[0]: l[2]=r; l[3]=st; break
open(q,'w',encoding='utf8').write('\n'.join('\t'.join(l) for l in L)+'\n'); print([l[0] for l in L if l[-1]=='queued'])
r=open(W+'report.md',encoding='utf8').read(); i=r.index('## Verdicts')
r=r.replace('ltspice-mcp-addon check_deck: not run (GUESS)','ltspice-mcp-addon static_checks: run, see 16'); i=r.index('## Verdicts')
r=r[:i]+'''## 15. Transformer, EF86, lcapy, pyloudnorm (owner's second list)
Results are in proposal_items.tsv, one line per item. Commands: work/ja/run.sh, work/ja2/t.py, work/om/xf.py, work/ef/joint2.py (output joint2.out), work/lc/lc.py.
- The EF86 gain table was read by eye from the Mullard scan, page 1 (12 rows). The joint card is checked by a Python copy of the kit law only, not by gmk.py spice ac.
- Joint fit on every second row predicts the other rows within 0.75 dB; from the 100k block to the 220k block it misses by 2.2 to 4.2 dB.
- The transformer capacitance and leakage were not checked against a formula or a measured part.

## 16. Validation, RTSan and small trials
- Block size, state after stop/start, free(): blocksize_verdict.txt. The block-size difference in section 9 (1.04) is the kept state, not a block-size fault. logs/hph_validate.txt is another plugin (V-STRIP X); RudeTube is logs/hph_rude.txt.
- RTSan on the engine: clean, 5/5 planted faults caught; rt_guard 2/5. nanobench 14.8-20.4 us/sample on a busy machine.
- HART 2165e2e: 3/3 planted faults caught. plugin-bench 97f64af: read, not run. analog-to-vst f5a9d8d: 9 tests passed, no tube, JFET or transformer.
- ltspice-mcp-addon 83f82c6 static_checks on the 5F1 deck: beyond ngspice only duplicate names and floating nodes. REJECT.

'''+r[i:].replace('## Verdicts (sections 1-7 only; the current table is coverage.tsv)','## Verdicts (OUT OF DATE, sections 1-7 only; use coverage.tsv)',1)
open(W+'report.md','w',encoding='utf8').write(r)
