#define GMK_DK_FASTPATH 1
#define GMK_DK_NEWTON_TOL 1e-7
#define GMK_DEV_MASK ((1u << 1) | (1u << 2))
#include "mp573_dk.h"
#include <cstdio>
#include <cmath>
#include <cstdlib>
int main(int c,char**v){ for(double& r:gmkdk::gR) r=1; if(c>1) for(int k=2;k<c;++k) gmkdk::gR[atoi(v[k])]=atof(v[1]); const double fs=96000; double x=.5; const double S[][2]={{1000,-18},{1000,0},{5000,0},{5000,6},{5000,12},{1000,12}}; for(auto& s:S){ gmkdk::Model m; m.prepare(mp573::cfg_MIC10,fs,&x); const double A=13.794*std::pow(10,s[1]/20); long h[9]{},w[9]{}; const long N=48000; long p=0; for(long i=0;i<N;++i){ m.process(A*std::sin(2*M_PI*s[0]*i/fs)); long k=m.iters-p; p=m.iters; int b=k<=1?0:k==2?1:k==3?2:k==4?3:k<=8?4:k<=16?5:k<=50?6:k<=100?7:8; ++h[b]; w[b]+=k; }
 std::printf("%5.0f Hz %+3.0f: it/sample %.2f | share of samples (share of iterations) ",s[0],s[1],double(m.iters)/N); const char* n[]={"1","2","3","4","5-8","9-16","17-50","51-100",">100"}; for(int b=0;b<9;++b) std::printf("%s:%.1f(%.1f) ",n[b],100.*h[b]/N,100.*w[b]/m.iters); std::puts(""); } }
