# Source audit: MP573 and TS500 (gmk-gears origin/main 198372b, read-only export)

Coordinates are pixels in the 220 dpi renders in `img/` (pdftoppm -r 220). My independent part lists were written before the netlists were opened: `mine/mp573.txt`, `mine/ts500.txt`.

## 1. Sources and baseline

| Gear | Document | Revision / date |
|---|---|---|
| MP573 | schematic-04 (netlist baseline) | Sch Rev 2.3, 12/05/2020; PDF made 09/11/2024 |
| MP573 | partslist-04, repo copy | PCB Rev 2.3, 14/06/2020 |
| MP573 | partslist-04, live on the maker's site | PCB Rev 2.3, **23/11/2026**, same filename, sha 18ea88d2 |
| MP573 | setup guide 2.1 / user manual 2.1 | 17/11/2015 / 19/12/2015 |
| MP573 | forum: JPK topic 5 (REV2.2 photo, DC points), topic 7359; GroupDIY S002-S004; Carnhill guide 1e | - |
| TS500 | schematic-04 (netlist baseline) | Main Rev 1.4, 12/06/2020; meter sheet Rev 1.1, 21/09/2016 |
| TS500 | partslist-04 | 22/08/2025, prints "Schematic Rev 1.5 - PCB Rev 1.5" |
| TS500 | layout-04 / assembly guide 1.3 | 16/04/2021 "Sch Rev 1.4, PCB Rev 1.5" / 21/04/2021 |
| TS500 | setup guide 1.1 / user manual 1.1; forum topics 83, 94, 134, 304 | 21/09/2016 |

**Both baselines are correct.** The maker's site has the same schematic-04 bytes for both gears (sha f54ed274, df3514e6). schematic-05 and mp573-partslist-05 return 404, and the TS500 product page lists nothing newer than -04.

TS500 "Schematic Rev 1.5" on the parts list: no such schematic is published. The 2018 parts list already printed "1.5" but lacked R60 and C65, which Rev 1.4 added and the 2025 list contains. Layout-04 pairs Sch 1.4 with PCB 1.5. A stale label is therefore the likely reading (inference, not confirmed by the maker).

MP573 live parts list vs repo copy: only R26, R61, R65 tolerance (5 % -> 1 %), test-pin count and notes. No nominal value changed.

`/home/user/VSTRIPX_FINAL_ALL`: no schematics or BOMs of these gears; photos and older TS500 netlist copies. `fixtures/ts500_golden`, `ts500_l36`, `ts500_r3` still hold the wrong T2 ratio (below). `fixtures/ts500_r2` is a modified build (TRIM, SAT V4, BLEND), not the golden the TS500 DECISIONS table says it is.

## 2. Independent reading vs locked netlist

netgen-lvs: "Circuits match uniquely" for both (`mine/*_final.out`).
- MP573: 105 of 105 netlist parts matched. My extra parts are PSU only (C10-C13, R27), which the netlist header declares omitted.
- TS500: 137 parts matched. Not compared by LVS: HD1 (replaced by a fitted network), supply decoupling capacitors, the meter board (values read by eye only).
- Value diff: zero R/C/pot differences on either gear. BOM vs schematic: zero on the parts checked.
- MP573 needed two declared equivalences in my list: SW3 fixed at normal phase, and R6 tied permanently to PA_N instead of through RLY2b (crop 400,150-1130,420). R6 is open at its other end when the relay is off, so there is no electrical effect.

LVS checks wiring and class, not transformer ratio or value; those were compared by hand:

| Item | Document | Netlist | Crop |
|---|---|---|---|
| MP573 T2 ratio | SS parts list 1:1.5; schematic gives only VTB1847 | 1:1.7 (Carnhill guide 1e, 1+1:1.7+1.7) | sch p2: 1130,220-1650,540 |
| TS500 HD1 | no value anywhere | fitted 9-part R-L ladder | sch p1: 1500,870-1680,1130 |
| TS500 D1/D2 | "Z2V4", no part number | BZX55C2V4-like card, curve fitted | sch p1: 130,1040-330,1260 |
| TS500 rails | setup guide about +-16 V; schematic V16+/V16- | 15 V, labelled "schematic +-15 V, maker's figure" | sch p3: 1720,80-2380,560 |
| TS500 meter P1 | schematic 20K, parts list 22k | 20k (meter only, no audio) | sch p4: 150,2090-260,2190 |

**T2 on MP573: open, unit data leans to the parts list's 1:1.5.** The transformer maker says 1:1.7 ("approximate"); the gear maker says 1:1.5.
JPK measured 66 ohm output impedance at 1 kHz (forum topic 536, FACTS.tsv SS003). DECISIONS never uses it. Simulated from the 24k -> 600 ohm level drop at MIC40:

| Ratio | with sync_map DCR 8/21 | with JPK DCR 7.0/21 |
|---|---|---|
| 1:1.7 | 79.9 ohm | 75.2 ohm |
| 1:1.5 | 71.4 ohm | **67.7 ohm** |

The unit's clip point (about +27 dBu, SS089) is about 1.5 dB below the model's; 1:1.5 would lower the model by about 1 dB. Against 1:1.5: it widens the 2-3 dB shortfall from the manual's nominal gain. Units vary by up to 10 %, so this does not settle it. A yellow-wire to output voltage ratio on one unit would.
T2 on TS500: schematic (parallel primaries, series secondaries) plus "1:2" overall gives 1:1 per winding. The current netlist is right; revisions before r4 were wrong.

## 3. Values changed, fitted or tuned

| Value | Class | Note |
|---|---|---|
| MP573 T2_SAT 0.0288539 | **Tuned, no source** | set at the ceiling of a 1073 spec (0.07 %), "maximum colour allowed"; not a VTB1847 measurement |
| MP573 T1_SAT 0.0055123 | Fitted to a proxy | JLM 10468 figures (0.5 % at +7); no saved page, and the target csv is missing from reports/ |
| MP573 T2_LM 0.33 H | Fitted to maker's FR spec | the only measured relative (1166VT, 180 mH total) was rejected because it fails the spec |
| MP573 T2_K 0.9999 | Fitted to maker's FR spec | - |
| MP573 T1_LM 9.5, T1_K 0.99991 | Documented proxy | measured on a Marinair 10468, not a VTB9045 |
| MP573 DCR, P2 bias, VP 24 V | Document / measured | T2 8/21 ohm from lab and builder readings |
| MP573 BC550C, 2N6488 cards | Proxy (BC850C) / datasheet fit | - |
| TS500 HD1 ladder, kHeadC 0.5099 | Fitted to unit measurements | JPK TP3/TP2; coil itself never measured |
| TS500 kHd1CoreFit true -> false | **Altered; test agreement was a stated reason** | see below |
| TS500 Z2V4 BV 2.35, NBV 8.4 | Fitted to unit measurements | SAT ratios of 5 units, inside datasheet limits |
| TS500 --vfs-out 62.326 | **Altered to make a test pass** | gain-fitted 58.14 shifted 0.604 dB; audit scale only, not in the plugin. The audit therefore cannot detect an absolute gain error |
| TS500 T2 LM 10 H, transformer K 0.99999 | **Placeholder, no source** | - |
| TS500 T1 (Z3002E) LM, DCR | Documented proxy | part identity inferred from a photo |
| TS500 T2_DCR | Measured total (JPK), split derived | - |

kHd1CoreFit: turned off 14/12 because its H3 sat 7 dB above the netlist model, whose coil is linear, and because no unit THD data supports it. The user manual says low-frequency distortion, "mostly third harmonic", is "present at fairly low levels", and the product page cites HD1 core saturation. The linear coil gives almost none. The old curve was itself a fit, so switching it back on is not proven correct.

## 4. Sound effect

MP573: 150 ohm source, 24k load, trim centre. `dk thd`, `spice ac`.

| Change | Result |
|---|---|
| T2_SAT removed, MIC10, +20 dBu out, 20 Hz | H2 -43.0 -> -83.1 dBc; H3 -37.9 -> -38.4 |
| same, 50 Hz | H2 -63.9 -> -98.8 dBc; H3 about -65 both |
| T1_SAT also removed, same level | H3 -38.4 -> -93.5 (20 Hz); -65.2 -> -108.5 (50 Hz) |
| both removed, 1 kHz | no change (<= 0.2 dB) |
| T2 1:1.5 instead of 1:1.7 | gain -0.98 dB; FR <= 0.07 dB at 10 Hz-40 kHz; 1 kHz at +20 dBu in: H2 -76.7 -> -86.8, H3 -77.9 -> -92.2 |
| T2_LM 0.33 -> 0.1 / 0.045 / 1.5 H | MIC40 20 Hz +0.30 -> +0.74 / +0.08 / +0.03 dB; 10 Hz +0.87 -> +0.28 / -5.34 / +0.03 |
| T2_K 0.9999 -> 0.9995 | 20 kHz -0.35 -> -0.60 dB; 40 kHz -0.78 -> -2.53 |

At 20 Hz, +12 dBu in, T1_SAT is used above its two fit points (+7, +9 dBu): extrapolation.

TS500: 10k load.

| Change | Result |
|---|---|
| HD1 core fit on vs off (compiled product, Lo, drive 0) | 50 Hz +4 dBu: H3 -92.3 -> -56.8; 1 kHz +4 dBu: -154 -> -59.3; gain <= 0.1 dB up to +8 dBu |
| same, Mid | 50 Hz +4 dBu: H3 -60.6 -> -54.6 |
| HD1 as plain 1.1 ohm + 7.4 mH vs ladder | 1 kHz gain +5.5 dB; 50 Hz -5.7 dB relative to 1 kHz (units measure flat, so the ladder is the better fit) |
| Z2V4 BV 2.35 -> 2.2 only (NBV kept), Hi | 0 dBu: H3 -58.2 -> -53.0; +6 dBu: -38.1 -> -34.4, gain -0.2 dB |
| Rails 15 -> 15.97 V, Lo, P1 0.526, +6 to +12 dBu | gain <= 0.001 dB; harmonics above -60 dBc <= 0.1 dB (not run at DRIVE max) |
| T2 LM 10 -> 1 H | <= 0.03 dB small-signal; large-signal bass not run |

TS500 bypass, 1 kHz 1 Vrms: a builder reads H3 about -60 dBc on a unit (topic 85, SS084). The netlist gives H3 -103 dBc (transformers are linear there). The plugin with effect ON, Lo, same level gives H3 -154 dBc. The builder reading is one unarchived spectrum report, so treat it as indicative.

Not completed: MP573 MIC40 50 Hz without cores (timed out).

## 5. MP573 S002-S004: factual errors (acceptance not reopened)

- DECISIONS says the T1 measurements are in S002, S003 and S004. They are only in S004; S002 and S003 contain no T1 data.
- S004 measures a Marinair 10468, not a Carnhill VTB9045.

Other wrong notes: the netlist comment says RLY1 un-energised = XLR. The schematic draws it resting on DI, energised (JMP3 fitted) = XLR. The selected path is right, so no sound effect. RLY3, marked unverified, is readable and wired correctly.

## 6. Unreadable or absent

Nothing in the audio path was unreadable. Absent from the documents: transformer polarity dots, HD1 value, TS500 T1/T2 part numbers, zener part number, transformer inductance and leakage, P1 rotation direction (MP573).
