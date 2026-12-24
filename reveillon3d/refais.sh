#!/bin/bash
# Recalcule des plans du réveillon avec les derniers persos, puis remonte la vidéo : bash refais.sh SORTIE.mp4 CITY.mp4 [w ech w_couv ech_couv]
# plans h0 à h7 (il salue, 14 à 17 s) et z0 (plan de fin = couverture) ; tous les autres dessins sont repris de 3d/pretes/reveillon-3d
set -u; ICI=$(cd "$(dirname "$0")" && pwd); OUT=$1; CITY=$2; W=${3:-720}; E=${4:-9}; WZ=${5:-1080}; EZ=${6:-14}; D=${DOSSIER:-/tmp/rv/ep}
rm -rf $D; mkdir -p $D; cp $ICI/../3d/pretes/reveillon-3d/*.jpg $D/; rm -f $D/h*.jpg $D/z0.jpg
python3 $ICI/salon.py $D --atelier > $D/log 2>&1 & S=$!
job(){ rm -f $D/fait; echo "$1" > $D/job.tmp; mv $D/job.tmp $D/job.json; while [ ! -f $D/fait ]; do sleep 1; kill -0 $S 2>/dev/null || { echo "ARRET INATTENDU"; tail -20 $D/log; exit 1; }; done; grep -q ERREUR $D/fait && { cat $D/fait; grep -A3 Error $D/log | tail -8; echo '{"fin":1}' > $D/job.json; exit 1; }; echo "ok $(date +%H:%M:%S)"; }
job "{\"plans\":[\"h0\",\"h1\",\"h2\",\"h3\",\"h4\",\"h5\",\"h6\",\"h7\"],\"w\":$W,\"ech\":$E}"
job "{\"plans\":[\"z0\"],\"w\":$WZ,\"ech\":$EZ}"
echo '{"fin":1}' > $D/job.json; wait $S; python3 $ICI/salon.py $D style | tail -1
[ "$OUT" = "-" ] || python3 $ICI/monte.py $OUT $D $CITY | tail -2
