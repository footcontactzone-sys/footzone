#!/bin/bash
# st.sh city|int noms… : style (PETIT=540 par défaut)
m=$1; shift; cd /tmp/s1/$m; PETIT=${PETIT:-540} python3 /tmp/studio/semaine1/atelier.py /tmp/s1/$m style "$@" 2>&1 | tail -6
