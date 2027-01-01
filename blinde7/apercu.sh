#!/bin/bash
# vp.sh TAILLE 'plan d [vt]' … : aperçus
T=$1; shift; J=""; for a in "$@"; do set -- $a; J="$J{\"plan\":\"$1\",\"d\":$2,\"vt\":$3},"; done
rm -f /tmp/b7/at/fait; n=$(grep -c "" /tmp/b7/at.log); echo "{\"plans\":[${J%,}],\"vue\":1,\"taille\":$T,\"w\":810,\"plus\":[\"/tmp/b7/plans.py\"${PL}]${OUB}}" > /tmp/b7/at/job.json
for i in $(seq 145); do sleep 4; [ -f /tmp/b7/at/fait ] && break; pgrep -f "anim.py /tmp/b7/at" >/dev/null || break; done; tail -n +$((n+1)) /tmp/b7/at.log | grep -v "Saved\|^Fra\|VERIF.*ok$" | tail -${N:-14}; cat /tmp/b7/at/fait
