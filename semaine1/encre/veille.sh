#!/bin/bash
# calcule tout, relance tout seul si le programme tombe
cd /tmp/studio/semaine1; D=/tmp/dr/v; rm -f $D/fait $D/FINI
(while [ ! -f $D/STYLEFINI ]; do PETIT=1080 python3 anim.py $D style >> /tmp/dr/style.log 2>&1; [ -f $D/FINI ] && touch $D/STYLEFINI; sleep 2; done) &
for essai in $(seq 30); do
 rm -f $D/job.json $D/fait; python3 anim.py $D city >> /tmp/dr/v.log 2>&1 & P=$!
 cp /tmp/dr/travail.json $D/job.tmp; mv $D/job.tmp $D/job.json
 while kill -0 $P 2>/dev/null; do [ -f $D/fait ] && break; sleep 3; done
 if [ -f $D/fait ]; then echo "FAIT $(cat $D/fait)" >> /tmp/dr/v.log; echo '{"fin":1}' > $D/job.json; sleep 3; kill $P 2>/dev/null; grep -q ERREUR $D/fait || { touch $D/FINI; break; }; cp $D/fait /tmp/dr/erreur_$essai; fi
 echo "RELANCE $essai $(date +%H:%M)" >> /tmp/dr/v.log; sleep 2
done
wait
