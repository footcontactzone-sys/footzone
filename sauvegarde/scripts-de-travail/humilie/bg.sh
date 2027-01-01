#!/bin/bash
cd /tmp/studio/3d
python3 chute6.py /tmp/hum/hd/chute 720 $(echo a{0..12} | tr ' ' ',') --ech 14
