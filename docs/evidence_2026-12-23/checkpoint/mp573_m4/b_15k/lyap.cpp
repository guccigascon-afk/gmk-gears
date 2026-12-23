#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
int main(int c, char** v) { const double fs = atof(v[1]), f = atof(v[2]), db = atof(v[3]), T = atof(v[4]), eps = c > 5 ? atof(v[5]) : 1e-9; double x = 0.5;
  gmkdk::Model a, b; a.prepare(*mp573::configs[0], fs, &x); b.prepare(*mp573::configs[0], fs, &x);
  const double A = 13.794 * pow(10, db / 20); const long N = long(T * fs), W = long(.05 * fs); double sd = 0, sy = 0;
  printf("fs %.0f f %.0f %+.1f dBFS null dB per 50 ms:", fs, f, db);
  for (long i = 0; i < N; ++i) { const double s = A * sin(2 * M_PI * f * i / fs), ya = a.process(s), yb = b.process(s * (1 + eps)); sd += (ya - yb) * (ya - yb); sy += ya * ya; if ((i + 1) % W == 0) { printf(" %.0f", 10 * log10(sd / sy + 1e-40)); sd = sy = 0; } }
  printf(" | fails %ld maxit %ld\n", long(a.fails), long(a.maxit)); }
