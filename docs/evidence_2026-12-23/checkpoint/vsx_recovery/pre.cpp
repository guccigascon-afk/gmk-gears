#include "preamp/Mp573Line.h"
#include <cstdio>
#include <cstdlib>
int main(int c,char**a){ vsx::Mp573Line p; double fs=atof(a[2]); p.prepare(fs,0); fprintf(stderr,"x=%.6f\n",p.xApplied);
 double hot=13.794*pow(10,atof(a[1])/20),nom=13.794*pow(10,-.6); double t1=2048/48e3,t2=6144/48e3,t3=10240/48e3; int N=int((t3+1.2)*fs);
 for(int i=0;i<N;++i){double t=i/fs,A=t<t1?.013794:t<t2?nom:t<t3?hot:nom; double y=p.process(A*sin(2*M_PI*1000*t),p.xApplied); printf("%.8f %.7g\n",t,y);} fprintf(stderr,"fails %ld maxit %ld\n",p.model.fails,p.model.maxit);}
