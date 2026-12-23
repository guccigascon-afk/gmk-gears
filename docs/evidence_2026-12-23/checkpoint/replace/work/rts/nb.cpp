#define ANKERL_NANOBENCH_IMPLEMENT
#include "nanobench.h"
#include "DspCore.h"
#include <memory>
int main(){ auto e=std::make_unique<vdl_comp::Engine>(); e->prepare(48000); static float l[512],r[512]; float*c[]={l,r}; float v[vdl_comp::kParamCount]; for(int i=0;i<vdl_comp::kParamCount;i++)v[i]=vdl_comp::kDefault[i];
 ankerl::nanobench::Bench b; b.batch(512).unit("sample").epochs(21).minEpochIterations(20).performanceCounters(true);
 for(float a:{.01f,.7f}) b.run(a<.1f?"rude tube -40 dBFS":"rude tube -3 dBFS",[&]{ for(int i=0;i<512;i++) l[i]=r[i]=a*std::sin(.13f*i); e->process(c,2,512,v,false); }); }
