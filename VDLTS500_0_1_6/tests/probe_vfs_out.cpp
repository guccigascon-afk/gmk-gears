// Volts per digital full scale at the TS500 XLR output (10k load), derived from the circuit constants. audit-4b --vfs-out uses it.
// Build: g++ -O2 -std=c++17 -Isource tests/probe_vfs_out.cpp -o /tmp/vfs && /tmp/vfs
#include "DspCore.h"
#include <cstdio>
using namespace vdl;using namespace vdl::ts500;
int main(){static ClampBank b;b.build();RawBlock r;r.prepare(192000,b);
 const double gU3=1+R13/R12,sec=R43*kLoadAssumed/(R43+kLoadAssumed),t2=2*sec/(sec+kT2SecDcr+4*kT2PriDcr);
 std::printf("kVoltsPerFS %.6f g1b %.6f drive(0.5) %.6f gU3 %.6f headGain %.6f\n1/outNorm = %.4f V  (TP7 volts x2 per digital FS)\nT2 loaded ratio XLR/TP7 = %.6f (x2 open = 2)  -> V/FS at XLR = %.4f\n",kVoltsPerFS,r.g1b,driveGainFromPosition(0.5),gU3,r.headGain,1/r.outNorm,t2,t2/2/r.outNorm);}
