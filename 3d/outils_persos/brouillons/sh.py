import cv2,numpy as np,sys
c=sys.argv[1]; L=[int(a) for a in sys.argv[3:]]; n=int(sys.argv[2]); F=[cv2.imread('/tmp/crs/%s%02d.png'%(c,i))[100:930] for i in L]; F+=[F[0]*0]*(-len(F)%n); cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]))
