cd /home/claude/footzone/3d/persos/groupe2
export SEUL=$2; python3 test_bras.py calcul $1 2>&1 | grep -A9 Trace | cut -c1-300
python3 - $1 $2 <<'P'
import cv2,numpy as np,sys
L=[cv2.imread('/tmp/tb/%s_%s.png'%(sys.argv[1],a)) for a in sys.argv[2].split(',')]; n=int(np.ceil(len(L)/2)) if len(L)>3 else len(L); L+=[L[-1]*0]*(-len(L)%n); cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
P
