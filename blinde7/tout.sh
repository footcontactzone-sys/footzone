#!/bin/bash
# tout.sh plans… : calcul 1080 et style
cd /tmp/b7; for q in "$@"; do rm -f at/${q}_*.{jpg,npz,pkl,exr} at/${q}_base.exr st/${q}_*; done; ./rendu.sh 1080 ${ECH:-8} "$@" | grep -v "FOND\|DESSIN"; for q in "$@"; do ln -sf /tmp/b7/at/${q}_base.exr /tmp/b7/at/${q}_000.npz /tmp/b7/at/${q}_000.pkl st/; done; python3 /tmp/studio/blinde7/sans_traits.py st/k_gele_000.pkl; cd /tmp/studio/semaine1; GARDE=1 python3 anim.py /tmp/b7/st style 2>&1 | grep "STYLE\|Error"
