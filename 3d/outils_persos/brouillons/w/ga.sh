cd /home/claude/footzone/3d/persos/filles
(python3 rendu_garcons.py /tmp/ga mehdi,ancien,karim $1 >/tmp/g1.log 2>&1||tail -6 /tmp/g1.log)& (python3 rendu_garcons.py /tmp/ga rayan,yanis,theo $1 >/tmp/g2.log 2>&1||tail -6 /tmp/g2.log); wait
python3 -c "
import cv2,numpy as np
f=lambda L:np.vstack([np.hstack([cv2.imread('/tmp/ga/%s_%s.png'%(c,v)) for v in('face','profil','colere','surprise')]) for c in L])
cv2.imwrite('/tmp/g1.jpg',f(('mehdi','rayan','ancien'))); cv2.imwrite('/tmp/g2.jpg',f(('yanis','karim','theo')))"
