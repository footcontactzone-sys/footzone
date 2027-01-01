cd /home/claude/footzone/3d/persos/groupe2; rm -f /tmp/crs/$1*.png; python3 course2.py calcul $1 > /tmp/run_$1.log 2>&1; echo fini > /tmp/run_$1
