// heapwatch.c: LD_PRELOAD; counts malloc/calloc/realloc/free whose call stack passes through given address ranges of a .so (HW_SO substring, HW_R="off:size,off:size")
#define _GNU_SOURCE
#include <dlfcn.h>
#include <execinfo.h>
#include <link.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static __thread int in; static unsigned long base, lo[4], hi[4], cnt[4][2]; static int nr=-1; extern void *__libc_malloc(size_t),*__libc_calloc(size_t,size_t),*__libc_realloc(void*,size_t); extern void __libc_free(void*);
static int cb(struct dl_phdr_info*i,size_t s,void*d){ if(i->dlpi_name&&strstr(i->dlpi_name,(char*)d)) base=i->dlpi_addr; return 0; }
static void hit(int f){ if(in) return; in=1; if(nr<0){ char*r=getenv("HW_R"); nr=0; while(r&&*r&&nr<4){ unsigned long z; lo[nr]=strtoul(r,&r,16); r++; z=strtoul(r,&r,16); hi[nr]=lo[nr]+z; nr++; if(*r) r++; } }
 if(!base) dl_iterate_phdr(cb,getenv("HW_SO")); if(base){ void*b[48]; int n=backtrace(b,48); for(int k=0;k<nr;k++) for(int j=0;j<n;j++){ unsigned long a=(unsigned long)b[j]-base; if(a>=lo[k]&&a<hi[k]){ __atomic_fetch_add(&cnt[k][f],1,5); break; } } } in=0; }
void*malloc(size_t n){ hit(0); return __libc_malloc(n);} void*calloc(size_t a,size_t n){ hit(0); return __libc_calloc(a,n);} void*realloc(void*p,size_t n){ hit(0); return __libc_realloc(p,n);} void free(void*p){ if(p) hit(1); __libc_free(p);}
__attribute__((destructor)) static void end(void){ in=1; for(int k=0;k<nr;k++) fprintf(stderr,"HEAPWATCH range %d: alloc %lu free %lu (library %s)\n",k,cnt[k][0],cnt[k][1],base?"seen":"NOT SEEN"); }
