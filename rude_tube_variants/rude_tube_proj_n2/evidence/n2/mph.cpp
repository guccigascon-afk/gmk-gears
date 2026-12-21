#include <ctime>
#include <cstdio>
#include <cmath>
#include <algorithm>
#include <vector>
#include <complex>
#include <string>
#include <array>
#include <map>
#include <memory>
#include <cstdlib>
#define private public
#include "mp573_dk.h"
#undef private
static double now(){ return double(std::clock())/CLOCKS_PER_SEC; }
int main(int argc,char**argv){
  double fs=argc>1?atof(argv[1]):96000; int reps=argc>2?atoi(argv[2]):7; const double OUTPK=22.0;
  struct Lv{const char*tag;double f,rel;}; const Lv L[]={{"silence",1000,0},{"-40dBFS",1000,.01},{"-20dBFS",1000,.1},{"-10dBFS",1000,.316},{"0dBFS",1000,1},{"clip(x2)",1000,2},{"15k@-6dBFS",15000,.5}};
  const int NL=7; double best[NL]; for(double&b:best)b=1e9;
  double pot[1]={0.5};
  // gain at -60 dB
  double G=1;{ gmkdk::Model m; m.prepare(*mp573::configs[0],fs,pot); double pk=0,ph=0; for(int i=0;i<int(fs*0.3);++i){ double y=m.process(1e-4*std::sin(ph)); ph+=6.283185307179586*1000/fs; if(i>fs*0.2) pk=std::max(pk,std::fabs(y)); } G=pk/1e-4; }
  printf("# MP573 MIC10 small-signal gain=%.2f (%.1f dB), 0dBFS := out peak %.0f V\n",G,20*log10(G),OUTPK);
  double nc[NL],it[NL]; long mx[NL];
  for(int q=0;q<reps;++q) for(int s=0;s<NL;++s){ gmkdk::Model m; m.prepare(*mp573::configs[0],fs,pot); const Lv&c=L[s]; double A=c.rel*OUTPK/G; double ph=0;
    auto run=[&](double secs){ int N=int(fs*secs); for(int i=0;i<N;++i){ m.process(A*std::sin(ph)); ph+=6.283185307179586*c.f/fs;} return N; };
    run(0.3); m.samples=0;m.iters=0;m.maxit=0; double t0=now(); int n=run(0.2); double dt=now()-t0;
    best[s]=std::min(best[s],dt/n*1e9); if(q==0){nc[s]=double(m.samples)/n; it[s]=double(m.iters)/n; mx[s]=m.maxit;} }
  printf("fs=%g mono one model\n",fs);
  for(int s=0;s<NL;++s) printf("%-11s ns/spl=%8.1f | newton calls/spl=%.3f iters/spl=%.3f max=%ld\n",L[s].tag,best[s],nc[s],it[s],mx[s]);
  double mn=1e9,mxx=0; for(double b:best){mn=std::min(mn,b);mxx=std::max(mxx,b);} printf("slowest/fastest = %.3f\n",mxx/mn);
}
