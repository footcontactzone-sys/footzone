import sys; from voirt import *
L=[im(n)[640:1280,270:810] for n in sys.argv[1].split(',')]; cv2.imwrite('/tmp/z.jpg',np.hstack([cv2.resize(q,None,fx=1.25,fy=1.25,interpolation=cv2.INTER_CUBIC) for q in L]))
