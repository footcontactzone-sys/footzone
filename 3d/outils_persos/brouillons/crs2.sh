cd /home/claude/footzone/3d/persos/groupe2
while [ ! -f /tmp/crs_fini ]; do sleep 2; done
python3 course2.py calcul enzo 1 2 3 9 10 11 14 15 22 23 > /tmp/crs2_enzo.log 2>&1
python3 course2.py calcul kevin > /tmp/crs2_kevin.log 2>&1
python3 course2.py calcul jordan > /tmp/crs2_jordan.log 2>&1
for c in enzo kevin lucas; do python3 planches2.py calcul $c > /tmp/crs2_p$c.log 2>&1; done
echo fini > /tmp/crs2_fini
