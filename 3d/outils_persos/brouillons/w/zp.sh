python3 -c "
import cv2,numpy as np
z=lambda c:cv2.resize(cv2.imread('/tmp/ga/%s_profil.png'%c)[235:385,50:200],(600,600),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('/tmp/zp.jpg',np.vstack([np.hstack([z(c) for c in r]) for r in(('mehdi','rayan','ancien'),('yanis','karim','theo'))]))"
