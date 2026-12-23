// V-STRIP X Engine, stereo sine, % of one core (thread CPU time, best of <reps> blocks of 0.5 s after 0.5 s settling); usage: sine <reps> <qual> [out.f64] ; R = 0.9 L
#include "Strip.h"
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <memory>
#include <vector>
static double cpu(){timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec+1e-9*t.tv_nsec;}
int main(int c,char**v){ const int reps=std::atoi(v[1]),q=std::atoi(v[2]); std::FILE* o=c>3?std::fopen(v[3],"wb"):nullptr; const double S[][2]={{1000,-18},{1000,0},{5000,6},{5000,12}};
 for(auto& s:S) for(int by=0;by<2;++by){ if(o&&by) continue; float p[vtrc::parameterCount]; for(int i=0;i<vtrc::parameterCount;++i) p[i]=vtrc::kDefault[i]; p[vtrc::byMp573]=float(by); p[vtrc::quality]=float(q);
  auto e=std::make_unique<vtrc::Engine>(); e->prepare(48000,vtrc::kDefault[vtrc::gain],q); const float A=float(std::pow(10,s[1]/20)); double best=1e9; std::vector<float> l(256),r(256); float* ch[2]={l.data(),r.data()}; long n=0;
  for(int k=0;k<=reps;++k){ double t=0; for(int b=0;b<94;++b){ for(int i=0;i<256;++i,++n){ l[i]=A*float(std::sin(2*M_PI*s[0]*n/48000)); r[i]=.9f*l[i]; } const double t0=cpu(); e->process(ch,2,256,p,false); t+=cpu()-t0; if(o){ std::fwrite(l.data(),4,256,o); std::fwrite(r.data(),4,256,o);} } if(k) best=std::min(best,t); }
  std::printf("%5.0f Hz %+3.0f dBFS %s %.2f\n",s[0],s[1],by?"MP573 bypassed":"full chain    ",100*best/(94*256/48000.)); } }
