#!/bin/bash
# style1.sh plans… : style de l'image 000 de chaque plan, avec style7.py
touch /tmp/b7/st/FINI; for q in "$@"; do rm -f /tmp/b7/st/${q}_*; ln -sf /tmp/b7/at/${q}_base.exr /tmp/b7/at/${q}_000.npz /tmp/b7/at/${q}_000.pkl /tmp/b7/st/; done
GARDE=1 python3 /tmp/studio/blinde7/style7.py /tmp/b7/st 2>&1 | grep "STYLE\|Error\|error"
