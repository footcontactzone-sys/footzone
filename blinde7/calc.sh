#!/bin/bash
# calc.sh plans… : calcul 1080 puis style (style_b7.sh). L'atelier doit tourner : python3 anim.py /tmp/b7/at city
cd /tmp/b7; for q in "$@"; do rm -f at/${q}_*.{jpg,npz,pkl} at/${q}_base.exr st/${q}_*; done; ./rendu.sh 1080 ${ECH:-8} "$@"; /tmp/studio/blinde7/style_b7.sh "$@"
