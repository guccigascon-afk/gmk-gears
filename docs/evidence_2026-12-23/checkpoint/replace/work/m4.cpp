#include "BigMuffDP.h"
#include <cstdio>
#include <vector>
#include <chrono>
int main(int c,char**v){ double fs=atof(v[1]); BigMuffDP m; m.reset(fs); auto H=m.H_u_fix; auto B=m.B_u_fix; auto E=m.E_u_fix; int R=fs*0.05,S=fs*4,N=fs*0.1;
 for(int i=0;i<R+S;i++){ double g=i<R?double(i)/R:1; m.H_u_fix=H*g;m.B_u_fix=B*g;m.E_u_fix=E*g; double x=0; m.process(std::span<double>(&x,1),0);} 
 std::vector<double> x(N); for(int i=0;i<N;i++) x[i]=0.05*std::sin(2*M_PI*1000*i/fs); auto t=std::chrono::steady_clock::now(); m.process(x,0); fprintf(stderr,"%.0f ns/sample\n",std::chrono::duration<double,std::nano>(std::chrono::steady_clock::now()-t).count()/N);
 for(int i=N-fs*0.02;i<N;i++) printf("%.10g\n",x[i]); }
