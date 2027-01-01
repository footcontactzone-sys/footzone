cd /home/claude/footzone/3d/decors; python3 match.py brouillon /tmp/mb.jpg > /tmp/mb.log 2>&1
python3 city.py vide /tmp/mv.jpg > /tmp/mv.log 2>&1
cd ../objets; python3 objets.py main images/main.jpg > /tmp/om.log 2>&1
cd ../persos/groupe2; rm -f /tmp/crs/lucas*; ALLURE=trot python3 course2.py calcul lucas > /tmp/trot.log 2>&1; python3 course2.py calcul moussa 13 17 5 21 > /tmp/mou.log 2>&1; echo f > /tmp/t2_fini
