#include "mp573_dk.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
// writes the last <W> s of output as double, input 1st
int main(int c, char** v) { const double fs = atof(v[1]), f = atof(v[2]), db = atof(v[3]), T = atof(v[4]), W = atof(v[5]), eps = atof(v[6]); double x = 0.5;
  gmkdk::Model a; a.prepare(*mp573::configs[0], fs, &x); const double A = 13.794 * pow(10, db / 20) * (1 + eps); const long N = lround(T * fs), k = lround((T - W) * fs); FILE* o = fopen(v[7], "wb");
  for (long i = 0; i < N; ++i) { const double y = a.process(A * sin(2 * M_PI * f * i / fs)); if (i >= k) fwrite(&y, 8, 1, o); } fclose(o); fprintf(stderr, "fails %ld maxit %ld\n", long(a.fails), long(a.maxit)); }
