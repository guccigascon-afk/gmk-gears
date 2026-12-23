// eng_blk.cpp: the Rude Tube engine without any host: chunk patterns, and a re-prepare between chunks
#include "DspCore.h"
#include <cstdio>
#include <memory>
#include <random>
#include <vector>
using V=std::vector<float>;
int main(){ const int N=48000; V x(N); std::mt19937 g(0); std::normal_distribution<float> d; for(int i=0;i<N;i++){double t=i/48000.; x[i]=.4f*std::sin(6.283185307*220*t)*(std::sin(6.283185307*3*t)>0)+.05f*d(g);}
 float ctl[vdl_comp::kParamCount]; for(int i=0;i<vdl_comp::kParamCount;i++) ctl[i]=vdl_comp::kDefault[i];
 auto run=[&](std::vector<int> c,int rp){ auto e=std::make_unique<vdl_comp::Engine>(); e->prepare(48000); V l=x,r=x; int i=0,k=0; while(i<N){ int n=std::min(c[k%c.size()],N-i); if(rp&&k==rp) e->prepare(48000); float* p[]={l.data()+i,r.data()+i}; e->process(p,2,n,ctl,false); i+=n;k++; } return l; };
 V a=run({48000},0); auto cmp=[&](const char*n,V b){ float m=0,m2=0; for(int i=0;i<N;i++){float e=std::fabs(a[i]-b[i]); m=std::max(m,e); if(i>=4000) m2=std::max(m2,e);} printf("%-34s max diff %.3g  after 4000 samples %.3g\n",n,m,m2); };
 cmp("same again",run({48000},0)); for(int n:{1,17,64,512,1024}){char s[40]; snprintf(s,40,"chunks of %d",n); cmp(s,run({n},0));} cmp("chunks 61/127/251",run({61,127,251},0)); cmp("512, prepare() before 2nd chunk",run({512},1)); { vdl_comp::Engine* q=new vdl_comp::Engine; auto go=[&]{ V l(x.begin(),x.begin()+1024),r=l; float* p[]={l.data(),r.data()}; q->process(p,2,1024,ctl,false); return l; }; auto d=[](V a,V b){ float m=0; for(size_t i=0;i<a.size();i++) m=std::max(m,std::fabs(a[i]-b[i])); return m; };
 q->prepare(48000); V f=go(); q->prepare(48000); V g1=go(); q->reset(); V g2=go(); V g3=go(); printf("same instance: after prepare() %.3g, after reset() %.3g, control without reset %.3g\n",d(f,g1),d(f,g2),d(f,g3)); } }
