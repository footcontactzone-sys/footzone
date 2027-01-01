#!/bin/bash
cd /tmp/studio/3d
while pgrep -f "foule6.py /tmp/hum/hd/foule" >/dev/null; do sleep 1; done
python3 neuf.py video5.py /tmp/hum/hd/drib 720 "[30,32,33,34,36,38,40,31,35,37,39,41]"
