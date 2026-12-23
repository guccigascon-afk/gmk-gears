#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <string>
#include <vector>
// args: f dB r mask(list of states or "all" or "-") ; prints null of the pair, in-band rest and small-signal dGain at 20k vs trapezoid 1536k value given by freq run
int main(int c,char**v){ double fs=96000,f=atof(v[1]),db=atof(v[2]),r=atof(v[3]),x=.5; for(double&g:gmkdk::gR)g=1; std::string m=v[4]; if(m=="all")for(double&g:gmkdk::gR)g=r; else if(m!="-"){size_t p=0;while(p<m.size()){size_t q=m.find(',',p); if(q==std::string::npos)q=m.size(); gmkdk::gR[atoi(m.substr(p,q-p).c_str())]=r;p=q+1;}}
 gmkdk::Model a,b;a.prepare(*mp573::configs[0],fs,&x);b.prepare(*mp573::configs[0],fs,&x); const double A=13.794*pow(10,db/20); int N=28800,W=9600; double sd=0,sy=0; std::complex<double>H[21]{};
 for(int i=0;i<N;++i){double s=A*sin(2*M_PI*f*i/fs),ya=a.process(s),yb=b.process(s*(1+1e-9)); if(i>=N-W){sd+=(ya-yb)*(ya-yb);sy+=ya*ya; double w=.5-.5*cos(2*M_PI*(i-N+W)/W); for(int k=1;k<=20;++k)H[k]+=w*ya*std::polar(1.,-2*M_PI*k*1000.*i/fs);}}
 double g=0;int kf=int(f/1000+.5);for(int k=1;k<=20;++k)if(k!=kf)g+=std::norm(H[k]);
 gmkdk::Model e;e.prepare(*mp573::configs[0],fs,&x);std::complex<double>q;for(int i=0;i<9600;++i){double y=e.process(.1*sin(2*M_PI*20000.*i/fs));if(i>=4800)q+=y*std::polar(1.,-2*M_PI*20000.*i/fs);}
 printf("%-26s r %.2f %+.0f dBFS null %5.0f | in-band %6.1f dBc fund %.3f | small-signal 20 kHz %.4f dB\n",v[4],r,db,10*log10(sd/sy+1e-40),10*log10(g/std::norm(H[kf])),20*log10(std::abs(H[kf])*4/W),20*log10(std::abs(q)*2/4800/.1)); }
