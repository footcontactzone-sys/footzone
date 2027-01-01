import cv2,numpy as np,sys
c=sys.argv[1]; s=sys.argv[2] if len(sys.argv)>2 else ''
cv2.imwrite('/tmp/s.jpg',np.hstack([np.vstack([cv2.imread('/tmp/tb/%s_%s_%s%s.png'%(c,n,v,s)) for v in('face','profil','dos')]) for n in('tendu','droit','fond')]))
