p='/tmp/claude-0/s/965460109556/scratchpad/replace/report.md'; s=open(p).read()
new='''## 9. Skill trials (S1 and S4)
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

'''
i=s.index('## Verdicts'); s=s[:i]+new+s[i:]
a=s.index('## Not started'); b=s.index('## Notes for whoever'); s=s[:a]+s[b:]
s=s.replace('## 7. Agent skills: searched, SKILL.md bodies NOT read, none installed or tried','## 7. Agent skills: first search (trials are in section 9)')
open(p,'w').write(s)
