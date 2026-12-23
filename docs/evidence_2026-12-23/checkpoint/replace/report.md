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

### 1b. ngfit2.py in a kit copy, batching, closed loop (resume)
- `work/patch_kit.py kc/b`: one ngspice-in-the-loop fitter for diode, zener, BJT, JFET. fit_curve.py non-blank lines 635 -> 491. `logs/fitcases.txt`: 27/27 fit cases PASS on both copies. Costs: fitting now needs ngspice; 2N5089 (max 6.45 -> 8.28 %), 2N4416 (median 5.74 -> 6.61 %) and 2N5485 (median 3.89 -> 4.28 %) get slightly worse.
- `work/patch_batch.py`: curve-check starts ngspice once per file, not once per point. `logs/batch.txt`: diode, zener, NPN, PNP, JFET, triode, 50 points each: same values except the last printed digit; whole command 0.93-1.09 s -> 0.62-0.74 s; -34 lines. Points are marked and `destroy all` runs before each `op`, so a failed point cannot take its neighbour's value; I did not plant a failing point.
- Both patches: 635 -> 457 (-178).
- `work/closedloop.py` (idea from ilo-love7/mosfet-spice-extraction, MIT, 20a80e1; no code copied): known card -> ngspice -> 1.5 % noise, 5 seeds -> fit -> error against the noise-free truth. Worst curve error kit / ngfit2: diode 1.01 / 1.03, **zener 72.90 / 1.16**, BJT 2.13 / 2.04, JFET 1.45 / 1.23 %. Noise-free zener: kit 1.00, ngfit2 0.00 %.
- Same test, limit of both fitters: single parameters are not recovered even when the curve is (zener IS, BV, IBV; BJT RB, RE, ISE). Judge a card by its curve, never by one parameter.
- The simulator inside ngfit2 also made the test data, so this proves recovery, not that the model form suits a real part.

### 1c. Kit tests on the patched copy
- `logs/selftest_patched.txt` (patch_kit.py only, sibling folders missing in both copies) shows new FAIL lines against the unmodified copy. Cause: kit/MANIFEST stores the hash of tools/fit_curve.py. Control: a copy with only a comment added to that file also fails (coverage_matrix, dsp_stamp, release_attacks, n5_gate_hardening, gate_integrity).
- `work/seltests.sh`, sibling folders present: 13 tests that touch fitting or the gates, on the unmodified kit and on both patches plus `gmk.py manifest --update`. Same verdict on all 13: 12 pass on both; test_slim_portable fails on both ("make_slim.py builds"; that script was not in the copies).
- So a real patch needs `manifest --update` in the same commit.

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

### dsh-rep-verify run
All 17 invalid fixtures: `RESULT FAILED` rc=1 (tampered snapshot, broken audit chain, bad quote hash, broken seal); 3 valid: `RESULT verified` rc=0. Log logs/rep_all.txt.

## 4. Netlist checks
SKiDL 3.1.0 (MIT) ERC through a 21-line .net reader (work/skidl_erc.py); TS500.net with one injected defect each (work/mk.py). audit_netlist.py without / with `--golden` vs new SKiDL messages:
| Defect | audit_netlist | with --golden | SKiDL ERC |
|---|---|---|---|
| duplicate ref, part without value, unreadable value | caught (3/3) | caught | missed (3/3) |
| duplicate pin, pin without net, floating net, wrong net on a pin | caught (4/4) | caught | caught (4/4) |
| changed value, removed part | missed | caught | missed |
| op-amp supply pin open | missed | only as a change vs golden | caught: `Unconnected pin: POWER-IN pin 4/4 of OPA2134/MAIN_U1` |
| two op-amp outputs shorted | missed | only as a change vs golden | caught: `Pin conflict on net DRIVE_INV_OUT ... OUTPUT connected to OUTPUT` |
SKiDL is an extra S1 check (+21 lines), not a replacement; the clean netlist gives 19 unconnected-pin warnings (open throws).
spice-lint (MIT, 2026-08-21): `bin/spice-lint deck.cir` on two decks from `gmk spice deck`: `netlist propre` (clean); on the kit's .net format: 51 errors (330R values, no .end). Lints decks only; saves 0.
netgen-lvs: tested in round 2 of the earlier survey (100/100), not repeated.

## 5. Measuring a built plugin (ear.py 337, ospick.py 418, audit-4b)
Test plugin: scratchpad/sync3/build-rel/.../V-STRIP X.vst3 (Linux), nothing modified.
- pedalboard 0.9.26 (GPL-3, test use only): `python -I work/pb.py "<vst3>"` -> `loaded V-STRIP X 0.7s 17 params`; `H2..H5 dBc [-31.8 -40.4 -48. -57.8]`; `gmk ear --thd` on the same WAV gives the same four values. It can only render; the kit's verdict table stays.
- headless-plugin-host `hph` 0.1.0 (MIT, last commit 2026-12-23, created 2026-11-05, 10 stars). Built from source after a partial read (build scripts; search for process spawns and network calls), not a full audit of 49k lines:
  `CARGO_HOME=$W/cargo CARGO_TARGET_DIR=$W/hph-target cargo build --release --locked -p hph-cli -j 3` (3m50)
  `xvfb-run -a hph-target/release/hph validate "<vst3>" --sample-rate 48000` -> `Summary: 8/9 checks passed (1 failed)`; zero audio-thread allocations; bypass null -400 dBFS.
  Failed check: `recovery AC = -73.6 dBFS vs nominal -15.2 dBFS` after a +24 dBFS burst. NOT diagnosed: could be slow compressor release or a real latch. Worth a check by the plugin's owner.
  `hph analyze "<vst3>" thdn` -> `THD=15.9763%`, H2 -17.86 dBc. Its test level was not checked, so this is NOT comparable with the pedalboard run.
  Covers: host checks, THD/FR/IMD/dynamics numbers, A/B compare, TOML regression suites, MCP. Not seen: comparison with a circuit oracle, kit ear thresholds, NMR-based oversampling choice.
- Net lines: 0 removed. Use hph as an extra S4 check beside pluginval.
- JClones/VST3PluginAnalyzer (MIT, 2026-11-11), Plugalyzer (GPL-3, 2026-10-31), Conceptual-Machines/plugin-analyser (MIT, 2025-12-01, README lists macOS/Windows only): cloned, NOT run = GUESS.

## 6. Build templates: NOT TRIED (GUESS)
Pamplejuce (MIT, 2026-12-14) README and top of CMakeLists.txt read only: C++23, JUCE 9, Catch2, pluginval, signing, 305 lines of workflow. The two DSP bases have CMakeLists of 47 and 49 lines, so little to save there.

## 7. Agent skills: first search (trials are in section 9)
GUESS from names, descriptions and sizes only. Read before installing:
- shortwavlabs/agent-skills (2026-12-19, no licence file at repo root): circuit-to-dsp, spice-circuit-modeling, juce-plugin, vintage-dsp-modeling, guitar-gear-qa
- kunitoki/sonic-skills (public domain, 2026-05-21): audio-performance-debug, audio-dsp-review, juce-review, vst3-review
- iPlug3/audio-plugin-dev-skills (MIT, 2026-02-11): validate-pluginval, validate-vst3
- aklofas/kicad-happy spice (MIT); rolandzwaga/krate-audio testing-dsp-analysis (MIT); mcorbett51090/RavenClaude audio-dsp-engineering (MIT)
Command form printed by the CLI: `npx skills add <owner/repo>`. No `npx skills add` was run.

## 8. Solver / SIMD / oversampling (added on resume; scripts simd/, results logs/simd_*.txt, logs/os.txt)
Method: copy of the CPU study v2 kernel; only its exp/log/atan are swapped (tkm.h). All built with g++ 13 -O3 -march=haswell -maes -mpclmul. Best of 5 interleaved rounds, machine load 2.4-4.4.
Null = worst channel against the fully converged solver. A null is limited here by 32-bit output, so -140 means equal.

| math library | licence | TR 1k -18 us | TR 15k 0 us | P1_OD2 15k 0 us | null dB (three signals) |
|---|---|---|---|---|---|
| shipped DSP | own | 17.74 | 42.06 | 45.15 | -152.2 / -32.2 / -24.6 (failed solves) |
| hand-written | own | 5.70 | 13.81 | 14.06 | -140.4 / -140.6 / -137.9 |
| Highway 76ba82a | Apache-2.0 or BSD-3 | 6.16 | 16.36 | 17.20 | same |
| Eigen (gitlab head) | MPL-2.0 | 6.26 | 16.31 | 16.39 | same |
| glibc libmvec (Linux only) | LGPL | 6.84 | 14.18 | 15.25 | same |
| SLEEF 7623d6c | BSL-1.0 | 6.80 | 18.05 | 19.23 | same |
| xsimd 45f13a7 | BSD-3 | 7.08 | 20.15 | 21.39 | same |
| VCL2 6675774 (other run; hand 5.63/14.14/14.35) | Apache-2.0 | 5.87 | 15.77 | 16.86 | same |
| Highway FastExp/FastLog/FastAtan (other run; hand 5.78/13.70/14.84) | same | 5.37 | 12.63 | 13.31 | -92.7 / -111.1 / -107.8 |

- Accuracy, max relative error: hand 2e-14..8e-14, all libraries about 1e-16..4e-16.
- ISPC 1.22 (apt, BSD-3): rejected. Its double exp/log/atan/pow are calls to scalar libm (`nm` shows them): 19-53 ns per 4 values against 3-6.
- Small solve: kernel block elimination 36 ns for both channels including forming I+KJ; Eigen partialPivLu 6x6 twice 470 ns, solve only. Keep our own.
- ARM: SIMDe 587e10c (MIT) compiles gmk_dk_tubes.h UNCHANGED for aarch64 (zig c++ 0.17.1; 13 changed lines in the runtime header). Under qemu: 0 failed solves, null -154 dB or better. Speed on real ARM NOT measured.
- No library covers the whole kernel (tube law + Newton + state update). What libraries can take over: the 3 math functions (about 45 lines) and the ARM port.
- MSVC not built.
- Oversampling: hiir 10/4/3 against the kit FIR: delay 5.5 against 78.8 samples at 1 kHz (8.7 at 15 kHz, so not linear phase), 66 against 109 ns per sample, worst alias -160.6 against -154.5 dBc, both flat to 21.5 kHz.
- Read, not run: RAMA (MATLAB code only), valveforge (its README says no general solver and no code generator yet), fastops (array API), fmath (no licence file seen), KFR (GPL-2 or paid).
- KVR thread 620136: Cytomic has a private LTspice-netlist to C++ generator, not published. It names LiveSPICE and Halite as public ones.

## 9. Skill trials (S1 and S4)
**S1, statement order (shortwavlabs spice_order_stress.py + spice_manifest.py, NO LICENCE FILE so run only, not adoptable).** Input: `gmk spice deck` of RUDETUBE_R7.net plus `.op`.
`python3 -I spice_order_stress.py op.cir --count 60 --out ords --engine 'ng=ngspice -b {deck}'` -> "ng: 60 pass, 0 failed, 0 wrong-state of 60 runs". All 59 printed values identical over the 60 orders (largest spread 0.0). One changed resistor -> "MANIFEST FAILED (1 mismatches): do not simulate".
The kit has no order stress; re-implementing the idea is small. Never copy the script without the author's permission.

**S4, dsp_harness.py from cwalo/audio-dsp-skills (MIT, f9adc73, 1192 lines, numpy only)** on the real RudeTube.vst3 hosted by pedalboard (work/s4_harness.py, logs/s4_harness.txt):
- 48 kHz: alias PASS, worst spur -79.4 dBFS with a 13.35 kHz tone; clicks PASS; chaos PASS.
- 96 kHz: alias FAIL against its -70 dBFS gate, worst spur -52.0 dBFS, but the tone is 26.7 kHz, above hearing. A lead, not a proven fault.
- Planted NaN: caught (rc 1). Planted single-sample click of 0.2: MISSED (rc 0). Do not use its click gate as the only click test.
- Block size: my run with separate host calls failed; one call with buffers of 32, 61, 64, 127, 512 and 1024 is bit-identical (logs/s4_blk.txt). The difference decays within about 60 ms after a reset. Cause (wrapper or plugin) NOT established.
- `hph validate`: 8/9. It prints PASS for block-size invariance beside "Max delta across block sizes: 1.04", so its verdict line is not a usable gate. Real-Time Safety FAIL: 1 free() inside process(). Post-reset delta 0.48. These three are leads for the DSP role, not confirmed defects.

Skills read, not adopted: kunitoki/sonic-skills (Unlicense; review checklists, useful as a second reader), iPlug3 validators (MIT; wrappers of pluginval, validator, clap-validator), krate-audio testing-dsp-analysis (MIT; tied to its own C++ helpers), VibeST guitar-amp-dsp-lab (no licence file), RavenClaude (general business skills in what I listed), kicad-happy spice (needs KiCad files).

## 10. Netlist to C++
- **NDK-Framework (MIT, 9834ad5): RUN.** Generates C++/Eigen from JSON; also generates a triode stage that compiles, although the README says WIP. Its own Big Muff example gives NaN at sample 0 (48, 96, 384 kHz; -O0 and -O3). With the supply ramped up by my driver it runs, but DC is -0.0001 V vs 4.2416 V in ngspice and the fundamental is 17.5 dB low. Cause not found; it may be my use of it. 710-755 ns/sample for 3 nonlinear ports. REJECT.
- **circuit-to-dsp (MIT, 53fb9d4): read.** RC/RLC/diode/ideal op-amp only; no tube, transistor or transformer. Image reading covers three RC fixtures. REJECT.
- **Melange (GPL-3): read.** Triode, pentode, transformer, netlist in, Rust out. docs/GENERATED_CODE_LICENSE.md puts the OUTPUT under GPL-3.0-or-later. Cannot ship.
- **Celine / CelineEngine (AGPL-3, 57c7454): read.** C++23 DK engine with triode, pentode, transformer. Cannot ship.
- **pedalkernel (AGPL), LiveSPICE and SpiceForge (MIT, C#, run-time simulators, no C++ output): not run (GUESS).**
Result: no permissively licensed generator that covers tubes and transformers was found; keep `gmk dk`.

## 11. BOM compare
work/bom_trial.py, 71-part RUDETUBE_R7 netlist, 6 planted faults: kit bom-diff 6/6. BOMDiff (MIT, e4d52a6) stops on reference K1P1; with such references removed 4/6 (misses DNP-but-present and wrong quantity). KEEP the kit.

## 12. Owner's tool proposal: trials
- **pcbparts-mcp (MIT, 1932e47), hosted endpoint, `work/mcp.sh`: RUN.** NE5532: finds the part; `jlc_get_pinout C7426` gives 1 OUT1, 2 IN1-, 3 IN1+, 4 VCC-, 5 IN2+, 6 IN2-, 7 OUT2, 8 VCC+, the standard dual op-amp order our netlists use for OPA2134. 6AS6 and EF86: 0 results at JLC and CSE; Mouser returns an unrelated inductor (1206AS-6N8J) and resistor (ERJ-H3EF8662V). OPTION for solid-state parts, useless for tubes. A wrong part comes back without a warning, so check the returned part number.
- **universal-netlist run_erc (Apache-2.0, npm 2.0.2): RUN on the 11 faulted TS500 netlists** (`work/unl_erc.py`, `logs/unl_erc.txt`; telemetry off with OTEL_SDK_DISABLED=true). Clean: 0 messages (SKiDL: 19 warnings). Caught by run_erc: floating net, wrong net on a pin, open op-amp supply, two outputs shorted. Duplicate ref and duplicate pin stop at its loader. Missed: pin without net, removed part, changed value, bad value, no value. SKiDL catches the pin without net and runs in Python; universal-netlist needs Node plus a converter (about 25 lines, file hash included). Pin types come from my converter in both trials.
- **ltspice-mcp-addon static_checks: run, see 16.** I did not check whether it runs as is.
- **jafit (GPL-3, 561b089): see section 15.**
- **safe-tube-model-fit (MIT, 314b398): RUN** (`work/stm.py`). 12AX7: GE 4.44 / 166.89 %, RCA 5.52 / 89.40 % (kit 6.22 / 72.56 and 5.77 / 70.40). 6AS6, 793 paired points: Derk 4.91 / 48.05, DerkE 4.71 / 58.16 %; the shipped 6AS6 card on the same points 5.38 / 40.39 %. Its law is not in `gmk dk`. REJECT.
- **SymPy cse (BSD-3): RUN** (`work/symcse.py`, `work/cse_bench.cpp`) on the pentode law. Same count of exp, log, pow, atan as the hand code; 77.2 vs 76.4 ns; largest difference 1.2e-15. No speed gain. It does confirm the hand-derived Jacobian, so it can serve as a test.

## 13. Opto and vari-mu data (two rounds: GitHub, Zenodo, DataCite, web)
- **Opto: the document's "no open dataset" is wrong for whole units.** Zenodo, all CC-BY-4.0, input/output recordings: SignalTrain LA-2A (3824876, 20.7 GB), CL 1B (6497085, 6.6 GB), SA-2A (19720792, 18.4 GB). Not downloaded. For a bare cell: CdS cell resistance against light, 765 points (22668408, 0.3 MB); static only. I found no open attack/release data for a T4B, VTL5C3 or NSL-32 cell.
- **Vari-mu: no open curve data found** in these stores. A published law exists: Reefman, "Spice models for vacuum tubes using the uTracer" (dos4ever.com Theory.pdf, section 5): two Koren currents in parallel, mu values about 3.5 apart, second share 0.05-0.1. Two PENTODE lines in parallel should express it without new kit code; not tried (GUESS). Curves would have to be digitized from a datasheet.
- **audio-projects/tube-models (no licence file, 618a459)** ships measured uTracer files, so measure only, do not copy. Kit 12AX7 card on its ECC83: median 19.52 / max 57.37 % (a fresh kit fit: 2.40 / 37.49). Kit 12AU7 card on its ECC82: 4.51 / 30.35 % (fresh fit 1.45 / 12.27). One tube each; I did not separate tube spread from card error.

## 14. circuit-codex amp corpus as a ready regression test
The kit already takes tube cards from TheAnalogMaker/circuit-codex (CC0). It also holds 44 amp netlists (CC-BY-SA 4.0) with voltages from factory charts and a checker (MIT). a7f4834, `python -I pipeline/verify_amps.py`: 44 amps, 474 chart nodes, 1.2 s, 0 failures. With the plate and screen laws of 17 kit cards put in (`logs/codex_kitcards.txt`): median error 2.95 % (its own cards 3.10 %), 0 nodes outside tolerance; the 15 FAIL lines are its stored worst-deviation numbers changing. Many of the kit cards come from the same archive, so this is a strong check only for the cards the kit fitted itself. ADOPT as a test; run it from a clone, because CC-BY-SA files should not go into the product.

## 15. Transformer, EF86, lcapy, pyloudnorm (owner's second list)
Results are in proposal_items.tsv, one line per item. Commands: work/ja/run.sh, work/ja2/t.py, work/om/xf.py, work/ef/joint2.py (output joint2.out), work/lc/lc.py.
- The EF86 gain table was read by eye from the Mullard scan, page 1 (12 rows). The joint card is checked by a Python copy of the kit law only, not by gmk.py spice ac.
- Joint fit on every second row predicts the other rows within 0.75 dB; from the 100k block to the 220k block it misses by 2.2 to 4.2 dB.
- The transformer capacitance and leakage were not checked against a formula or a measured part.

## 16. Validation, RTSan and small trials
- Block size, state after stop/start, free(): blocksize_verdict.txt. The block-size difference in section 9 (1.04) is the kept state, not a block-size fault. logs/hph_validate.txt is another plugin (V-STRIP X); RudeTube is logs/hph_rude.txt.
- RTSan on the engine: clean, 5/5 planted faults caught; rt_guard 2/5. nanobench 14.8-20.4 us/sample on a busy machine.
- HART 2165e2e: 3/3 planted faults caught. plugin-bench 97f64af: read, not run. analog-to-vst f5a9d8d: 9 tests passed, no tube, JFET or transformer.
- ltspice-mcp-addon 83f82c6 static_checks on the 5F1 deck: beyond ngspice only duplicate names and floating nodes. REJECT.

## Verdicts (OUT OF DATE, sections 1-7 only; use coverage.tsv)
| Part | Best candidate | Tested | Net lines | Verdict |
|---|---|---|---|---|
| fit_curve diode/zener/BJT/JFET | scipy + ngspice as the model (work/ngfit2.py, own glue) | yes | about -135 | adopt after kit selftest passes with it |
| fit_curve triode | lmfit | yes, same minimum | 0 | do not |
| sources.py | dsh-rep-verify | verifier only | 0 | do not |
| study.py | none searched | no | 0 | open |
| anchor.py | pytest + ngspice | yes, partial cover | 0 | do not replace |
| anchor parse_targets | frictionless | 11/16 | about -50 at the cost of 5 missed errors | do not |
| audit_netlist | SKiDL ERC as an extra | yes | +21 | add (finds 2 defects the kit misses) |
| ear / os-pick / audit-4b | hph as an extra | yes | 0 | add as an extra S4 check |
| build templates, skills | - | no | - | open |

## Notes for whoever continues
- Python: $W/venv (3.13), $W/cacevenv (3.12). Clones in $W/dl are untrusted; run with -I. Kit and plugin repos were only read.
- jinxuansama/evidence-ledger asks not to have its code given to Claude: only its README was read; leave it out.
- `gh api repos/<x>` metadata is blocked in this session; `gh api search/...` and `git clone` work.
- No heavy process is left running.
- Fixed on the way: a first dsh-rep-verify loop printed rc=0 for everything because of a shell mistake; logs/rep_all.txt is the correct run.

## Query log (UTC time, query); the `npx skills find` lines are included
Only the queries are stored, not the result lists.
    2026-12-23T06:32:16Z	gh search/repositories q=koren tube fit
    2026-12-23T06:32:19Z	gh search/repositories q=vacuum tube model fitting spice
    2026-12-23T06:32:22Z	gh search/repositories q=triode spice model parameter extraction
    2026-12-23T06:32:24Z	gh search/repositories q=spice model parameter extraction diode bjt python
    2026-12-23T06:32:26Z	gh search/repositories q=ngspice optimizer
    2026-12-23T06:32:29Z	gh search/repositories q=datasheet to spice model
    2026-12-23T06:32:32Z	gh search/repositories q=ngspice regression test
    2026-12-23T06:32:34Z	gh search/repositories q=spice netlist lint
    2026-12-23T06:32:37Z	gh search/repositories q=netlist ERC spice python
    2026-12-23T06:32:39Z	gh search/repositories q=research provenance ledger citation evidence
    2026-12-23T06:32:42Z	gh search/repositories q=audio plugin test python vst3
    2026-12-23T06:32:44Z	gh search/repositories q=vst3 plugin analyser null test thd
    2026-12-23T06:32:47Z	gh search/repositories q=pamplejuce
    2026-12-23T06:32:49Z	gh search/repositories q=juce plugin template cmake pluginval
    2026-12-23T06:32:52Z	gh search/repositories q=aliasing measurement audio plugin
    2026-12-23T06:32:54Z	gh search/code q=filename:SKILL.md juce
    2026-12-23T06:33:04Z	gh search/code q=filename:SKILL.md ngspice
    2026-12-23T06:33:14Z	gh search/code q=filename:SKILL.md vst3
    2026-12-23T06:33:22Z	gh search/code q=filename:SKILL.md "audio dsp"
    2026-12-23T06:33:30Z	gh search/code q=filename:SKILL.md schematic netlist
    2026-12-23T06:33:39Z	gh search/code q=filename:SKILL.md spice simulation circuit
    2026-12-23T06:33:49Z	gh search/code q=filename:SKILL.md SIMD real-time audio
    2026-12-23T06:33:56Z	gh search/code q=filename:SKILL.md pluginval
    2026-12-23T06:34:06Z	gh search/code q=filename:SKILL.md "wave digital"
    2026-12-23T06:34:14Z	npx skills find juce
    2026-12-23T06:34:15Z	npx skills find vst3
    2026-12-23T06:34:17Z	npx skills find ngspice
    2026-12-23T06:34:18Z	npx skills find audio dsp
    2026-12-23T06:34:19Z	npx skills find spice
    2026-12-23T06:34:21Z	npx skills find circuit analysis
    2026-12-23T06:34:22Z	npx skills find schematic
    2026-12-23T06:34:23Z	npx skills find simd performance
    2026-12-23T06:34:25Z	npx skills find pluginval
    2026-12-23T06:34:26Z	npx skills find analog modeling
    2026-12-23T06:35:15Z	gh search/repositories q=tube model finder
    2026-12-23T06:35:18Z	gh search/repositories q=uTracer spice
    2026-12-23T06:35:20Z	gh search/repositories q=vacuum tube spice model
    2026-12-23T06:35:23Z	gh search/repositories q=diode curve fitting spice parameters
    2026-12-23T06:35:26Z	gh search/repositories q=transistor gummel poon parameter extraction
    2026-12-23T06:35:28Z	gh search/repositories q=compact model parameter extraction python
    2026-12-23T06:35:31Z	gh search/repositories q=plugalyzer
    2026-12-23T06:35:33Z	gh search/repositories q=vst3 command line host render
    2026-12-23T06:35:36Z	gh search/repositories q=audio plugin measurement THD frequency response python
    2026-12-23T06:35:38Z	gh search/repositories q=audio unit tests python plugin pytest
    2026-12-23T06:35:41Z	gh search/repositories q=ngspice pytest
    2026-12-23T06:35:43Z	gh search/repositories q=spice measure assertion spec yaml
    2026-12-23T06:35:46Z	gh search/repositories q=circuit characterization ngspice specification
    2026-12-23T06:35:48Z	gh search/repositories q=pluginval github action
    2026-12-23T06:35:51Z	gh search/repositories q=audio plugin test framework catch2
    2026-12-23T06:35:53Z	gh search/repositories q=claim citation verify quote source hash
    2026-12-23T06:35:55Z	gh search/repositories q=web page snapshot sha256 evidence cli
    2026-12-23T06:35:58Z	gh search/repositories q=bill of materials compare diff kicad
    2026-12-23T06:36:00Z	gh search/repositories q=realtime sanitizer audio
    2026-12-23T06:36:03Z	gh search/repositories q=THD aliasing plugin doctor open source
    2026-12-23T09:48:09Z	gh search/repositories q=THD python audio
    2026-12-23T09:48:11Z	gh search/repositories q=PEAQ python
    2026-12-23T09:48:14Z	gh search/repositories q=audio null test python
    2026-12-23T09:48:17Z	gh search/repositories q=noise to mask ratio audio
    2026-12-23T09:48:20Z	gh search/repositories q=audio quality metric python perceptual
    2026-12-23T09:48:22Z	gh search/repositories q=waveform analysis THD
    2026-12-23T09:48:25Z	gh search/repositories q=vst3 host python
    2026-12-23T09:48:28Z	gh search/repositories q=pedalboard plugin test
    2026-12-23T09:48:30Z	gh search/repositories q=juce cmake template
    2026-12-23T09:48:33Z	gh search/repositories q=clap validator
    2026-12-23T09:48:36Z	gh search/repositories q=bom diff
    2026-12-23T09:48:39Z	gh search/repositories q=abx test audio python
