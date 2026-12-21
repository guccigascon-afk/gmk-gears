#include <chrono>
#include <ctime>
#include <cstdio>
#include <cstring>
#include <vector>
#include <string>
#include <sstream>
#include <algorithm>
#include <cmath>
#include <array>
#include <complex>
#include <memory>
#include <map>
#include <cstdlib>
#define private public
#include "DspCore.h"
#undef private
using namespace vdl_comp;
static double now(){ return double(std::clock())/CLOCKS_PER_SEC; }
struct Lv { const char* tag; double f; float a; };
int main(int argc,char**argv){
  double fs = argc>1? atof(argv[1]):48000; int cfg = argc>2? atoi(argv[2]):0; int reps = argc>3? atoi(argv[3]):7;
  const Lv L[]={{"silence",1000,0.f},{"-40dBFS",1000,0.01f},{"-20dBFS",1000,0.1f},{"-10dBFS",1000,0.316f},{"0dBFS",1000,1.f},{"clip+6dBFS",1000,2.f},{"15k@-6dBFS",15000,0.5f}};
  const int NL=7; double best[NL]; for(double&b:best)b=1e9;
  struct St{ double nc=0, it=0; long mx=0; bool tbl=false; long clip=0; };
  std::vector<std::vector<St>> stats(NL);
  for(int q=0;q<reps;++q) for(int s=0;s<NL;++s){
    static Engine e; e.prepare(fs); float p[kParamCount]; for(int k=0;k<kParamCount;++k)p[k]=kDefault[k]; p[6]=float(cfg);
    float l[64],r[64]; float* ch[]{l,r}; double ph=0; const Lv& c=L[s];
    auto run=[&](double secs){ int N=int(fs*secs/64); for(int j=0;j<N;++j){for(int i=0;i<64;++i){l[i]=r[i]=c.a*float(std::sin(ph));ph+=6.283185307179586*c.f/fs;} e.process(ch,2,64,p,false);} return N*64; };
    run(0.3);
    if(getenv("NOTBL")){ for(auto& chn:e.block.runtime.model.dk_) for(auto& mm:chn) mm.setTable(false);} auto& m = e.block.runtime.model.dk_[0][cfg];
    auto reset=[&](gmkdk::Model& x){ x.tblClip=0; x.samples=0;x.iters=0;x.maxit=0;x.fails=0; for(auto& st:x.subStages){st.tblClip=0;st.samples=0;st.iters=0;st.maxit=0;st.fails=0;} };
    reset(m); reset(e.block.runtime.model.dk_[1][cfg]);
    double t0=now(); int n=run(0.2); double dt=now()-t0;
    best[s]=std::min(best[s], dt/n*1e9);   // ns per host sample (stereo)
    if(q==0){
      stats[s].clear(); double calls=double(m.samples);
      for(auto& st:m.subStages){ St x; x.nc=st.samples/calls; x.it=st.iters/calls; x.mx=st.maxit; x.tbl=st.tblOn; x.clip=st.tblClip; stats[s].push_back(x);} 
      printf("# %-11s chainCalls=%.0f fails=%ld chain.maxit=%ld chain.iters/call=%.3f\n",c.tag,calls,m.fails,m.maxit,m.iters/calls);
    }
  }
  printf("fs=%g cfg=%s (ch0 only counters; ns = stereo host sample)\n",fs,rudetube::configNames[cfg]);
  for(int s=0;s<NL;++s){ printf("%-11s ns/spl=%8.1f cpu%%=%6.2f |",L[s].tag,best[s],best[s]*fs/1e9*100); int i=0; for(auto&x:stats[s]) printf(" S%d[%s] nwt/call=%.2f it/call=%.2f max=%ld clip=%ld |",++i,x.tbl?"TBL":"nwt",x.nc,x.it,x.mx,x.clip); printf("\n"); }
  double mn=1e9,mx=0; for(double b:best){mn=std::min(mn,b);mx=std::max(mx,b);} printf("slowest/fastest = %.3f\n",mx/mn);
}
