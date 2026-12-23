#!/bin/bash
# build one harness per math library. $1 = compiler
CXX=${1:-g++}; cd /tmp/claude-0/s/965460109556/scratchpad/replace/simd; D=../dl
F="-O3 -std=c++17 -g -march=haswell -maes -mpclmul -I$D/xtensor-stack_xsimd/include -I$D/google_highway -Isleefi/include -I$D/vectorclass_version2 -I$D/libeigen_eigen -Im"
for t in ${2:-0:hand 1:xsimd 2:hwy 3:sleef 4:eigen 5:mvec 6:hwyfast}; do ( $CXX $F -DTKM=${t%:*} hm.cpp -o x_${CXX}_${t#*:} -lmvec -lm ) 2>&1 | grep -E 'error|s$' | head -5 | sed "s/^/${t#*:} /"; done
