// scalar pair against processStereo: CPU (% of one core, thread time) and the difference; internal rate 96 kHz
#define GMK_DK_FASTPATH 1
#define GMK_DK_NEWTON_TOL 1e-7
#define GMK_DEV_MASK ((1u << 1) | (1u << 2))
#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <ctime>
#include <vector>
static double cpu(){timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec+1e-9*t.tv_nsec;}
int main(int, char** v){ const double fs=96000; struct S{double f,db;}; const int reps=atoi(v[1]);
 for (S s : {S{1000,-18},S{1000,0},S{5000,6},S{5000,12}}) for (int phase=0;phase<2;++phase){ const long N=long(fs*1.0); double x=.5; const double A=13.794*std::pow(10,s.db/20); double best[2]{1e9,1e9}; std::vector<double> o[2]; long f[2]{};
  for(int r=0;r<reps;++r) for(int m=0;m<2;++m){ gmkdk::Model a,b; a.prepare(mp573::cfg_MIC10,fs,&x); b.prepare(mp573::cfg_MIC10,fs,&x); o[m].assign(2*N,0); const double t=cpu();
    for(long i=0;i<N;++i){ const double u=A*std::sin(2*M_PI*s.f*i/fs), w=A*std::sin(2*M_PI*s.f*1.007*i/fs+phase*1.3)*(phase?.7:1); double p,q; if(phase==0){ if(m) a.processStereo(b,u,u,p,q); else {p=a.process(u);q=b.process(u);} } else { if(m) a.processStereo(b,u,w,p,q); else {p=a.process(u);q=b.process(w);} } o[m][2*i]=p;o[m][2*i+1]=q; }
    best[m]=std::min(best[m],cpu()-t); f[m]=long(a.fails+b.fails); }
  double e=0,y=0; for(long i=0;i<2*N;++i){ e+=std::pow(o[0][i]-o[1][i],2); y+=o[0][i]*o[0][i]; }
  std::printf("%5.0f Hz %+3.0f dBFS %s: scalar %.2f %%  stereo %.2f %%  null %.1f dB fails %ld %ld\n",s.f,s.db,phase?"L!=R":"L=R ",100*best[0],100*best[1],10*std::log10((e+1e-300)/y),f[0],f[1]); } }
