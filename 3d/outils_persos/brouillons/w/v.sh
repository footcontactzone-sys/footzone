#!/bin/bash
# v.sh out args(2 persos x4 vues) -> /tmp/out.png en 2 rangées
cd /home/claude/footzone/3d/persos; o=$1; shift; python3 voir.py /tmp/$o.png "$@" >/tmp/$o.log 2>&1 || tail -5 /tmp/$o.log
python3 - $o $# <<'P'
import cv2,numpy as np,sys
i=cv2.imread('/tmp/%s.png'%sys.argv[1]); n=int(sys.argv[2]); w=i.shape[1]//n; cv2.imwrite('/tmp/%s.jpg'%sys.argv[1],np.vstack([i[:,k*w:k*w+w] for k in range(n)]))
P
