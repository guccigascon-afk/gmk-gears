#include <vector>
#include <cstdio>
struct P{ std::vector<float> b; void process(float*x,int n) noexcept [[clang::nonblocking]] { 
#ifdef BAD
 { std::vector<float> t(n); x[0]+=t[0]; }
#endif
 for(int i=0;i<n;i++) x[i]*=0.5f; } };
int main(){ P p; float x[64]={1}; p.process(x,64); printf("%g done\n",x[0]); }
