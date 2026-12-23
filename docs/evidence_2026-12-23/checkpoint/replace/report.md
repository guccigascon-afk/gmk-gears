# Replacing self-written kit parts with outside tools (trials)
Workspace: /tmp/claude-0/s/965460109556/scratchpad/replace (dl/ = untrusted clones, work/ = trial scripts, logs/queries.tsv = query log).
Rule: no trial = GUESS. All fits scored by the kit's own `gmk.py curve-check` on the CSVs the kit ships.

## 1. fit_curve.py / curve-check
### Triode, fit on 12AX7_ia_va.csv (GE, 218 points); RCA csv (124 points) is a holdout
Commands: `node koth.cjs <clone> <csv>`; `node vts.mjs <clone> <csv>`; `python -I py_fits.py x <csv> <AVT clone> <Koren_fitting.py>`; then `gmk.py curve-check tri.lib <NAME> <csv> --kind triode --max-err none --out -`.
| Fitter, licence, last commit | GE median/max % | RCA median/max % |
|---|---|---|
| kit `triode` | 6.22 / 72.56 | 5.77 / 70.40 |
| kit `triode --gm` | 5.47 / 251.78 | 5.24 / 72.32 |
| shipped 12AX7 card | 4.95 / 332.46 | 5.54 / 54.35 |
| lmfit recipe (BSD-3), same law and weights | 6.19 / 72.54 | 5.76 / 70.35 |
| VTSpicer (MIT in README, no LICENSE file), 2026-09-26, 1/I weights | 6.84 / 78.49 | 7.07 / 86.30 |
| VTSpicer, unweighted | 9.21 / 164.80 | 3.90 / 99.99 |
| kothf/tube-amp-cad koren-fit.js (MIT), 2026-12-23 | 9.84 / 175.54 | 3.94 / 100.00 |
| Muhaarnox/AVT5229 lm19 Koren (MIT), 2026-08-04 | 4.80 / 176.41 (its fitter dropped 21 points) | 5.56 / 91.11 |
| same, Dempwolf law (kit has no such card) | 2.78 / 1610.50 (own evaluation) | - |
| Gleb-Zaslavsky (MIT), 2023-11-20, bounds disabled in its code | 12.93 / 625.05 (own evaluation), MU=87532 | - |
None of the outside triode fitters accepts gm/mu points (`--gm`).
| Curve Captor tubefit.c koren5 (GPL), 2005 code; 3 C lines patched in a copy to compile | 4.44 / 166.89 | 5.52 / 89.40 |

No outside triode fitter beats the kit on both columns without a worse maximum. lmfit reaches the same minimum and adds parameter errors, saves about 0 lines.

### Diode, zener, BJT, JFET: ngspice as the device model + scipy least_squares (work/ngfit2.py, 31 lines, own glue)
`python -I ngfit2.py <kind> <csv> NAME [P]`, then curve-check on the same points (Ic/Id/I median / max %):
| Data | kit | ngspice+scipy |
|---|---|---|
| 1N4148 | 5.22 / 24.14 | 5.28 / 24.09 |
| 1N5817 | 10.95 / 15.84 | 11.12 / 15.93 |
| BAT54 | 5.49 / 18.96 | 5.37 / 19.07 |
| MBR0520L | 0.67 / 3.07 | 0.67 / 3.06 |
| 2N3904 | 3.17 / 5.35 | 3.04 / 5.14 |
| 2N4401 | 2.54 / 6.48 | 3.05 / 7.73 |
| 2N3055 | 6.86 / 12.37 | 5.72 / 8.26 |
| 2N6488 | 15.00 / 70.91 | 11.58 / 78.66 |
| 2N3906 (P) | 8.56 / 14.12 | 7.97 / 13.17 |
| 2N5087 (P) | 6.27 / 13.29 | 6.14 / 12.32 |
| 2N5486 | 3.53 / 6.12 | 3.82 / 5.86 |
| 2N4416 | 5.74 / 12.08 | 6.58 / 11.30 |
| 2N5460 (P) | 2.22 / 4.53 | 2.23 / 4.15 |
| synthetic zener made by ngspice, 12 points | 9.29 / 51.54 | 0.00 / 0.01 |
| synthetic BJT, 3 Vce, known card | 0.00 / 0.01 | 0.00 / 0.02 |
(First 7 rows and 2N5486 were run with ngfit.py, the earlier 1-card version of the same method.)
| 1N4148, datasheet2spice 2026-05-21 (Apache-2.0), closed form from one point | 5.22 / 24.14 (kit) | 29.07 / 80.26 |

Kit defect found: `fit_curve.py zener` uses a breakdown law that ngspice does not (on data made by ngspice: kit card 51.54 % max, ngspice-in-the-loop 0.01 %).
Lines: fit_diode.. fit_jfet = 166 (tools/fit_curve.py 101-266); replacement 31. Net about -135. Not covered: triode `--gm`, CSV reader, refuse-by-eye rule, evidence file, thresholds. Kit selftest strings (VAF=100, LAMBDA=0.01 locks) not run against it.

## 3. gmk/anchor.py (669)
It reads targets.tsv (10 columns, fit/holdout rows with sources), measures each row with the DK engine (thd, out level, FR, DC, GR/tau, wav null/FR), applies tolerances and stamps the evidence; `fit-physical` tunes fixture values on fit rows.
### Trial: pytest 9.2.0 (MIT) + ngspice through `gmk spice`, 26-line runner work/test_targets.py
`CLIP=clip GMK=.. ARGS=.. python -m pytest -q test_targets.py` on a diode clipper with 5 targets, one meant to fail.
kit: `=> FAIL (1) (fit=1, holdout=4, fails=1)`; pytest: `1 failed, 5 passed` with the same failing row T5 (2.763 vs 2.762 % THD).
Not covered: gr_db, tau, wav_null_db, wav_fr_db (needs the DK engine for a WAV), percent tolerances, -72 dBc floor, src_id check, netlist/targets/DSP stamps read by `check --release`, --json, fit-physical, assumptions list.
### Trial: frictionless 5.21.0 (MIT) table schema for parse_targets (80 lines); 12-line YAML + 15-line Python
16 injected errors: kit rejects 16, frictionless rejects 11; it accepts nan, inf, negative tol, `f=0`, `f=abc`.
(tol pattern and bounds could be tightened to catch nan/inf/negative tol; cond values need Python.)
### Trial: CACE 2.13.0 (PyPI 2026-09-23; repo licence not read)
`cace clip.yaml -s schematic`: stops with `KeyError: 'PDK_ROOT'`. Source: only xschem `.sch` templates work; `.spice` hits `err("TODO: Implement substitution for spice templates!")`. Reject.

## 2. sources.py (659), study.py (253)
| Tool | Trial | Covers | Misses |
|---|---|---|---|
| dsh-rep-verify 0.1.21 (Apache-2.0, npm, 2026-12-23) | `node lib/bin.js <fixture>.rep.json` on its 20 shipped fixtures: see log below | body hash, verbatim quote anchor, hash chain, sealed record | fetch, wayback fallback, search plan from gap tables, class coverage, images, ACCEPT_SRC, BLOCKED rule. Records are written by a DeepSeek Harness service, so the kit would need its own writer |
| King-Jaeyong/csr2-research-toolkit (MIT, 2026-12-06) | `python -I led.py <clone>` | page re-captured with changed text -> SOURCE_CHANGED_ANCHOR_EDITED; a missing anchor is refused | text edited inside its store NOT noticed; no quote check, fetch, plan or class coverage |
| tmolavi/scholar-provenance (MIT) | not run | GUESS: manuscript writing aid | |
| jinxuansama/evidence-ledger (MIT) | not run: its README asks people not to give the code to Claude; only the README was read | GUESS: hash + exact excerpt audit | fetch, plan |
study.py is project telemetry and template-hole checking; no candidate searched for beyond the ledger queries (not reached).
Net lines: 0. The hash/quote/chain part is about 60 lines of 659 and an adapter would be about as long (estimate).
