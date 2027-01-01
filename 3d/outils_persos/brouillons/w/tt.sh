cd /home/claude/footzone/3d/persos/filles
(python3 trio.py /tmp/trio.jpg 900 >/tmp/t.log 2>&1||tail -5 /tmp/t.log)& (python3 test_yeux.py /tmp/ty mehdi,rayan >/tmp/y.log 2>&1||tail -5 /tmp/y.log); wait
python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/y.jpg',np.vstack([np.hstack([cv2.imread('/tmp/ty/%s_%s_%s.png'%(c,n,v)) for v in('face','34','profil')]) for c in('mehdi','rayan') for n in('actuel','test')]))"
