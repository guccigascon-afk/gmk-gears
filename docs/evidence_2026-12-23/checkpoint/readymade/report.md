# Ready-made check: rude_tube, TS500, MP573 (2026-12-23)

Bottom line: no finished model of any of the three units was found. Keep our build. Take the items marked USE/CHECK below.
All numbers are from ngspice-42 on one bench per part (bench/b1..b6 .py/.txt). "err" = median absolute current error.
Queries: queries.tsv (web searches logged by hand afterwards; not every fetch is logged).

## 1. 6AS6 (most important)
No SPICE model drawn from measured tubes was found. All candidates are graph-read or do not state a basis.

| card | Raytheon 0.1-0.6 mA Ia/Ig2 err | Raytheon all | GE 1949 | breadboard triode (meas. x11 -> x19) | breadboard pentode (x13/x40/x80) |
|---|---|---|---|---|---|
| ours, provisional (in models.lib at last check) | 9.5% / 100% (Ig2 = 0) | 4.0 / 12.1 | 6.7 / 14.8 | 12.7 -> 21.5 | 12.1/40.1/103.5 |
| ours, earlier refit (MU=25.17 EX=1.749 KG1=1387.926 KG2=1648.343 KP=180.04 KVB=36.048) | 10.4 / 9.0 | 10.6 / 8.5 | 7.0 / 10.8 | 11.6 -> 18.4 | 13.3/37.1/78.0 |
| pmsorhaindo dual-control (MIT, graph-read) | 13.3 / 8.5 | 3.9 / 6.9 | 11.7 / 10.6 | 11.8 -> about 24-25 | 7.6/30.8/76-81 with g3=-2.5 V |
| Ayumi (all rights reserved, basis not stated) | 58 / 106 | 36.7 / 22.6 | 22.5 / 23.5 | 11.7 -> 25.5 | 14.2/42.8/116 |

- Raytheon data is what ours and pmsorhaindo's were fitted to: fit quality, not validation. GE is the only other-maker check.
- The breadboard is one real tube (diyAudio thread, 245 V, Ra 100k). The post does not say if Rk was bypassed.
  INFERENCE: with Rk bypassed the gain barely moves with Rk (ours x23.0 -> x22.0); unbypassed, every card gives about x12
  at 1.7k and rises, like the real one. So the recorded "FAIL x23 vs x11..x19" is probably a bench assumption, not the card.
- Deep-bias current, second real unit (cathode current, mA; measured 1.7 at Rk 220 and 0.9 at about 5.2k; its B+ is NOT stated).
  B+ 245: provisional 1.59/1.54, refit 1.64/1.13, pms 1.67/0.78. B+ 290: provisional 1.91/1.85, refit 1.98/1.42, pms 2.05/0.93.
  This fault is real: the provisional card's screen current is clamped to zero at deep bias.
- Real photographs (Tek 575) of 6AS6: https://www.radiomuseum.org/forum/6as6_6as6_suppressor_action.html (check only).
- acamus 6AS6/6Z2P triode-only card (diyAudio post 7620224): ignore; x23.6 bypassed, x12.9 unbypassed.
- pms: https://github.com/pmsorhaindo/ModellingAudioProcessors (046226c). Its g1 grid current is scaled from a 12AX7, not measured.
  Its "Gyre" plugin is Culture-Vulture-inspired with inferred values, not checked against hardware.

## 2. Edcor XS1100
- XS1100 itself: 10 H at 1 kHz, 24 H at 100 Hz, one unit, level not stated (groupdiy thread 46200; already known to us).
- NEW: measured L versus frequency AND level for another Edcor, a 600:600 of unnamed model, probably M6 steel (author's guess):
  https://groupdiy.com/threads/transformer-measurements-1.86479/ posts #23-24 (Hioki IM3570, 4 Hz-20 kHz).

| stimulus | 20 Hz | 100 Hz | 1 kHz | 100 Hz / 1 kHz |
|---|---|---|---|---|
| 0.01 V | ~5 H | ~2.6 | ~2.1 | 1.2 |
| 0.1 V | ~15 | ~8 | ~2.6 | 3.1 |
| 0.5 V | 21.7 (instrument cursor) | ~12 | 3.17 (cursor) | 3.9 |
| 1 V | ~26 | - | ~3.3 | - |
| 3 V | ~35, saturation starting near 4-7 Hz | - | ~3.4 | - |

  "~" values are read by eye from 218x175 px thumbnails (full size needs login): +-15% at best.
  The XS1100 ratio is 2.4, inside this range. So inductance rises about 7x from 0.01 to 3 V at 20 Hz: a fixed Lm is wrong for this
  steel at low level. Use the SHAPE as a check, not the values. Licence of a forum plot: none stated.
- Not found: core loss, B-H loop, Jiles-Atherton fit, THD versus level for XS1100.

## 3. EF86
| card | basis | Philips curves Ia/Ig2 err | 12-stage gain table rms | real PF86 trace Ia err |
|---|---|---|---|---|
| ours | graph/table | 7.9 / 7.6% | 0.45 dB (partly fitted to it) | 78.6% |
| gainstagefx | table, MIT/Apache | 11.3 / 11.8 | 1.32 dB | 78.4% |
| Reefman TubeLib | MEASURED (uTracer), no licence stated | 39 / 20 | 1.00 dB | 2.3% (probably the same data) |
| Ayumi 6267 | not stated, all rights reserved | 11.2 / 4.7 | 1.21 dB | not used |
| nk_pentode | sheet | 14.7 / 11.8 | 0.73 dB | - |
| codex CC0 / efactory / 6ZH32P | - | 14.5 / 54 / 27 (Ia) | 5.0 / 10.9 / 5.8 dB | - |

Reefman at 250/140/-2.2 V gives 1.78 mA against the sheet's 3.0: a low-current sample. Useful as a "weak tube" corner.

## 4. E88CC (Philips / JJ graph err)
ours 6.9 / 9.7%; gainstagefx (MIT/Apache, sheet) 7.7 / 6.4; Ayumi 8.0 / 12.4; Reefman (measured uTracer) 35.1 / 24.6. Keep ours.
Immler 6922EH (4 measured tubes, with grid current) is already our grid-current source; licence not stated; plate curves not benched.
Immler's own list has no EF86, 6AS6 or EF80.

## 5. BJTs and other transformers
- BC550C: ours hFE 496/500/497/464 at Ib 0.2/2/4/20 uA, Vbe 0.660 V at 2 mA; Cordell 221/475/524/556, 0.634 V. Keep ours.
- 2N6488: only vendor cards; not benched.
- VTB1847: no measured data. ajmwagar/pedalkernel (AGPL-3.0) has "NEVE-1073" iron its own file calls REPRESENTATIVE, not measured: ignore.
- OEP: datasheets only (A262A3E: 125 mH min per winding at 1 kHz 0.27 V; <1% THD at 300 Hz 100 mW). Sowter: no measured model.

## 6. Finished circuits
- NEW https://github.com/BurningTreeC/gainstagefx (MIT or Apache-2.0, Rust): a complete REDD.47 (src/circuits/british_47.rs), V76 and
  DIYRE 73P v1.1 (Neve-style). REDD.47 is from EMI's drawing. Author's own figures, not rerun here: gains 33.9/40.0/45.9 dB against
  EMI's 34/40/46; V1 1.54 mA against 1.35; pair 17.3 mA against 18. Transformers are ESTIMATED; no hardware capture.
  It is REDD.47, not Rude Tube (no 6AS6). Useful as an independent topology and DC check.
- Unopened: ravettel/cheaps73, greyboxaudio/NYAN-EQ (1073 EQ), 1073_discrete.zip in groupdiy thread 89285 (its author reports an error).
- No file for Rude Tube, TS500 or MP573.

## 7. Real-hardware captures (NAM on TONE3000)
Licence T3K: may be used in software and the outputs published; the file may not be redistributed. API download needs a login; site download not tested.
A NAM file is itself a trained model of the unit, not raw dry/wet audio.
- Culture Vulture Super 15 (6AS6-family, real unit), 11 models with bias/drive/mode, volts not stated: tones/culture-vulture-super-15-valve-distortion-45472
- Chandler REDD.47, gain 34, one model, level not stated, ESR 0.0007: tones/chandler-limited-redd47-gain-34-5935
- Golden Age PreQ-73 Premier (Carnhill), levels stated (0 dBFS = +19 / -21 dBu): tones/neve-1073-preamp-clone-5999. Best for MP573.
- BAE 1073MP, 12 models at 40-70 dB: tones/bae-1073mp-preamp-26483
- None found for Rude Tube, MP573, TS500 or Roger Mayer 456.

## 8. Limits
- Fewer than 3 dedicated queries: 2N6488, OEP, Sowter (one other log covers Sowter/OEP: rude_tube_proj_src/sources/search_results_2026-12-23.tsv),
  6F33, E91F, M8196, IR and dry/wet pairs, AIDA-X, Proteus. "Not found" is weak for these.
- Not reached: web.archive.org (connection reset); groupdiy.com by curl (403; text read through Firecrawl), its full-size attachments (login).
  gh api for unattached repos (403; cloned instead). TinyFish not used.
