// Reports pot positions rendered by DspCore.h for `gmk audit-4b --dsp`.
#include "DspCore.h"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>

namespace vdl {
inline int gmkPots(const Targets& t, char* buf, int n) noexcept {
    if (!buf || n <= 0) return 0;
    const float d = std::isfinite(t.driveDb)
                        ? std::clamp(t.driveDb, ts500::kDriveMinDb, ts500::kDriveMaxDb)
                        : 0.0f;
    const float o = std::isfinite(t.outputDb)
                        ? std::clamp(t.outputDb, -48.0f, 24.0f)
                        : 0.0f;
    const double p1 = ts500::drivePositionFromDb(d);
    const double p2 = std::min(static_cast<double>(dbToGain(o)), 1.0);
    return std::snprintf(buf, static_cast<size_t>(n), "P1=%.6f,P2=%.6f", p1, p2);
}
}  // namespace vdl

int main(int argc, char** argv) {
    vdl::Targets t;
    for (int i = 1; i < argc; ++i) {
        const char* eq = std::strchr(argv[i], '=');
        char* end = nullptr;
        const float v = eq ? std::strtof(eq + 1, &end) : NAN;
        if (!eq || !end || end == eq + 1 || *end || !std::isfinite(v)) return 2;
        const std::string k(argv[i], static_cast<size_t>(eq - argv[i]));
        if (k == "drive" && v >= -24.0f && v <= 36.0f) t.driveDb = v;
        else if (k == "output" && v >= -48.0f && v <= 24.0f) t.outputDb = v;
        else if (k == "mode" && v >= 0.0f && v < static_cast<float>(vdl::kModes) && v == static_cast<float>(static_cast<int>(v))) t.mode = static_cast<int>(v);
        else if (k == "speed" && v >= 0.0f && v <= 2.0f && v == static_cast<float>(static_cast<int>(v))) t.speed = static_cast<int>(v);
        else if (k == "eq" && v >= 0.0f && v <= 2.0f && v == static_cast<float>(static_cast<int>(v))) t.eq = static_cast<int>(v);
        else if (k == "bypass" && (v == 0.0f || v == 1.0f)) t.bypass = (v == 1.0f);
        else if (k == "measurement" && (v == 0.0f || v == 1.0f)) t.measurement = (v == 1.0f);
        else return 2;
    }
    char buf[128];
    const int written = vdl::gmkPots(t, buf, static_cast<int>(sizeof(buf)));
    if (written <= 0 || written >= static_cast<int>(sizeof(buf))) return 2;
    std::printf("%s\n", buf);
    return 0;
}
