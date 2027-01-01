#!/bin/bash
# start.sh city|int
mkdir -p /tmp/s1/$1; cd /tmp/s1/$1; pkill -f "semaine1/atelier.py /tmp/s1/$1 $1" ; sleep 1; rm -f job.json fait
nohup python3 /tmp/studio/semaine1/atelier.py /tmp/s1/$1 $1 > log.txt 2>&1 &
sleep 7; tail -2 /tmp/s1/$1/log.txt
