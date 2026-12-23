// 2x up+down x 8 total: kit FIR chain (A at 48k<->96k, B, B) vs hiir polyphase IIR chain
#include "Transport.h"
#include "hiir/PolyphaseIir2Designer.h"
#include "hiir/Upsampler2xF64Sse2.h"
#include "hiir/Downsampler2xF64Sse2.h"
#include <chrono>
#include <cstdio>
#include <vector>
#include <complex>
#include <string>
using namespace std; const int N=48000;
struct Fir{ vdl::Up2<2*vdl::kAM+2,vdl::kAM> u{vdl::kAE}; vdl::Down2<2*vdl::kAM+2,vdl::kAM> d{vdl::kAE}; vdl::Up2<2*vdl::kBM+2,vdl::kBM> u2{vdl::kBE},u3{vdl::kBE}; vdl::Down2<2*vdl::kBM+2,vdl::kBM> d2{vdl::kBE},d3{vdl::kBE};
 template<class F> double tick(double x,F f){ float a[2],b[4],c[8]; u.process(float(x),a[0],a[1]); for(int i=0;i<2;++i)u2.process(a[i],b[2*i],b[2*i+1]); for(int i=0;i<4;++i)u3.process(b[i],c[2*i],c[2*i+1]); for(float&v:c)v=float(f(v)); for(int i=0;i<4;++i)b[i]=d3.process(c[2*i],c[2*i+1]); for(int i=0;i<2;++i)a[i]=d2.process(b[2*i],b[2*i+1]); return d.process(a[0],a[1]); } };
template<int A,int B,int C> struct Iir{ hiir::Upsampler2xF64Sse2<A> u; hiir::Upsampler2xF64Sse2<B> u2; hiir::Upsampler2xF64Sse2<C> u3; hiir::Downsampler2xF64Sse2<A> d; hiir::Downsampler2xF64Sse2<B> d2; hiir::Downsampler2xF64Sse2<C> d3;
 Iir(){ double c[16]; hiir::PolyphaseIir2Designer::compute_coefs_spec_order_tbw(c,A,0.0417); u.set_coefs(c);d.set_coefs(c); hiir::PolyphaseIir2Designer::compute_coefs_spec_order_tbw(c,B,0.27); u2.set_coefs(c);d2.set_coefs(c); hiir::PolyphaseIir2Designer::compute_coefs_spec_order_tbw(c,C,0.38); u3.set_coefs(c);d3.set_coefs(c); printf("hiir stopband design dB: %.1f %.1f %.1f\n",hiir::PolyphaseIir2Designer::compute_atten_from_order_tbw(A,0.0417),hiir::PolyphaseIir2Designer::compute_atten_from_order_tbw(B,0.27),hiir::PolyphaseIir2Designer::compute_atten_from_order_tbw(C,0.38)); }
 template<class F> double tick(double x,F f){ double a[2],b[4],c[8]; u.process_sample(a[0],a[1],x); for(int i=0;i<2;++i)u2.process_sample(b[2*i],b[2*i+1],a[i]); for(int i=0;i<4;++i)u3.process_sample(c[2*i],c[2*i+1],b[i]); for(double&v:c)v=f(v); for(int i=0;i<4;++i)b[i]=d3.process_sample(c+2*i); for(int i=0;i<2;++i)a[i]=d2.process_sample(b+2*i); return d.process_sample(a); } };
template<class S> void rep(const char*n){ auto id=[](double v){return v;}; static S s; vector<double> h(N); for(int i=0;i<N;++i)h[i]=s.tick(i==0,id); auto H=[&](double f){complex<double>z=0;for(int i=0;i<8000;++i)z+=h[i]*polar(1.0,-2*M_PI*f*i/48000);return z;}; double g[4],fr[4]={1000,18000,20000,21500}; for(int i=0;i<4;++i)g[i]=20*log10(abs(H(fr[i])));
 auto gd=[&](double f){return -arg(H(f+5)/H(f-5))/(2*M_PI*10)*48000;};
 static S t; double w=1e9,acc=0; for(int r=0;r<20;++r){auto a=chrono::steady_clock::now(); for(int i=0;i<N;++i)acc+=t.tick(sin(i*0.1),id); w=min(w,chrono::duration<double,nano>(chrono::steady_clock::now()-a).count()/N);} 
 // aliasing: tanh drive, 5007 Hz, strongest non-harmonic line below 20k
 static S q; const int M=48000; vector<double>y(M); for(int i=0;i<M+4800;++i){double v=q.tick(0.9*sin(2*M_PI*5007*i/48000.0),[](double v){return tanh(4*v);}); if(i>=4800)y[i-4800]=v;} double fund=0,al=0; for(int f=20;f<20000;++f){ complex<double>z=0; double c=2*cos(2*M_PI*f/48000.0),s1=0,s2=0; for(int i=0;i<M;++i){double s0=y[i]+c*s1-s2;s2=s1;s1=s0;} double p=sqrt(max(0.0,s1*s1+s2*s2-c*s1*s2)); if(f==5007)fund=p; if(f%5007)al=max(al,p);} 
 printf("%-22s gain 1k/18k/20k/21.5k dB %.3f %.3f %.3f %.3f | delay 1k %.1f 15k %.1f smp | %.0f ns/smp | worst alias %.1f dBc\n",n,g[0],g[1],g[2],g[3],gd(1000),gd(15000),w,20*log10(al/fund)); if(acc==1e300)puts(""); }
int main(){ rep<Fir>("kit FIR"); rep<Iir<10,4,3>>("hiir 10/4/3"); rep<Iir<12,5,4>>("hiir 12/5/4"); }
