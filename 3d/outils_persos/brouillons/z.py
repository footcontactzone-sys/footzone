import cv2,numpy as np,sys
L=[cv2.imread('/tmp/r1_%s.jpg'%q) for q in sys.argv[1].split()]; cv2.imwrite('/tmp/a.png',np.hstack([i for i in L if i is not None]))
