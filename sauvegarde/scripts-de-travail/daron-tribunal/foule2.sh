#!/bin/bash
cd /tmp/studio/semaine1; while ! grep -q "MASQUE p_jambes" /tmp/dr/m.log; do sleep 2; done
python3 foule.py fait p_jambes e_pont e_respect > /tmp/dr/f2.log 2>&1; touch /tmp/dr/FOULE2
