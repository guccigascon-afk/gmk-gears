p='tk/gmk_dk_tubes.h'; s=open(p).read()
a=s.index("    GMK_AVX2_FN bool run(")
s=s[:a]+r'''    // ---- linear part of the stage: port sources (pin) and [s' ; y], columns padded to 4 rows ----
    static constexpr int kMaxNs = 19;
    alignas(32) double Pc[(kMaxNs + 2) * 8], Sc[(kMaxNs + 8) * 20];                 // Pc columns: s.., u, 1 | Sc columns: s.., i.., u, 1
    int ns = 0, rv = 0; bool lin = false;
    // row order of Pc: (t0 p0, t1 p0, t0 p1, t1 p1, t0 p2, t1 p2, 0, 0); currents enter Sc in the same order
    int prow(int q) const noexcept { const int t = q / np, p = q % np; return 2 * p + t; }
    void setLin(int ns_, const double* Pu, const double* Pdc, const double* PU, double Du, double Ddc, const double* DU, const double* DN,
                const double* Su, const double* Sdc, const double* SU, const double* SN) noexcept {
        ns = ns_; const int nv = 2 * np; lin = ns >= 1 && ns <= kMaxNs; if (!lin) return;
        rv = (ns + 1 + 3) / 4;
        std::memset(Pc, 0, sizeof Pc); std::memset(Sc, 0, sizeof Sc);
        for (int q = 0; q < nv; ++q) { const int r = prow(q); for (int j = 0; j < ns; ++j) Pc[j * 8 + r] = PU[q * ns + j]; Pc[ns * 8 + r] = Pu[q]; Pc[(ns + 1) * 8 + r] = Pdc[q]; }
        const int R = 4 * rv;
        for (int i = 0; i < ns; ++i) { for (int j = 0; j < ns; ++j) Sc[j * R + i] = SU[i * ns + j]; for (int q = 0; q < nv; ++q) Sc[(ns + prow(q)) * R + i] = -SN[i * nv + q];
            Sc[(ns + nv) * R + i] = Su[i]; Sc[(ns + nv + 1) * R + i] = Sdc[i]; }
        for (int j = 0; j < ns; ++j) Sc[j * R + ns] = DU[j]; for (int q = 0; q < nv; ++q) Sc[(ns + prow(q)) * R + ns] = -DN[q];
        Sc[(ns + nv) * R + ns] = Du; Sc[(ns + nv + 1) * R + ns] = Ddc;
    }
    template <int NP> TKF void ports(const double* sL, const double* sR, double uL, double uR, D4* pin) const noexcept {
        using namespace tk; const int n = ns; const double* c = Pc + n * 8; constexpr bool two = NP == 3;
        D4 bl = set1(uL), br = set1(uR), aL = fma(ld(c), bl, ld(c + 8)), aR = fma(ld(c), br, ld(c + 8)), cL = aL, cR = aR;
        if (two) { cL = fma(ld(c + 4), bl, ld(c + 12)); cR = fma(ld(c + 4), br, ld(c + 12)); }
        c = Pc;
        for (int j = 0; j < n; ++j, c += 8) { bl = set1(sL[j]); br = set1(sR[j]); aL = fma(ld(c), bl, aL); aR = fma(ld(c), br, aR); if (two) { cL = fma(ld(c + 4), bl, cL); cR = fma(ld(c + 4), br, cR); } }
        pin[0] = _mm256_permute2f128_pd(aL, aR, 0x20); pin[1] = _mm256_permute2f128_pd(aL, aR, 0x31); if (two) pin[2] = _mm256_permute2f128_pd(cL, cR, 0x20);
    }
    // s' and y of one channel; cu = currents of that channel in row order. Returns false when a value is out of the state guard (NaN included)
    template <int NP, int RV> TKF bool state(const double* s, const double* cu, double u, double* s2, double& y) const noexcept {
        using namespace tk; constexpr int R = 4 * RV; const double* c = Sc; const int n = ns; D4 a[RV];
        { const D4 b = set1(s[0]); for (int r = 0; r < RV; ++r) a[r] = mul(ld(c + 4 * r), b); c += R; }
        for (int j = 1; j < n; ++j, c += R) { const D4 b = set1(s[j]); for (int r = 0; r < RV; ++r) a[r] = fma(ld(c + 4 * r), b, a[r]); }
        for (int q = 0; q < 2 * NP; ++q, c += R) { const D4 b = set1(cu[q]); for (int r = 0; r < RV; ++r) a[r] = fma(ld(c + 4 * r), b, a[r]); }
        const D4 b = set1(u); D4 m = _mm256_setzero_pd(); alignas(32) double t[R]; int bad = 0;
        const D4 lim = set1(1e7);
        for (int r = 0; r < RV; ++r) { a[r] = add(fma(ld(c + 4 * r), b, a[r]), ld(c + R + 4 * r)); bad |= _mm256_movemask_pd(_mm256_cmp_pd(vabs(a[r]), lim, _CMP_NLT_UQ)); _mm256_store_pd(t + 4 * r, a[r]); }
        (void)m; y = t[n]; std::memcpy(s2, t, sizeof(double) * size_t(n));       // y sits right after the last state
        return bad == 0 && std::fabs(y) < 1e6;
    }
    template <int NP, int RV> GMK_AVX2_FN bool stepN(const double* sL, const double* sR, double uL, double uR, double* s2L, double* s2R, double& yL, double& yR, bool& okL, bool& okR) noexcept {
        D4 pin[3]; ports<NP>(sL, sR, uL, uR, pin);
        if (!newton<NP>(pin)) { _mm256_zeroupper(); return false; }
        finish<NP, RV>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR);
        _mm256_zeroupper(); return true;
    }
    template <int NP, int RV> TKF void finish(const double* sL, const double* sR, double uL, double uR, double* s2L, double* s2R, double& yL, double& yR, bool& okL, bool& okR) noexcept {
        alignas(32) double cL[8], cR[8];
        const D4 i0 = tk::ld(cur[0]), i1 = tk::ld(cur[1]);
        _mm256_store_pd(cL, _mm256_permute2f128_pd(i0, i1, 0x20)); _mm256_store_pd(cR, _mm256_permute2f128_pd(i0, i1, 0x31));
        if (NP == 3) { const D4 i2 = tk::ld(cur[2]); _mm256_store_pd(cL + 4, i2); _mm_store_pd(cR + 4, _mm256_extractf128_pd(i2, 1)); }
        okL = state<NP, RV>(sL, cL, uL, s2L, yL); okR = state<NP, RV>(sR, cR, uR, s2R, yR);
    }
    bool step(const double* sL, const double* sR, double uL, double uR, double* s2L, double* s2R, double& yL, double& yR, bool& okL, bool& okR) noexcept {
        if (np == 3) switch (rv) { case 3: return stepN<3, 3>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR); case 4: return stepN<3, 4>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR); case 2: return stepN<3, 2>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR); default: return false; }
        switch (rv) { case 2: return stepN<2, 2>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR); case 3: return stepN<2, 3>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR); case 4: return stepN<2, 4>(sL, sR, uL, uR, s2L, s2R, yL, yR, okL, okR); default: return false; }
    }
};
#endif
'''
s=s.replace("template <int NP> GMK_AVX2_FN bool newton(","template <int NP> TKF bool newton(")
s=s.replace("static constexpr int kMaxNs = 19;","static constexpr int kMaxNs = 15;").replace("Sc[(kMaxNs + 8) * 20]","Sc[(kMaxNs + 8) * 16]")
open(p,'w').write(s)
