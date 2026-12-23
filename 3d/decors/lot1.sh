#!/bin/bash
# refait toutes les images du lot 1 (environ 10 minutes)
cd "$(dirname "$0")"
for q in vide blinde; do python3 city.py $q /tmp/l1_$q.jpg; done
python3 chemin.py vide /tmp/l1_chemin.jpg; python3 chemin.py arrivee /tmp/l1_arrivee.jpg
for q in main seul dos ballon bras; do python3 ../objets/objets.py $q /tmp/l1_$q.jpg; done
python3 planche.py
