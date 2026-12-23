#include "preamp/Mp573Line.h"
#include <cstdio>
#include <cstdlib>
int main(int,char**v){ std::FILE*o=std::fopen(v[1],"wb"); const double S[][2]={{50,0},{1000,-18},{1000,-6},{1000,0},{5000,0},{10000,0},{1000,6},{50,6},{3000,6},{0,-6},{0,6}}; for(auto&s:S){ vsx::Mp573Line m; m.prepare(96000,0); const double A=13.794*std::pow(10,s[1]/20); unsigned r=1; double lp=0; for(int i=0;i<48000;++i){ r=r*1664525u+1013904223u; lp+=.3*((r>>8)/16777216.-.5-lp); const double y=m.process(s[0]>0?A*std::sin(2*M_PI*s[0]*i/96000):A*2*lp,m.xApplied); std::fwrite(&y,8,1,o);} std::printf("%g ",m.model.iters/48000.);} std::puts(""); }
