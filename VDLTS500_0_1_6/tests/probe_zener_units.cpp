// SAT rows of 5 hardware units (1 kHz 0.4 VAC, BIAS right; values: tests/bench_jpk.cpp), each at its own drive.
// SAT Lo has no clamp, so a unit's Lo reading gives its drive; Mid and Hi are then predictions. Asks: how much string voltage do the units want?
// Other curves: copy source/, replace kZfIs,kZfN,kZrI0,kZrVn,kZRs in ModelData.h, build against the copy (probe_zener_units.txt lists the sets).
// Build: g++ -O2 -std=c++17 -Isource tests/probe_zener_units.cpp -o /tmp/zu && /tmp/zu
#define private public
#include "DspCore.h"
#include <cstdio>
#include <memory>
using namespace vdl;using namespace vdl::ts500;
static double db(double x){return 20*std::log10(x);}
static double vac(const ClampBank& bank,double drive,int mode){
    RawBlock r;r.prepare(192000,bank);double t[6];r.tap=t;float mw[3]={0,0,0},bw[4]={1,0,0,0},lw[3]={1,0,0};mw[mode]=1;double a=0;
    for(int n=0;n<96000+19200;++n){r.process((float)(0.4*std::sqrt(2.0)/kVoltsPerFS*std::sin(2*3.141592653589793*1000*n/192000.0)),(float)drive,mw,bw,lw);if(n>=96000)a+=t[5]*t[5];}
    return 2.0*std::sqrt(a/19200)*9.2/4.9;}
int main(){
    const double hw[5][3]={{9.2,7.4,7.1},{10.38,8.33,7.63},{10.84,8.58,7.86},{8.1,6.5,6.3},{10.9,8.7,8.1}};const char* nm[5]={"JPK","Carlos","Buff","Christoph","bad"};
    auto bank=std::make_unique<ClampBank>();bank->build();
    std::printf("string at 100 uA: Mid %.3f V, Hi %.3f V\n",stringV(1,1e-4),stringV(2,1e-4));double sm=0,sh=0,qm=0,qh=0;
    for(int u=0;u<5;++u){double lo=1,hi=12;for(int k=0;k<18;++k){const double g=0.5*(lo+hi);if(vac(*bank,g,0)<hw[u][0])lo=g;else hi=g;}
        const double m=db(vac(*bank,lo,1)/hw[u][1]),h=db(vac(*bank,lo,2)/hw[u][2]);sm+=m/5;sh+=h/5;qm+=m*m/5;qh+=h*h/5;
        std::printf("%-10s drive %.2f  model-hardware Mid %+.2f dB  Hi %+.2f dB\n",nm[u],lo,m,h);}
    std::printf("mean Mid %+.2f Hi %+.2f | rms %.2f %.2f\n",sm,sh,std::sqrt(qm),std::sqrt(qh));}
