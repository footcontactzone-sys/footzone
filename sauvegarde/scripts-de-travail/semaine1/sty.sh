#!/bin/bash
# sty.sh DOSSIER [part] : style des dessins au fur et à mesure
cd /tmp/studio/3d; PETIT=810 nohup python3 ../semaine1/anim.py $1 style ${2:-0/1} > $1/style_${2:0:1}.txt 2>&1 &
