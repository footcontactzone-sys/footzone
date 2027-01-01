#!/bin/bash
# vp.sh TAILLE 'plan d [vt]' … : aperçus des gros plans
T=$1; shift; J=""; for a in "$@"; do set -- $a; J="$J{\"plan\":\"$1\",\"d\":$2,\"vt\":$3},"; done
rm -f /tmp/fin/an/fait; n=$(grep -c "" /tmp/fin/an.log); echo "{\"plans\":[${J%,}],\"vue\":1,\"taille\":$T,\"w\":810,\"plus\":[\"/tmp/studio/semaine1/gestes_parle.py\"]}" > /tmp/fin/an/job.json
for i in $(seq 145); do sleep 4; [ -f /tmp/fin/an/fait ] && break; done; tail -n +$((n+1)) /tmp/fin/an.log | grep -v "Saved\|^Fra" | tail -30; cat /tmp/fin/an/fait
