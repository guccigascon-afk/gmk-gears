# rude_tube CPU study (state 48e12f6, 8x OS, 48 kHz host, stereo). Working log + results
Harness: h.cpp (CompRuntime, blocks of 256, L = sine, R = -6 dB sine with 1 rad phase), g++ 13 -O3, no -march. Instructions: callgrind, only inside CompRuntime::process.
References: h_base = unmodified. h_truth = same code, step tolerance 1e-13 and un-capped Newton (fully converged solution).

## Finding 0: the shipped solver fails to converge on loud signals
h_base vs h_truth null (worst of L/R): TR 15 kHz 0 dBFS -32.7 dB (4529 failed solves / 24000 samples); P1 15 kHz 0 dBFS -35.0; P1_OD2 1 kHz 0 dBFS -57.8, 5 kHz -6/0 dBFS -40.5/-33.8, 15 kHz -18/-6/0 dBFS -33.7/-25.9/-23.6.
Everywhere else base = truth to -136 dB or better. So on those points a null against h_base measures the base's own Newton failure (rtMode caps 16/12/4x8).

## Profile (h_base, TR): 1 kHz -18 dBFS 162.3k instr/host sample (stereo); 15 kHz 0 dBFS 323.1k
2.83 / 6.44 Newton iterations per chain solve (sum of the 2 stages).
## v1 (kernel gmk_dk_tubes.h: 4-lane Newton, both channels x both tubes, own exp/log/atan) 1 kHz -18: 39.6k instr (4.1x). v2 (+ packed linear part, vector state guard, no per-step scatter): 28.0k (5.8x), 15 kHz -18: 34.5k (5.9x).
Null v2 vs h_truth, TR/P1/P1_OD2, 60/1k/5k/15k, -30/-18/-6/0: worst -155 dB, dH2-5 = 0.000 dB, 0 failed solves.
