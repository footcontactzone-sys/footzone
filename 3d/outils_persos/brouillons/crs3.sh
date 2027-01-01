cd /home/claude/footzone/3d/persos/groupe2
while [ ! -f /tmp/crs2_fini ]; do sleep 2; done
python3 course2.py calcul moussa 17 13 4 > /tmp/crs3_a.log 2>&1
python3 course2.py calcul moussa 0 1 2 3 5 6 7 8 9 10 11 12 14 15 16 18 19 20 21 22 23 > /tmp/crs3_b.log 2>&1
echo fini > /tmp/crs3_fini
