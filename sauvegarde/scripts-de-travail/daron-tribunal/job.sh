#!/bin/bash
# job.sh 'plans json' w ech [attendre]
rm -f /tmp/dr/g/fait; n=$(grep -c "" /tmp/dr/g.log); echo "{\"plans\":[$1],\"w\":$2,\"ech\":$3,\"lumiere\":[-0.85,0.6,0.4],\"plus\":[\"/tmp/studio/semaine1/gestes_fins.py\",\"/tmp/studio/semaine1/gestes_parle.py\"]$5}" > /tmp/dr/g/job.json
[ "$4" ] && { for i in $(seq 140); do sleep 4; [ -f /tmp/dr/g/fait ] && break; done; tail -n +$((n+1)) /tmp/dr/g.log | grep -v "Saved\|^Fra" | tail -20; cat /tmp/dr/g/fait; }
