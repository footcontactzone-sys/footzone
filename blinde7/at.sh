#!/bin/bash
# (re)lance l'atelier : at.sh [city|bus|int]
pgrep -f "anim.py /tmp/b7/at" >/dev/null && exit; rm -f /tmp/b7/at/job.json; cd /tmp/studio/semaine1; nohup setsid python3 anim.py /tmp/b7/at ${1:-city} > /tmp/b7/at.log 2>&1 &
sleep 1; for i in $(seq 60); do grep -q "^prêt" /tmp/b7/at.log && break; sleep 2; done; tail -1 /tmp/b7/at.log
