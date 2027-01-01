#!/bin/bash
# rendu.sh LARGEUR ECH 'plan' … : images fixes
W=$1; E=$2; shift 2; J=""; for a in "$@"; do J="$J{\"plan\":\"$a\",\"d\":0.3,\"images24\":[0],\"milieu\":false},"; done
rm -f /tmp/b7/at/fait; echo "{\"plans\":[${J%,}],\"w\":$W,\"ech\":$E,\"plus\":[\"/tmp/b7/plans.py\",\"/tmp/studio/blinde7/plans_couv.py\",\"/tmp/studio/blinde7/plans_b7b.py\"${PL}]}" > /tmp/b7/at/job.json
for i in $(seq 400); do sleep 4; [ -f /tmp/b7/at/fait ] && break; pgrep -f "anim.py /tmp/b7/at" >/dev/null || break; done; grep "FOND\|DESSIN\|VERIF\|Error" /tmp/b7/at.log | tail -9; cat /tmp/b7/at/fait
