#!/bin/bash
# attend la fin de l'intérieur puis calcule tout le city, groupe par groupe
while pgrep -f "semaine1/atelier.py" >/dev/null; do sleep 3; done
for g in '"r_fin"' '"m_joue","m_city","m_fin"' '"d_vante","d_echauf","d_sprint","d_genou","d_pont","d_fin"' '"a_card","a_dispute","a_enzo","a_fin"' '"c_groupe"'; do
 /tmp/s1/start.sh city; /tmp/s1/go.sh /tmp/s1/city "{\"plans\":[$g],\"w\":1080,\"ech\":8}" 2400 60 | grep -E "^ok|ERR|DESSIN|VERIF"
 echo '{"fin":1}' > /tmp/s1/city/job.json; sleep 4; pkill -f "semaine1/atelier.py /tmp/s1/city city"; PETIT=1080 /tmp/s1/st.sh city; echo "FAIT $g $(date +%H:%M)"
done
