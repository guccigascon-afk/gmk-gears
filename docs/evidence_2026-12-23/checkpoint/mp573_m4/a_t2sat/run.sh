#!/bin/sh
# usage: run.sh <gmk.py> <mp573_gate> <sync_map copy with the T2_SAT under test> <Hz>
python3 -I "$1" dk thd "$2/netlist/MP573_R2.net" --models "$2/spice/models_dk.lib" --map "$3" --gnd GND,0V --set "SW4?10=HI,RLY1?=LO,SW1=LO,RLY2?=LO,RLY3?=LO,P2=0.12039" --rs 150 --load OUT_P,OUT_N=24k --in IN_P,IN_N --out OUT_P,OUT_N --f "$4" --levels 4,12,16
