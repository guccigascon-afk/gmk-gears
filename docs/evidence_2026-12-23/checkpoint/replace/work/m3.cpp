#include "BigMuffDP.h"
#include <cstdio>
#include <vector>
#include <iostream>
int main(){ for(double fs:{48000.,96000.,384000.}) for(double a:{0.0,0.05}){ BigMuffDP m; m.reset(fs); int bad=-1; double y=0; for(int i=0;i<fs*0.5;i++){ double x=a*std::sin(2*M_PI*1000*i/fs); m.process(std::span<double>(&x,1),0); y=x; if(!std::isfinite(x)){bad=i;break;} } printf("fs %g amp %g first nan at sample %d last %g\n",fs,a,bad,y);} 
 BigMuffDP m; m.reset(48000); std::cout<<"K diag "<<m.K_mat.diagonal().transpose()<<" H "<<m.H_u_fix.transpose()<<"\n"; }
