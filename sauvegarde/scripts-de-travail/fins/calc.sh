#!/bin/bash
# calc.sh JSON FICHIER : lance un calcul et attend le dernier dessin
n=$(grep -c "" /tmp/fin/an.log); echo "$1" > /tmp/fin/an/job.json
for i in $(seq 110); do sleep 5; [ -f /tmp/fin/an/$2 ] && break; tail -n +$((n+1)) /tmp/fin/an.log | grep -q "Error" && break; done; tail -n +$((n+1)) /tmp/fin/an.log | grep -v Saved | tail -12
