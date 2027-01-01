#!/bin/bash
# Remet tout en place sur une machine neuve : bash 3d/outils_persos/preparer.sh   (dépôt attendu dans /home/claude/footzone, scripts copiés dans /tmp)
pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy pillow espeakng-loader librosa
[ -f /swapf ] || fallocate -l 8G /swapf; chmod 600 /swapf; mkswap /swapf; swapon /swapf; swapon
D=$(cd "$(dirname "$0")" && pwd); cp $D/*.sh $D/*.py $D/*.json /tmp/
