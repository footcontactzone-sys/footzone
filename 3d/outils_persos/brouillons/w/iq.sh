cd /home/claude/footzone/3d/persos/filles
(python3 rendu_ines.py /tmp/in neutre:face,34,profil >/tmp/i1.log 2>&1 || tail -6 /tmp/i1.log)& (python3 rendu_ines.py /tmp/in neutre:dos,droit,q2 >/tmp/i2.log 2>&1 || tail -6 /tmp/i2.log); wait
python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack([cv2.imread('/tmp/in/neutre_%s.png'%v) for v in r]) for r in(('face','34','profil'),('dos','droit','q2'))]))"
