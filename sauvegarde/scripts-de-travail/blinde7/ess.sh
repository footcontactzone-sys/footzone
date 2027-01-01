cd /tmp/b7; python3 ess.py; cd /tmp/studio/semaine1; GARDE=1 timeout 200 python3 anim.py /tmp/b7/t2 style 2>&1 | grep -v Fra | tail -4; python3 -c "
import cv2,numpy as np,glob
L=sorted(glob.glob('/tmp/b7/t2/*_000.jpg'))
cv2.imwrite('/tmp/b7/v.jpg',np.hstack([cv2.resize(cv2.imread(k)[560:1500,160:920],None,fx=.95,fy=.95,interpolation=3) for k in L]))"
