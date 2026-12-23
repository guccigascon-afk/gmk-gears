#include "Strip.h"
#include <cstdio>
#include <vector>
#include <cstdlib>
// rec <mask bypass bits 0..4> <seconds> <hot dBFS> <quality>
int main(int c,char**a){ static vtrc::Engine e; double fs=48000; e.prepare(fs);
 float p[vtrc::parameterCount]; for(int i=0;i<vtrc::parameterCount;++i)p[i]=vtrc::kDefault[i];
 int m=atoi(a[1]); for(int i=0;i<5;++i) p[vtrc::byMp573+i]=(m>>i)&1; p[vtrc::quality]=atoi(a[4]);
 double hot=pow(10,atof(a[3])/20), nom=pow(10,-12/20.); int N=10240+int(atof(a[2])*fs);
 double s=0,s2=0,pk=0;int n=0; long f0=0;
 printf("mask %d hot %s q%s:",m,a[3],a[4]);
 for(int i=0;i<N;i+=256){ float L[256],R[256]; for(int k=0;k<256;++k){int t=i+k; double A=t<2048?.001:t<6144?nom:t<10240?hot:nom; L[k]=R[k]=float(A*sin(2*M_PI*1000/fs*t));}
  float*d[2]={L,R}; e.process(d,2,256,p,false);
  int t=i+256; for(int k=0;k<256;++k){s+=L[k];s2+=double(L[k])*L[k];++n;}
  if(t==4096||t==6144||t==8192||t==10240||(t>10240&&((t-10240)%2048==0)&&((t-10240)<=8192||(t-10240)%12288==0))){
   double ac=sqrt(std::max(0.,s2/n-(s/n)*(s/n))); auto&q=e.voices[0].preamp.model;
   printf("\n  t=%7.0f ms  AC %7.1f dBFS  DC %+.4f  pre %.3f V fails %ld maxit %ld",(t-10240)/fs*1e3,20*log10(ac+1e-12),s/n,e.voices[0].preampOut,q.fails,q.maxit); s=s2=0;n=0;}
  if(t==4096){s=s2=0;n=0;}
 } puts(""); }
