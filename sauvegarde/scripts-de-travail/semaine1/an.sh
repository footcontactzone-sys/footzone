#!/bin/bash
# an.sh DOSSIER MODE : lance l'atelier animé
D=$1; mkdir -p $D; pkill -f "semaine1/anim.py $D $2"; sleep 1; rm -f $D/job.json $D/fait $D/FINI
nohup python3 /tmp/studio/semaine1/anim.py $D $2 > $D/log.txt 2>&1 &
