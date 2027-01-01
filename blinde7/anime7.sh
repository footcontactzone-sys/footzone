#!/bin/bash
# anime7.sh 'plan durée' … : tous les dessins, 24 par seconde, 1080 (atelier déjà lancé ; "suite" : reprend où il s'est arrêté). Tram : atelier bus
J=""; for a in "$@"; do set -- $a; J="$J{\"plan\":\"$1\",\"d\":$2,\"tout24\":1,\"milieu\":false},"; done; rm -f /tmp/b7/at/fait
if [[ $J == *a_tram* ]]; then PP='"/tmp/studio/blinde7/plans_b7t.py"'; else PP='"/tmp/b7/plans.py","/tmp/studio/blinde7/plans_couv.py","/tmp/studio/blinde7/plans_b7b.py","/tmp/studio/blinde7/plans_b7a.py"'; fi
echo "{\"plans\":[${J%,}],\"w\":1080,\"ech\":${ECH:-6},\"suite\":1,\"plus\":[$PP]}" > /tmp/b7/at/job.json
