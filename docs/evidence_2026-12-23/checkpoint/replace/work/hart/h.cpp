// HART (MIT) on the real Rude Tube engine: healthy run and planted faults (argv via env FAULT)
#define HART_IMPLEMENTATION
#define HART_DECLARE_ALIASES_FOR_FLOAT
#include "hart.hpp"
#include "DspCore.h"
#include <memory>
#include <cstdlib>
HART_DECLARE_ALIASES_FOR_FLOAT;
static auto dsp(int skip=0){ auto e=std::make_shared<vdl_comp::Engine>(); auto rdy=std::make_shared<bool>(false); int f=std::getenv("FAULT")?atoi(std::getenv("FAULT")):0;
 return [=](const auto& in, auto& out){ if(!*rdy){ e->prepare(in.getSampleRateHz()); *rdy=true; }
  const int n=(int)in.getNumFrames(); float ctl[vdl_comp::kParamCount]; for(int i=0;i<vdl_comp::kParamCount;i++) ctl[i]=vdl_comp::kDefault[i];
  float* c[2]={out.getArrayOfWritePointers()[0],out.getArrayOfWritePointers()[1]}; for(int k=0;k<2;k++) for(int i=0;i<n;i++) c[k][i]=in[k][i];
  e->process(c,2,n,ctl,false); if(f==1&&n>5) c[0][5]=NAN; if(f==2) for(int i=0;i<n;i++) c[0][i]*=8.f; if(f==3) for(int k=0;k<2;k++) for(int i=0;i<n;i++) c[k][i]=-c[k][i]; }; }
HART_TEST("Rude Tube engine"){ for(double sr:{48000.,96000.}) for(size_t bs:{64,257})
 processAudioWith(dsp(),"engine").withInputSignal(SineWave(1000_Hz)).withSampleRate(sr).withBlockSize(bs).withDuration(200_ms).inStereo().expectTrue(NoNaNs()).expectTrue(NoInfinities()).expectTrue(PeaksBelow(6_dB)).expectTrue(PolarityPreserved()).process(); }
int main(int c,char**v){ HART_RUN_ALL_TESTS(c,v); }
