// HD1 core law against every TS500 hardware number we have (forum topics 83, 106, 112, 134). Nothing is fitted to a number that is not hardware:
// for each law kHeadC is re-solved on the JPK TP3/TP2 row (as in bench_jpk fit3), the law's own constant is only swept.
// Laws: off | tanh Hs (the kHd1CoreFit curve) | Rayleigh eta (B = h + eta h^2 at the loop tip: iron at low field) | both.
// Build: g++ -O2 -std=c++17 -Isource tests/probe_hd1_core.cpp -o p -pthread && ./p
#include "DspCore.h"
#include <cstdio>
#include <complex>
#include <thread>
#include <vector>
using namespace vdl;using namespace vdl::ts500;
static const double PI=3.141592653589793,FS=192000;static ClampBank bank;
static double db(double x){return 20*std::log10(x);}
struct Law{const char* n;double hs,eta;double c=kHeadC;};
struct Out{double tp[6]={};double h3=0,h5=0;};   // RMS at TP1..TP6; H3, H5 at TP3 in dBc
static Out run(const Law& L,double f,double vin,double drive,int mode,int bv=0){
    RawBlock r;r.headC=L.c;r.coreFit=L.hs>0;r.coreSat=L.hs;r.prepare(FS,bank);r.coreEta=L.eta;double t[6];r.tap=t;
    float mw[3]={0,0,0},bw[4]={0,0,0,0},lw[3]={1,0,0};mw[mode]=1;bw[bv]=1;
    const size_t settle=(size_t)(1.0*FS),per=(size_t)std::llround(FS/f),m=per*(size_t)std::max(4.0,std::floor(0.2*f));
    Out o;std::complex<double> a1=0,a3=0,a5=0;
    for(size_t n=0;n<settle+m;++n){const double w=2*PI*double(n%per)/double(per);r.process((float)(vin*std::sqrt(2.0)/kVoltsPerFS*std::sin(w)),(float)drive,mw,bw,lw);
        if(n>=settle){for(int k=0;k<6;++k)o.tp[k]+=t[k]*t[k];a1+=t[2]*std::polar(1.0,-w);a3+=t[2]*std::polar(1.0,-3*w);a5+=t[2]*std::polar(1.0,-5*w);}}
    for(double& x:o.tp)x=std::sqrt(x/double(m));o.h3=db(std::abs(a3)/std::abs(a1));o.h5=db(std::abs(a5)/std::abs(a1));return o;
}
static double r32(const Out& o){return db(o.tp[2]/o.tp[1]);}
int main(){
    bank.build();const double g1=R60/(kSourceOhms+kT1PriDcr+kT1SecDcr+R1+R2),dJ=1.4/(0.4*g1),dC=1.15/(0.4*g1),dC100=0.52/(0.4*g1);
    const double rows[5][3]={{9.2,7.4,7.1},{10.38,8.33,7.63},{10.84,8.58,7.86},{8.1,6.5,6.3},{10.9,8.7,8.1}};double mm=0,mh=0;for(auto& r:rows){mm+=db(r[1]/r[0])/5;mh+=db(r[2]/r[0])/5;}
    std::vector<Law> laws={{"off, kHeadC as shipped",0,0},{"off, kHeadC re-solved",0,0},{"tanh 2.725 as shipped before 14/12",2.725,0}};
    static char nm[64][40];int q=0;
    for(double hs:{1.0,1.5,2.0,2.725,4.0}){std::snprintf(nm[q],40,"tanh %.3f",hs);laws.push_back({nm[q++],hs,0});}
    for(double e:{0.01,0.02,0.05,0.10,0.20,1.00,2.00}){std::snprintf(nm[q],40,"Rayleigh %.2f",e);laws.push_back({nm[q++],0,e});}
    for(double hs:{1.0,1.5,2.0,2.725})for(double e:{0.02,0.05,0.10}){std::snprintf(nm[q],40,"tanh %.3f + Rayleigh %.2f",hs,e);laws.push_back({nm[q++],hs,e});}
    const double hw[7]={db(2.7/6.0),db(2.3/5.1),db(0.97/2.08),db(0.97/2.08)-db(2.3/5.1),mm,mh,(db(6.1/9.2)+db(5.5/8.1))/2};
    std::vector<std::string> out(laws.size());std::vector<std::vector<double>> v(laws.size());
    auto job=[&](size_t i){Law L=laws[i];if(i!=0&&i!=2){double lo=0.05,hi=0.65;for(int k=0;k<18;++k){L.c=0.5*(lo+hi);if(r32(run(L,1000,0.4,dJ,0))>hw[0])hi=L.c;else lo=L.c;}}
        const Out a=run(L,1000,0.4,dJ,0),c1=run(L,1000,0.4,dC,0),c2=run(L,100,0.4,dC100,0),mi=run(L,1000,0.4,dJ,1),h=run(L,1000,0.4,dJ,2),l80=run(L,80,0.25,dJ,0);
        v[i]={r32(a),r32(c1),r32(c2),r32(c2)-r32(c1),db(mi.tp[5]/a.tp[5]),db(h.tp[5]/a.tp[5]),db(l80.tp[5]/a.tp[5])};
        char b[400];int n=std::snprintf(b,400,"%-36s c %.4f |",L.n,L.c);for(int k=0;k<7;++k)n+=std::snprintf(b+n,400-n," %+6.2f",v[i][k]-hw[k]);
        n+=std::snprintf(b+n,400-n," |");for(double f:{50.,1000.})for(double dbu:{-20.,-8.,4.})n+=std::snprintf(b+n,400-n," %6.1f",run(L,f,0.7745967*std::pow(10,dbu/20),1.0,0).h3);
        // topic 85 reply #2, image 2: suspect builder unit, ON, 1 kHz, SAT ~, BIAS right, OUTPUT max, DRIVE set for TP7 = 1 VAC (TP6 0.5 VAC)
        double vin=0.1;for(int k=0;k<4;++k)vin*=0.5/run(L,1000,vin,1.0,1).tp[5];const Out sp=run(L,1000,vin,1.0,1);
        n+=std::snprintf(b+n,400-n," | %6.1f %6.1f",sp.h3,sp.h5);
        out[i]=b;};
    std::vector<std::thread> th;for(int t=0;t<3;++t)th.emplace_back([&,t]{for(size_t i=t;i<laws.size();i+=3)job(i);});for(auto& t:th)t.join();
    std::printf("error = model - hardware, dB. Hardware: TP3/TP2 1k JPK %.2f | 1k Christoph %.2f | 100 Hz Christoph %.2f | tilt %+.2f | Mid/Lo %.2f | Hi/Lo %.2f (5 units) | 80 Hz 0.25 V / 1 kHz 0.4 V, BIAS right %.2f (JPK -3.57, Christoph -3.36)\n",hw[0],hw[1],hw[2],hw[3],hw[4],hw[5],hw[6]);
    std::printf("%-36s          |   JPK  Chr1k Chr100   tilt Mid/Lo  Hi/Lo 80/1k | H3 dBc at TP3, Lo, DRIVE 0 dB: 50 Hz -20/-8/+4 dBu, 1 kHz -20/-8/+4 dBu | H3 H5 at TP7 1 VAC, Mid (suspect unit reads -32.9 / -58.5)\n","law");
    for(size_t i=0;i<laws.size();++i){bool worse=false;for(int k=0;k<7;++k)if(std::abs(v[i][k]-hw[k])>std::abs(v[0][k]-hw[k])+0.005)worse=true;
        std::printf("%s  %s\n",out[i].c_str(),i==0?"reference":worse?"a row gets worse":"NO row worse");}
}
