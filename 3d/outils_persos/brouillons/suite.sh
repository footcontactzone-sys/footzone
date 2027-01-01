cd /home/claude/footzone/3d/persos/groupe3; rm -f /tmp/s17_ok /tmp/ge_ok
for r in 1 2; do N=12 python3 groupe17.py calcul$r 2300; done; python3 groupe17.py style groupe17.jpg; touch /tmp/s17_ok
cd ../..; rm -f /tmp/gestes/*.png; for g in marche arret regard telephone attente; do python3 gestes_mehdi.py calcul mehdi $g; done; python3 gestes_mehdi.py film mouvements/gestes_mehdi.mp4; touch /tmp/ge_ok
