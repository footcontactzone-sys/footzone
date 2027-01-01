cd /home/claude/footzone/3d/persos/groupe3; rm -f /tmp/pl3_ok
for c in sofiane samira aminata ibrahim nassim; do rm -f /tmp/g3/${c}_*.png; python3 planches3.py calcul $c > /tmp/pl_$c.log 2>&1; python3 planches3.py planche $c >> /tmp/pl_$c.log 2>&1; done; touch /tmp/pl3_ok
