#!/bin/bash
# calc.sh plans… : calcul 1080 puis style (style7.py). L'atelier doit tourner : at.sh city (ou bus pour b_tram, avec SEULT=1)
cd /tmp/b7; for q in "$@"; do rm -f at/${q}_*.{jpg,npz,pkl} at/${q}_base.exr st/${q}_*; done; ./rendu.sh 1080 ${ECH:-8} "$@"; /tmp/studio/blinde7/style1.sh "$@"
