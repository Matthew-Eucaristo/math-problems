#!/bin/bash
n=$1; k=$2
for i in $(seq 0 $((k-1))); do (nauty-geng -c -d3 -D3 -q $n $i/$k | ./spec > out_${n}_$i.txt 2> err_${n}_$i.txt) & done
wait
