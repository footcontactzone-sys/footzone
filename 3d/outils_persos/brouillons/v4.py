import cv2,numpy as np,sys
L=[cv2.resize(cv2.imread('/tmp/g5/%s.png'%c),(1040,526)) for c in sys.argv[1:]]; L+=[L[0]*0] if len(L)%2 else []
cv2.imwrite('/tmp/a.png',np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))
