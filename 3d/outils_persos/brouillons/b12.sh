cd /home/claude/footzone/3d/persos/groupe2
export SEUL=droit_face,fond_dos,droit_profil
for c in $1; do python3 test_bras.py calcul $c > /tmp/b12_$c.log 2>&1; done; echo fini > /tmp/b12_$2
