// two 6x6 systems (I+KJ)dv=r: kernel's packed block elimination vs Eigen fixed-size LU, per pair of channels
#include <Eigen/Dense>
#include <Eigen/LU>
#include "DspCore.h"
#include <chrono>
#include <cstdio>
#include <random>
using namespace gmkdk; using D4=__m256d;
int main(){ static TubePair t; t.np=3; std::mt19937 g(1); std::uniform_real_distribution<double>u(0.1,1); alignas(32) double j[3][3][4]={},r[3][4],dv[3][4]; 
 for(int i=0;i<3;++i)for(int k=0;k<3;++k)for(int l=0;l<4;++l){t.Kd[i][k][l]=1e3*u(g)*(i==k?4:1);t.Ko[i][k][l]=100*u(g); if(k>=i)j[i][k][l]=1e-3*u(g);} j[0][2][0]=j[0][2][0]; for(auto&a:r)for(double&x:a)x=u(g);
 for(int l=0;l<4;++l) j[1][2][l]*=1; auto now=[]{return std::chrono::steady_clock::now();}; double b1=1e9,b2=1e9,b3=1e9;
 using M=Eigen::Matrix<double,6,6>; using V=Eigen::Matrix<double,6,1>; M A[2]; V R[2],X[2];
 for(int c=0;c<2;++c){ M K,J=M::Zero(); for(int a=0;a<2;++a)for(int i=0;i<3;++i)for(int k=0;k<3;++k){K(a*3+i,a*3+k)=t.Kd[i][k][2*c+a];K(a*3+i,(a^1)*3+k)=t.Ko[i][k][2*c+a]; J(a*3+i,a*3+k)=j[i][k][2*c+a]; R[c](a*3+i)=r[i][2*c+a];} A[c]=M::Identity()+K*J; }
 const int N=20000; for(int q=0;q<30;++q){ auto a=now(); for(int n=0;n<N;++n){ D4 J3[3][3],rr[3],d[3]; for(int i=0;i<3;++i){rr[i]=_mm256_load_pd(r[i]);for(int k=0;k<3;++k)J3[i][k]=_mm256_load_pd(j[i][k]);} asm volatile("":::"memory"); t.solve<3>(J3,rr,d); for(int i=0;i<3;++i)_mm256_store_pd(dv[i],d[i]); asm volatile("":::"memory"); } b1=std::min(b1,std::chrono::duration<double,std::nano>(now()-a).count()/N);
  a=now(); for(int n=0;n<N;++n){ asm volatile("":::"memory"); for(int c=0;c<2;++c) X[c]=A[c].partialPivLu().solve(R[c]); asm volatile("":::"memory"); } b2=std::min(b2,std::chrono::duration<double,std::nano>(now()-a).count()/N);
  a=now(); for(int n=0;n<N;++n){ asm volatile("":::"memory"); for(int c=0;c<2;++c) {M B=A[c]; Eigen::PartialPivLU<Eigen::Ref<M>> lu(B); X[c]=lu.solve(R[c]);} asm volatile("":::"memory"); } b3=std::min(b3,std::chrono::duration<double,std::nano>(now()-a).count()/N); }
 double e=0; for(int c=0;c<2;++c)for(int a=0;a<2;++a)for(int i=0;i<3;++i)e=std::max(e,std::abs(X[c](a*3+i)-dv[i][2*c+a])/std::abs(X[c](a*3+i)));
 printf("kernel solve incl. forming I+KJ %.1f ns | Eigen partialPivLu solve only %.1f ns | in place %.1f ns | rel diff %.1e\n",b1,b2,b3,e); }
