cd /home/claude/footzone/3d/persos/groupe2; mkdir -p /tmp/crs; rm -f /tmp/crs/mehdi*.png /tmp/crs/karim*.png /tmp/crs/kevin*.png /tmp/preuve_ok
for c in mehdi karim kevin; do python3 course2.py calcul $c 0 2 5 14 18 > /tmp/pr_$c.log 2>&1; done; touch /tmp/preuve_ok
