#!/bin/bash
# go.sh DOSSIER '{json}' : envoie un travail et attend la fin
D=$1; rm -f $D/fait; echo "$2" > $D/job.tmp; mv $D/job.tmp $D/job.json
for i in $(seq 1 ${3:-540}); do [ -f $D/fait ] && break; sleep 1; done; cat $D/fait; echo; tail -${4:-14} $D/log.txt
