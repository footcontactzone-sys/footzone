cd /tmp/studio/blinde7 && python3 froid2d.py /tmp/b7/st /tmp/b7/fr && python3 images.py /tmp/b7/fr /tmp/b7/im && python3 -c "
import cv2,numpy as np,glob
q=[cv2.imread(x) for x in sorted(glob.glob('/tmp/b7/im/*.jpg'))]
cv2.imwrite('/tmp/b7/v.jpg',np.hstack([cv2.resize(x,(660,1173),interpolation=3) for x in q]))
h=lambda i:cv2.resize(i,(int(i.shape[1]*700/i.shape[0]),700),interpolation=2)
cv2.imwrite('/tmp/b7/z1.jpg',np.hstack([h(q[0][700:1140,0:620]),h(q[1][560:1100,0:1080])]))
cv2.imwrite('/tmp/b7/z3.jpg',np.hstack([h(q[2][520:1100,0:1080]),h(q[2][1060:1700,240:880])]))"
