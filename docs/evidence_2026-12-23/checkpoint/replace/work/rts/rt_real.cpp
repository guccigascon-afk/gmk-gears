// Real Rude Tube runtime under RTSan (clang>=20) or the base's rt_guard.h (g++), plus planted faults.
#ifdef GUARD
#define VDL_RT_GUARD_ONLY
#include "rt_guard.h"
#endif
#include "DspCore.h"
#include <mutex>
#include <cstdio>
#include <cstring>
#include <unistd.h>
#include <memory>
#ifdef GUARD
#define NB
#else
#define NB [[clang::nonblocking]]
#endif
static std::mutex mx; static void* volatile sink; static int fault=0;
static void run(vdl_comp::Engine& e,float* const* c,int n,const float* v,bool b) noexcept NB {
#ifdef GUARD
 armed=true;
#endif
 e.process(c,2,n,v,b);
 if(fault==1) sink=std::malloc(37); if(fault==2){mx.lock();mx.unlock();} if(fault==3){FILE*f=std::fopen("/dev/null","r");if(f)std::fclose(f);} if(fault==4) usleep(1); if(fault==5) sink=new int[4];
#ifdef GUARD
 armed=false;
#endif
}
int main(int a,char**v){ fault=a>1?atoi(v[1]):0; float ctl[vdl_comp::kParamCount]; for(int i=0;i<vdl_comp::kParamCount;i++) ctl[i]=vdl_comp::kDefault[i];
 static float l[8193],r[8193]; float* c[]={l,r}; double s=0; for(double sr:{44100.,48000.,96000.,192000.}){ auto e=std::make_unique<vdl_comp::Engine>(); e->prepare(sr); for(int n:{0,1,17,64,257,2048}) for(int p=0;p<4;p++){ for(int i=0;i<n;i++) l[i]=r[i]=.7f*std::sin(.03f*i); run(*e,c,n,ctl,p%2); if(n) s+=l[n-1]; } }
#ifdef GUARD
 printf("alloc=%lu free=%lu sum %g\n",allocations,frees,s); return allocations||frees;
#else
 printf("clean sum %g\n",s); return 0;
#endif
}
