cd /home/claude/footzone/3d; rm -f /tmp/m22/l_*
python3 decors/match22.py verif || { echo Error verif; exit; }
for k in 0 1 2 3 4; do python3 decors/match22.py couche $k 1 20; python3 decors/match22.py style1 $k; done
for f in /tmp/m22/l_*.exr; do n=$(basename $f .exr); python3 decors/match22.py loupe1 ${n#l_}; done
python3 decors/match22.py monte /tmp/blinde.png; echo FINI
