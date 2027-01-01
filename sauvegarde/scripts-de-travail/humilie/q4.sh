#!/bin/bash
cd /tmp/studio/3d
sleep 5
while pgrep -f "q3.sh" >/dev/null; do sleep 2; done
python3 foule6.py /tmp/hum/hd/foule 720 --ech 10 --vote
