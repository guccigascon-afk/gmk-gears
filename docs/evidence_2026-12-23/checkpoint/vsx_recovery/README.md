# V-STRIP X after a +24 dBFS burst (hph "Post-overload hang"): cause

Verdict: not a hang and not a Newton fault. The MP573 block goes silent for about 0.6 s and comes back by itself; hph looks at 128 to 171 ms only.
ngspice, with the same netlist (`42b27d1c`) and models (`dfe193a2`), is silent too. The model does lack one real effect: base-emitter breakdown.

1. Which block (`rec.cpp`, blocks bypassed one at a time): with MP573 bypassed the level is back after 85 to 128 ms; with MP573 alone it is silent. Compression is 0 by default, so it is not compressor release. Failed solves: 0.
2. Time (`full.txt`): -73.6 dBFS at 171 ms (the hph number), -87 at 512 ms, -17.1 at 768 ms, -15.2 from 1280 ms on.
3. Level (MP573 alone): 0 and +6 dBFS are back within 85 ms, +12 dBFS within 171 ms, +18 dBFS within 512 to 768 ms. 0 dBFS = +22 dBu here, so +24 dBFS = +46 dBu; the MP573 maximum input on record is +20 dBu.
4. ngspice against the C++ model, AC rms in V after the burst (`pre.cpp`, `mk.py`, `cmp.py`; the ngspice deck has no 150 ohm source, hence about 0.6 to 1 dB more level):

| ms | ngspice | C++ 96 kHz | C++ 384 kHz | ngspice + B-E breakdown 6 V | 9 V |
|---|---|---|---|---|---|
| 170 | 0.0020 | 0.0014 | 0.0014 | 5.11 | 0.19 |
| 250 | 0.0004 | 0.0014 | 0.0014 | 6.89 | 4.73 |
| 550 | 0.0004 | 0.85 | 0.87 | 6.89 | 6.89 |
| 800 | 6.89 | 6.12 | 6.12 | 6.89 | 6.89 |

5. Mechanism: C24 charges to -13.3 V and holds Q4 off. Q4 base-emitter reaches -51.8 V in the model. A real silicon B-E junction breaks down at several volts, which limits C24 to about -1.9 V (6 V) or -3.0 V (9 V).
   Datasheets give only a floor: 5 V maximum rating for BC550 (onsemi, sha256 72b4657a) and 2N6488 (onsemi 2N6487/D, 8288c8c4).
   The real breakdown voltage is higher and unknown; 6 and 9 V are a sensitivity range, a GUESS.

Consequence: Capped-Step / New-Iterate Newton changes how the same solution is reached, not the solution. It cannot remove this silence.
The right fix is B-E breakdown for Q4 to Q6 in the MP573 model: first a failing test (recovery within 171 ms after +24 dBFS, against ngspice with breakdown), then the model, then CPU.
