cd /home/claude/footzone/3d/persos/v2; python3 profils.py /tmp/pi ines face,34,gauche >/tmp/b.log 2>&1 & python3 profils.py /tmp/pi ines droit,enerve >/tmp/c.log 2>&1; wait; tail -qn1 /tmp/b.log /tmp/c.log
python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/x.jpg',np.hstack([cv2.imread('/tmp/pi/apres_ines_%s.png'%v) for v in('face','34','gauche','droit','enerve')]))"
