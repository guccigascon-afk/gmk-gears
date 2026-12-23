#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <ctime>
static double cpu(){timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec+1e-9*t.tv_nsec;}
int main(int c,char**v){ double fs=atof(v[1]),db=atof(v[2]),x=.5; const double A=13.794*pow(10,db/20); 
 for(double f:{20.,50.,100.,1000.,5000.,10000.,15000.,20000.}){ gmkdk::Model a;a.prepare(*mp573::configs[0],fs,&x); long N=long(.6*fs),k=long(.5*fs); std::complex<double> H[6]{}; double t0=cpu();
  for(long i=0;i<N;++i){double y=a.process(A*sin(2*M_PI*f*i/fs)); if(i>=k)for(int h=1;h<6;++h)H[h]+=y*std::polar(1.,-2*M_PI*h*f*i/fs);} double used=cpu()-t0;
  printf("%.0f %.5f %.4f",f,20*log10(std::abs(H[1])*2/(N-k)),std::arg(H[1])*180/M_PI+90); for(int h=2;h<4;++h)printf(" %.2f",20*log10(std::abs(H[h])/std::abs(H[1])+1e-15)); printf(" %.2f\n",100*used/.6);} }
