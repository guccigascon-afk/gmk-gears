#!/bin/bash
# usage: br.sh VIN TAG [N]
VIN=$1; TAG=$2; NN=${3:-256}
P=/home/claude/work/rude/rude_tube_proj_n2
D=/tmp/n2/dsp_$TAG
rm -rf $D; mkdir -p $D; cp -r $P/dsp/source $D/source
cd $P
timeout 1500 python3 -I /home/claude/work/fix/wN2/gearmodkit/kit/tools/gmk.py dk bridge netlist/RUDETUBE_R5.net --models spice/models.lib --map sync_map.tsv --in IN_HOT,IN_COLD --out OUT_HOT,OUT_COLD --gnd 0V --outdir $D --name rudetube --os 2 --cut T1_SEC,V2_G_IN,OUT_POT_W --rs 150 --load OUT_HOT,OUT_COLD=10k --vfs-in 13.79 --vfs-out 13.79 --table-vin $VIN --table 2,3,$NN --table-fs 88200,96000,192000 --config "TR=SW_MODE=LO,SW_KSRC=LO,SW_PKA=LO,SW_PKB=LO,SW_OD=LO,SW_LPF=LO"
echo rc=$?
