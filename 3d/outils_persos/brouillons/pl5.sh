cd /home/claude/footzone/3d/persos/groupe3; rm -f /tmp/pl5_ok; while [ ! -f /tmp/pl4_ok ]; do sleep 3; done
python3 planches3.py calcul ibrahim dos pdos profil > /tmp/pl5.log 2>&1; python3 planches3.py planche ibrahim >> /tmp/pl5.log 2>&1; touch /tmp/pl5_ok
