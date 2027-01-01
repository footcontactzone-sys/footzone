python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack([cv2.imread('/tmp/f/%s_%s.png'%(l,v)) for v in('face','34','profil')]) for l in 'ABC']))"
python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/z.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread('/tmp/f/%s_34.png'%l)[230:480,80:380],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),cv2.resize(cv2.imread('/tmp/f/%s_profil.png'%l)[230:480,60:310],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)]) for l in 'ABC']))"
