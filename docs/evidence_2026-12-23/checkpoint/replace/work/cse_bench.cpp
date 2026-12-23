#include <cmath>
#include <cstdio>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include "cse/cse.h"
inline void hand(double vpk,double vg2k,double vg1k,const double*p,double g,double*o){ // copied from gmk_dk_runtime.h kind 9, normal branch
 const double mu=p[0],ex=p[1],kg1=p[2],kg2=p[3],kp=p[4],kvb=p[5]; double a=kp*(1.0/mu+vg1k/vg2k),ea,l1p,sig;
 if(a>50.0){ea=std::exp(-a);l1p=a+std::log1p(ea);sig=1.0/(1.0+ea);} else if(a<-50.0){ea=std::exp(a);l1p=ea;sig=ea/(1.0+ea);} else {ea=std::exp(a);l1p=std::log1p(ea);sig=ea/(1.0+ea);}
 double e1=(vg2k/kp)*l1p,at=std::atan(vpk/kvb),dat=kvb/(kvb*kvb+vpk*vpk); const double base=(ex==1.5?e1*std::sqrt(e1):std::pow(e1,ex))/kg1,dbase=ex*base/e1; double d2=l1p/kp-(vg1k/vg2k)*sig;
 o[0]=base*at+g*vpk;o[2]=base*dat+g;o[3]=dbase*d2*at;o[4]=dbase*sig*at; double u2=vg2k/mu+vg1k,pu2=(ex==1.5?u2*std::sqrt(u2):std::pow(u2,ex))/kg2,du2=ex*pu2/u2; o[1]=pu2+g*vg2k;o[5]=du2/mu+g;o[6]=du2;}
int main(){double p[]={26.11,1.598,1218,1262,192.4,27.52};std::mt19937 r(1);std::uniform_real_distribution<> A(5,300),S(80,140),G(-2.5,0);const int N=4096;std::vector<double>v(3*N);for(int i=0;i<N;i++){v[3*i]=A(r);v[3*i+1]=S(r);v[3*i+2]=G(r);}
 double worst=0;int bad=0;for(int i=0;i<N;i++){double a[7],b[7];hand(v[3*i],v[3*i+1],v[3*i+2],p,1e-12,a);cse(v[3*i],v[3*i+1],v[3*i+2],p,1e-12,b);for(int k=0;k<7;k++){double e=fabs(b[k]/a[k]-1);if(!(e<1e9))bad++;else worst=std::max(worst,e);}}
 auto T=[&](auto f){double best=1e9,s=0;for(int q=0;q<200;q++){auto t=std::chrono::steady_clock::now();for(int i=0;i<N;i++){double o[7];f(v[3*i],v[3*i+1],v[3*i+2],p,1e-12,o);s+=o[0]+o[3]+o[6];}best=std::min(best,std::chrono::duration<double,std::nano>(std::chrono::steady_clock::now()-t).count()/N);}volatile double z=s;(void)z;return best;};
 for(int q=0;q<3;q++){double h=T(hand),c=T(cse);printf("hand %.1f ns  cse %.1f ns  worst rel diff %.1e  non-finite %d\n",h,c,worst,bad);}}
