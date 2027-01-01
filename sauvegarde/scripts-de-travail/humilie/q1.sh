#!/bin/bash
cd /tmp/studio/3d
while pgrep -f "chute6.py /tmp/hum/hd/chute" >/dev/null; do sleep 2; done
python3 neuf.py video5.py /tmp/hum/hd/drib 720 "range(18,42)"
python3 chute6.py /tmp/hum/hd/chute 720 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,d0 --ech 14
