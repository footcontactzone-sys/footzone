#!/bin/bash
# calc_d.sh LARGEUR ECH plans… : images fixes de dernier3d (c_visage c_banc c_fin) ; « vue » si ECH=0
W=$1; E=$2; shift 2; mkdir -p /tmp/d3/at; J=""; for a in "$@"; do J="$J{\"plan\":\"$a\",\"d\":0.3,\"images24\":[0],\"milieu\":false},"; rm -f /tmp/d3/at/${a}_*; done
pgrep -f "anim.py /tmp/d3/at" >/dev/null || { cd /tmp/studio/semaine1; rm -f /tmp/d3/at/job.json; nohup setsid python3 anim.py /tmp/d3/at city > /tmp/d3/at.log 2>&1 & for i in $(seq 60); do sleep 2; grep -q "^prêt" /tmp/d3/at.log && break; done; }
rm -f /tmp/d3/at/fait; L0=$(wc -l < /tmp/d3/at.log)
if [ "$E" = 0 ]; then X="\"vue\":1,\"taille\":$W,\"w\":810"; J=$(echo "$J" | sed 's/"images24":\[0\],"milieu":false/"vt":[0.0]/g'); else X="\"w\":$W,\"ech\":$E"; fi
echo "{\"plans\":[${J%,}],$X,\"plus\":[\"/tmp/studio/blinde7/plans_b7.py\",\"/tmp/studio/dernier3d/plans_d.py\"]}" > /tmp/d3/at/job.json
for i in $(seq 180); do sleep 3; [ -f /tmp/d3/at/fait ] && break; pgrep -f "anim.py /tmp/d3/at" >/dev/null || break; done; tail -n +$((L0+1)) /tmp/d3/at.log | grep -v "Saved\|^Fra" | tail -25; cat /tmp/d3/at/fait; ls -t /tmp/d3/at | head
