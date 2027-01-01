cd /home/claude/footzone/3d/persos/filles
(python3 rendu.py /tmp/f A face,34,profil >/tmp/f.log 2>&1 || tail -8 /tmp/f.log; python3 rendu.py /tmp/f B face,34 >/tmp/f.log 2>&1 )& (python3 rendu.py /tmp/f C face,34,profil >/tmp/g.log 2>&1 || tail -8 /tmp/g.log;python3 rendu.py /tmp/f B profil >/tmp/f2.log 2>&1); wait;bash /home/claude/w/abc.sh
