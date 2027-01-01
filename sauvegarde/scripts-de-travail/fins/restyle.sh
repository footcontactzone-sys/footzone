#!/bin/bash
# restyle.sh PLAN_IMG : refait seulement le style
rm -f /tmp/fin/an/$1.jpg; touch /tmp/fin/an/FINI; cd /tmp/studio/semaine1; PETIT=1080 GARDE=1 timeout 150 python3 anim.py /tmp/fin/an style 2>&1 | tail -2; rm -f /tmp/fin/an/FINI
