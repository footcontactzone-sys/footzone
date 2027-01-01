#!/bin/bash
# file.sh DOSSIER fichier.jsonl : envoie les travaux un par un
while read -r L; do [ -z "$L" ] && continue; rm -f $1/fait; echo "$L" > $1/job.tmp; mv $1/job.tmp $1/job.json; while [ ! -f $1/fait ]; do sleep 2; done; echo "$(date +%T) $(cat $1/fait) $(echo $L | cut -c1-80)" >> $1/file.log; done < $2
touch $1/file.fini
