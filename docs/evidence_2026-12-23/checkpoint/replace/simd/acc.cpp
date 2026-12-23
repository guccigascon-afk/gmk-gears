// accuracy (max relative error vs __float128) and throughput/latency of each library's exp/log/atan as used in the kernel
#include "tkm_inc.h"
#include <immintrin.h>
#include <quadmath.h>
#include <cstdio>
#include <chrono>
#include <cmath>
#include <random>
#define GMK_AVX2_FN
#define TKF inline __attribute__((always_inline))
using D4x=__m256d;
#include "math_part.h"
template<class F,class Q> void run(const char*n,F f,Q q,double lo,double hi){ std::mt19937_64 g(1); std::uniform_real_distribution<double> u(lo,hi);
 alignas(32) static double x[4096],y[4096]; double me=0; for(int k=0;k<100;++k){ for(auto&v:x)v=u(g); for(int i=0;i<4096;i+=4)_mm256_store_pd(y+i,f(_mm256_load_pd(x+i)));
  for(int i=0;i<4096;++i){__float128 r=q((__float128)x[i]); double e=fabs((double)((y[i]-r)/r)); if(e>me)me=e;} }
 double bt=1e9,bl=1e9; for(int k=0;k<300;++k){ auto a=std::chrono::steady_clock::now(); for(int i=0;i<4096;i+=4)_mm256_store_pd(y+i,f(_mm256_load_pd(x+i))); auto b=std::chrono::steady_clock::now(); asm volatile(""::"r"(y):"memory"); bt=std::min(bt,std::chrono::duration<double,std::nano>(b-a).count());
  __m256d c=_mm256_setzero_pd(); a=std::chrono::steady_clock::now(); for(int i=0;i<4096;i+=4){ c=f(_mm256_add_pd(_mm256_load_pd(x+i),_mm256_and_pd(c,_mm256_set1_pd(0.0)))); } b=std::chrono::steady_clock::now(); _mm256_store_pd(y,c); asm volatile(""::"r"(y):"memory"); bl=std::min(bl,std::chrono::duration<double,std::nano>(b-a).count()); }
 printf("%s relerr %.1e  thr %.2f ns/vec  lat %.2f ns/vec\n",n,me,bt/1024,bl/1024); }
int main(){ using namespace tk; run("exp ",[](D4 a)__attribute__((always_inline)){return vexp(a);},expq,-40,40); run("log ",[](D4 a)__attribute__((always_inline)){return vlog(a);},logq,1e-6,2e3); run("atan",[](D4 a)__attribute__((always_inline)){return vatanPos(a);},atanq,1e-3,60); }
