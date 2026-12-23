// emitted MP573 headers: dk emit as in mp573_gate/README, SW4?60 or SW4?50 = HI, --rs 150 --load 24k (e60l: --rs 40 --load 600; e60n: T1_SAT and T2_SAT rows left out)
// h2/h3 against frequency of one emitted MP573 config: h <target gain dB at 1 kHz> <input Vrms> ; solves P1 for the gain, internal rate 192 kHz
#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
struct R { double g, h2, h3, h1; long f; };
static R run(double p1, double vrms, double f) { const double fs = 192000; gmkdk::Model m; m.prepare(*mp573::configs[0], fs, &p1); const double A = vrms * std::sqrt(2.0); const long per = std::max(1l, long(f * .25)), n = std::lround(per * fs / f), k = long(std::max(.6, 12 / f) * fs); std::complex<double> H[4]{};
    for (long i = 0; i < k + n; ++i) { const double t = 2 * M_PI * f * i / fs, y = m.process(A * std::min(1.0, i / (0.05 * fs)) * std::sin(t)); if (i >= k) for (int h = 1; h < 4; ++h) H[h] += y * std::polar(1.0, -h * t); }
    const double a = std::abs(H[1]); return {20 * std::log10(a * 2 / n / A), 20 * std::log10(std::abs(H[2]) / a), 20 * std::log10(std::abs(H[3]) / a), a * 2 / n / std::sqrt(2.0), long(m.fails)}; }
int main(int, char** v) { const double G = std::atof(v[1]), V = std::atof(v[2]); double lo = 0, hi = 1; const bool up = run(1, 1e-4, 1000).g > run(0, 1e-4, 1000).g; for (int i = 0; i < 18; ++i) { const double x = .5 * (lo + hi); ((run(x, 1e-4, 1000).g < G) == up ? lo : hi) = x; }
    const double x = .5 * (lo + hi); const R a = run(x, V, 1000); std::printf("P1 %.4f, 1 kHz: gain %.2f dB, out %.2f dBu, fails %ld\n", x, a.g, 20 * std::log10(a.h1 / .7745967), a.f);
    for (double f : {20., 30., 40., 50., 63., 80., 100., 150., 200., 300., 500., 1000., 2000., 3000., 5000.}) { const R r = run(x, V, f); std::printf("%g %.1f %.1f %.2f\n", f, r.h2, r.h3, r.g); } }
