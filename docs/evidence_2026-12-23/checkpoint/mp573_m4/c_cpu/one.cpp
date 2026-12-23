#include "preamp/Mp573Line.h"
#include <cstdio>
#include <cstdlib>
int main(int,char**v){ vsx::Mp573Line m; m.prepare(96000,0); const double A=13.794*std::pow(10,atof(v[2])/20),f=atof(v[1]); double a=0; for(int i=0;i<9600;++i) a+=m.process(A*std::sin(2*M_PI*f*i/96000),m.xApplied); std::printf("%g it %.2f\n",a,m.model.iters/9600.); }
