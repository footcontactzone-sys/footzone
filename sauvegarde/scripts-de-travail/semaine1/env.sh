#!/bin/bash
# env.sh DOSSIER '{json}' : envoie un travail sans attendre
rm -f $1/fait; echo "$2" > $1/job.tmp; mv $1/job.tmp $1/job.json
