#!/bin/bash
# final.sh PLAN IMAGE DUREE : image en 1080 puis style
f=$(printf "%s_%03d" $1 $((2*$2))); rm -f /tmp/fin/an/$1_*; timeout 430 /tmp/fin/calc.sh "{\"plans\":[{\"plan\":\"$1\",\"d\":$3,\"images\":[$2],\"milieu\":0}],\"w\":1080,\"ech\":10}" $f.npz | tail -4; touch /tmp/fin/an/FINI; cd /tmp/studio/semaine1; PETIT=1080 GARDE=1 timeout 150 python3 anim.py /tmp/fin/an style 2>&1 | tail -1; rm -f /tmp/fin/an/FINI
