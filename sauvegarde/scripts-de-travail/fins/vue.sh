#!/bin/bash
# vue.sh JSON : lance un aperçu et attend
n=$(grep -c "" /tmp/fin/an.log); echo "$1" > /tmp/fin/an/job.json
for i in $(seq 65); do sleep 4; tail -n +$((n+1)) /tmp/fin/an.log | grep -q "^VUE\|Error\|^DESSIN\|^FAIT" && break; done; tail -n +$((n+1)) /tmp/fin/an.log | grep -v Saved | tail -${2:-14}
