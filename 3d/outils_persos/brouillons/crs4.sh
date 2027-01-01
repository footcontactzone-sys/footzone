cd /home/claude/footzone/3d/persos/groupe2
(python3 course2.py calcul moussa > /tmp/crs4_m.log 2>&1) &
python3 planche_coudes.py calcul mehdi,rayan,ancien,yanis,karim,theo,ines,enzo,kevin,lucas,moussa,jordan > /tmp/crs4_c.log 2>&1
python3 course2.py calcul lucas 12 13 14 15 16 17 18 19 20 21 22 23 > /tmp/crs4_l.log 2>&1
python3 planches2.py calcul moussa pied pdos situ > /tmp/crs4_p.log 2>&1
wait; echo fini > /tmp/crs4_fini
