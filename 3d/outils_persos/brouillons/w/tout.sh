cd /home/claude/footzone/3d/persos
(for c in ines yanis theo; do python3 planche.py $c >/tmp/p_$c.log 2>&1; done) &
(python3 groupe.py groupe1.jpg 1080 >/tmp/g.log 2>&1; for c in ancien karim; do python3 planche.py $c >/tmp/p_$c.log 2>&1; done;  python3 silhouettes.py silhouettes.jpg >/tmp/s.log 2>&1) & wait; echo FINI
