#include <cstdio>
#include <cmath>
#include <ctime>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <complex>
#include <memory>
#include <map>
#include <string>
#include <array>
#include <sstream>
#include "DspCore.h"
using namespace vdl_comp;
int main(int argc,char**argv){ double fs=48000; FILE*f=fopen(argv[1],"wb");
 struct S{double f,a;}; const S L[]={{1000,.01},{1000,.1},{1000,.316},{1000,1.0},{1000,2.0},{15000,.5},{100,.5},{5000,.7}};
 for(auto&c:L){ static Engine e; e.prepare(fs); float p[kParamCount]; for(int k=0;k<kParamCount;++k)p[k]=kDefault[k];
  float l[64],r[64]; float*ch[]{l,r}; double ph=0; std::vector<float> out; 
  for(int j=0;j<int(fs*0.5/64);++j){ for(int i=0;i<64;++i){l[i]=r[i]=c.a*float(std::sin(ph)); ph+=6.283185307179586*c.f/fs;} e.process(ch,2,64,p,false); for(int i=0;i<64;++i) out.push_back(l[i]); }
  fwrite(out.data(),4,out.size(),f);} fclose(f);}
