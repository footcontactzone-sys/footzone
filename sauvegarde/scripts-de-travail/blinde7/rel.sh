#!/bin/bash
# relance l'atelier d'essai (le mien)
echo '{"fin":1}' > /tmp/b7/at/job.json; sleep 3; pkill -f "anim.py /tmp/b7/at city"; rm -f /tmp/b7/at/job.json /tmp/b7/at/fait; cd /tmp/studio/semaine1; (setsid nohup python3 anim.py /tmp/b7/at city > /tmp/b7/at.log 2>&1 &); for i in $(seq 40); do sleep 1; grep -q "^prêt" /tmp/b7/at.log && break; done
