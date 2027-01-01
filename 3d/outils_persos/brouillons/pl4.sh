cd /home/claude/footzone/3d/persos/groupe3; rm -f /tmp/pl4_ok; while [ ! -f /tmp/pl3_ok ]; do sleep 3; done
for c in sofiane samira aminata; do python3 planches3.py calcul $c pied pdos situ > /tmp/pl4_$c.log 2>&1; python3 planches3.py planche $c >> /tmp/pl4_$c.log 2>&1; done
N=6 python3 groupe17.py calcul 700 > /tmp/g17.log 2>&1; python3 groupe17.py style /tmp/g17_essai.jpg >> /tmp/g17.log 2>&1; touch /tmp/pl4_ok
