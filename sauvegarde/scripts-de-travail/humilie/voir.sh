#!/bin/bash
# voir.sh dossier largeur dessins sortie
cd /tmp/studio/3d; T0=$(date +%s)
timeout 400 python3 chute6.py $1 $2 $3 --ech ${5:-6} 2>&1 | grep -v "^Fra\|Saved\|^$" | tail -12; timeout 200 python3 chute6.py $1 style | tail -1; echo $(( $(date +%s)-T0 )) s
cd $1 && python3 -c "
import glob,sys;from PIL import Image
L=sorted(glob.glob('*.jpg'));o=Image.new('RGB',(360*len(L),640))
for i,f in enumerate(L):o.paste(Image.open(f).resize((360,640)),(360*i,0))
o.save('$4',quality=88)"
