#!/bin/bash
# job2.sh 'plans json' w ech [plus]
D=/tmp/dr/h; rm -f $D/fait; n=$(grep -c "" /tmp/dr/h.log); echo "{\"plans\":[$1],\"w\":$2,\"ech\":$3,\"propres\":1,\"gros\":1.0,\"grain\":0.85,\"lumiere\":[-0.85,0.6,0.4],\"plus\":[\"/tmp/studio/semaine1/gestes_fins.py\",\"/tmp/studio/semaine1/gestes_parle.py\"]$4}" > $D/job.json
for i in $(seq 145); do sleep 4; [ -f $D/fait ] && break; done; tail -n +$((n+1)) /tmp/dr/h.log | grep -v "Saved\|^Fra\|VERIF.*ok$" | tail -20; cat $D/fait
