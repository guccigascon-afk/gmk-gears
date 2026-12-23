// tkm.h: adapters. TKM = 1 xsimd, 2 Highway, 3 SLEEF inline, 4 Eigen, 5 glibc libmvec (Linux only)
#if TKM == 1
TKF D4 vexp(D4 x) noexcept { return xsimd::exp(xsimd::batch<double, xsimd::fma3<xsimd::avx2>>(x)); }
TKF D4 vlog(D4 x) noexcept { return xsimd::log(xsimd::batch<double, xsimd::fma3<xsimd::avx2>>(x)); }
TKF D4 vatanPos(D4 x) noexcept { return xsimd::atan(xsimd::batch<double, xsimd::fma3<xsimd::avx2>>(x)); }
#elif TKM == 2
namespace hn = hwy::HWY_NAMESPACE;
TKF D4 vexp(D4 x) noexcept { const hn::Full256<double> d; return hn::Exp(d, hn::Vec<decltype(d)>{x}).raw; }
TKF D4 vlog(D4 x) noexcept { const hn::Full256<double> d; return hn::Log(d, hn::Vec<decltype(d)>{x}).raw; }
TKF D4 vatanPos(D4 x) noexcept { const hn::Full256<double> d; return hn::Atan(d, hn::Vec<decltype(d)>{x}).raw; }
#elif TKM == 6
namespace hn = hwy::HWY_NAMESPACE;
TKF D4 vexp(D4 x) noexcept { const hn::Full256<double> d; return hn::FastExp(d, hn::Vec<decltype(d)>{x}).raw; }
TKF D4 vlog(D4 x) noexcept { const hn::Full256<double> d; return hn::FastLog(d, hn::Vec<decltype(d)>{x}).raw; }
TKF D4 vatanPos(D4 x) noexcept { const hn::Full256<double> d; return hn::FastAtan(d, hn::Vec<decltype(d)>{x}).raw; }
#elif TKM == 3
TKF D4 vexp(D4 x) noexcept { return Sleef_expd4_u10avx2(x); }
TKF D4 vlog(D4 x) noexcept { return Sleef_logd4_u35avx2(x); }
TKF D4 vatanPos(D4 x) noexcept { return Sleef_atand4_u35avx2(x); }
#elif TKM == 4
TKF D4 vexp(D4 x) noexcept { return Eigen::internal::pexp<Eigen::internal::Packet4d>(x); }
TKF D4 vlog(D4 x) noexcept { return Eigen::internal::plog<Eigen::internal::Packet4d>(x); }
TKF D4 vatanPos(D4 x) noexcept { return Eigen::internal::patan<Eigen::internal::Packet4d>(x); }
#elif TKM == 5
extern "C" __m256d _ZGVdN4v_exp(__m256d); extern "C" __m256d _ZGVdN4v_log(__m256d); extern "C" __m256d _ZGVdN4v_atan(__m256d);
TKF D4 vexp(D4 x) noexcept { return _ZGVdN4v_exp(x); }
TKF D4 vlog(D4 x) noexcept { return _ZGVdN4v_log(x); }
TKF D4 vatanPos(D4 x) noexcept { return _ZGVdN4v_atan(x); }
#elif TKM == 7
TKF D4 vexp(D4 x) noexcept { return ::exp(Vec4d(x)); }
TKF D4 vlog(D4 x) noexcept { return ::log(Vec4d(x)); }
TKF D4 vatanPos(D4 x) noexcept { return ::atan(Vec4d(x)); }
#endif
