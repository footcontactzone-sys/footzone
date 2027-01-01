bash /home/claude/w/pr.sh; python3 -c "
import cv2,numpy as np
f=lambda v:cv2.imread('/tmp/pi/apres_ines_%s.png'%v)
cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack([f('face'),f('34'),f('gauche')]),np.hstack([f('droit'),f('enerve'),cv2.resize(f('gauche')[200:520,60:330],(540,640),interpolation=cv2.INTER_CUBIC)])]))"
