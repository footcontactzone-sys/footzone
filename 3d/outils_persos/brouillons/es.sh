cd /home/claude/footzone/3d/persos/groupe4; V="$1"; shift; for c in $@; do python3 planches4.py essai $c /tmp/e_$c.jpg $V 2>&1 | grep "rror"; done; python3 -c "
import cv2,numpy as np,sys
L=[cv2.imread('/tmp/e_%s.jpg'%c) for c in sys.argv[1:]]; w=min(a.shape[1] for a in L); im=np.vstack([a[:,:w] for a in L]); k=min(1,2200/im.shape[1],2600/im.shape[0]); cv2.imwrite('/tmp/x.jpg',cv2.resize(im,None,fx=k,fy=k,interpolation=3))" $@
