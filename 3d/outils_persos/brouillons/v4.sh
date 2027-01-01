cd /home/claude/footzone/3d/persos/groupe3; mkdir -p /tmp/g4; rm -f /tmp/v4_ok
while [ ! -f /tmp/ge_ok ]; do sleep 3; done
for c in fatou linh wei chloe mathis; do python3 voir3.py /tmp/g4/${c}_e.jpg 540 8 $c face q profil dos; done; touch /tmp/v4_ok
