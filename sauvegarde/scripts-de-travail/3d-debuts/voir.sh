python3 $1 2>&1 | grep -E "^R|build|Error|error|line|File"
python3 -c "
import cv2,numpy as np
a=cv2.imread('/tmp/full.png');b=np.vstack([cv2.resize(cv2.imread('/tmp/f1.png'),(550,550)),cv2.resize(cv2.imread('/tmp/f2.png'),(550,550))]);cv2.imwrite('/tmp/c.jpg',np.hstack([a,b]))"
