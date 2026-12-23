// Solver tolerance of the MP573 in V-STRIP X: the output stays within -115 dB of the exact solution, and the work per sample stays low.
// Built twice: mp573_tol_ref (GMK_DK_STEP_TOL=1e-10) writes the reference, mp573_tol compares with it.
#include "preamp/Mp573Line.h"
#include <cstdio>
#include <vector>

int main(int argc, char** argv) {
    if (argc < 2) return 2;
    struct Case { double hz, dbfs, maxIters; };            // maxIters: Newton iterations per sample; 0 dBFS = +22 dBu = 13.794 V peak
    const Case cases[] = {{1000, -18, 0.01}, {1000, 0, 1.9}, {5000, 0, 5.2}, {1000, 6, 2.4}, {50, 6, 1.2}, {0, 6, 3.9}};   // hz 0: noise
    constexpr int n = 24000;
    constexpr double maxNullDb = -115.0;
#ifdef VSX_TOL_REF
    std::FILE* f = std::fopen(argv[1], "wb");
#else
    std::FILE* f = std::fopen(argv[1], "rb");
#endif
    if (!f) { std::printf("cannot open %s\n", argv[1]); return 2; }
    int bad = 0;
    for (const auto& c : cases) {
        vsx::Mp573Line line;
        line.prepare(96000, 0);
        const double a = 13.794 * std::pow(10.0, c.dbfs / 20.0);
        unsigned seed = 1;
        double lp = 0;
        std::vector<double> y(n), ref(n);
        for (int i = 0; i < n; ++i) {
            seed = seed * 1664525u + 1013904223u;
            lp += 0.3 * ((seed >> 8) / 16777216.0 - 0.5 - lp);
            y[static_cast<size_t>(i)] = line.process(c.hz > 0 ? a * std::sin(6.283185307179586 * c.hz * i / 96000.0) : 2 * a * lp, line.xApplied);
        }
#ifdef VSX_TOL_REF
        if (std::fwrite(y.data(), sizeof(double), n, f) != n) ++bad;
#else
        if (std::fread(ref.data(), sizeof(double), n, f) != n) { std::puts("short reference"); return 2; }
        double e = 1e-300, p = 1e-300;
        for (int i = 0; i < n; ++i) { const auto k = static_cast<size_t>(i); e += (y[k] - ref[k]) * (y[k] - ref[k]); p += ref[k] * ref[k]; }
        const double null = 10 * std::log10(e / p), it = static_cast<double>(line.model.iters) / n;
        const bool ok = null <= maxNullDb && it <= c.maxIters && line.model.fails == 0;
        std::printf("%5.0f Hz %+3.0f dBFS: null %.1f dB (<= %.0f), %.2f iterations per sample (<= %.2f), failed %ld  %s\n", c.hz, c.dbfs, null, maxNullDb, it, c.maxIters, static_cast<long>(line.model.fails), ok ? "PASS" : "FAIL");
        if (!ok) ++bad;
#endif
    }
    std::fclose(f);
    return bad ? 1 : 0;
}
