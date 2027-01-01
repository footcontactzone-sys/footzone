cd /home/claude/footzone/3d/persos/groupe2
for c in jordan kevin enzo lucas moussa; do python3 course2.py calcul $c > /tmp/crs_$c.log 2>&1; done
echo fini > /tmp/crs_fini
