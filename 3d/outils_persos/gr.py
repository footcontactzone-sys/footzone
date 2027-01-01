import cv2,numpy as np,sys
q=sys.argv[1]; n=int(sys.argv[2]); w=int(sys.argv[3]); L=[cv2.resize(cv2.imread('/tmp/pb/%s_%03d.jpg'%(q,int(i))),(w,w*16//9),interpolation=3) for i in sys.argv[4:]]
while len(L)%n: L.append(L[0]*0)
cv2.imwrite('/tmp/a.png',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
