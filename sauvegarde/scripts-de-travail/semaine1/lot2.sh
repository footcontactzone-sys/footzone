#!/bin/bash
while pgrep -f "s1/lot.sh" >/dev/null; do sleep 4; done
/tmp/s1/start.sh city; /tmp/s1/go.sh /tmp/s1/city '{"plans":["m_joue","a_vide","a_paix"],"w":1080,"ech":8}' 2400 60 | grep -E "^ok|ERR|DESSIN|VERIF"; echo '{"fin":1}' > /tmp/s1/city/job.json; sleep 4; pkill -f "semaine1/atelier.py /tmp/s1/city city"; PETIT=1080 /tmp/s1/st.sh city
/tmp/s1/start.sh int; /tmp/s1/go.sh /tmp/s1/int '{"plans":["k_crampons","c_allonge"],"w":1080,"ech":8}' 2400 60 | grep -E "^ok|ERR|DESSIN|VERIF"; echo '{"fin":1}' > /tmp/s1/int/job.json; sleep 4; PETIT=1080 /tmp/s1/st.sh int; echo FINI
