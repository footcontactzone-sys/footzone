#!/bin/bash
cd /tmp/dr && python3 apres.py p_jambes d_vante d_98 d_genou d_non d_banc e_vante e_sur e_genou e_survet e_echauf e_sprint e_pont e_respect e_fin e_banc > apres.log 2>&1; touch /tmp/dr/RANGE
cd /tmp/studio/semaine1; python3 fins_fait.py e_banc 1.9 > /tmp/dr/f0.log 2>&1
python3 foule.py fait d_vante d_98 d_genou d_non e_vante e_sur e_genou e_survet e_echauf e_sprint e_fin > /tmp/dr/f1.log 2>&1; touch /tmp/dr/FOULE1
