#!/bin/bash
# atelier du daron
mkdir -p /tmp/dr/h; echo '{"fin":1}' > /tmp/dr/h/job.json; sleep 2; rm -f /tmp/dr/h/job.json /tmp/dr/h/fait; cd /tmp/studio/semaine1; (setsid nohup python3 anim.py /tmp/dr/h city > /tmp/dr/h.log 2>&1 &); for i in $(seq 40); do sleep 1; grep -q "^prêt" /tmp/dr/h.log && break; done; tail -1 /tmp/dr/h.log
