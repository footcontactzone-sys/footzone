#!/bin/bash
# aperçu ou calcul du tram (atelier « bus ») : apercu_t.sh vue|1080
rm -f /tmp/b7/at/fait; if [ $1 = vue ]; then J='{"plans":[{"plan":"b_tram","d":0.2,"vt":[0]}],"vue":1,"taille":540,"w":810'; else J='{"plans":[{"plan":"b_tram","d":0.3,"images24":[0],"milieu":false}],"w":1080,"ech":8'; fi
echo "$J,\"plus\":[\"/tmp/studio/blinde7/plans_b7t.py\"]}" > /tmp/b7/at/job.json; for i in $(seq 140); do sleep 3; [ -f /tmp/b7/at/fait ] && break; pgrep -f "anim.py /tmp/b7/at" >/dev/null || break; done; grep "VERIF\|FOND\|DESSIN\|Error\|line" /tmp/b7/at.log | tail -5; cat /tmp/b7/at/fait
