#!/bin/bash
# uso: mk.sh nome pdf linhaIni linhaFim zoom
n=$1; p=$2; a=$3; b=$4; z=${5:-4}
args=""
for ((l=a;l<=b;l++)); do args="$args $p:$l:1:2:$z $p:$l:2:2:$z"; done
python -I C:/Users/walbe/AppData/Local/Temp/claude/s/619990478028/scratchpad/crop.py _trabalho/img/liB_$n.png $args
