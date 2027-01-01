cd /home/claude/footzone/3d/persos/groupe4; ECH=4 LG=720 timeout 580 python3 visages4.py calcul $@ 2>&1 | grep -v "^Fra\|^Sav" | tail -6; python3 -c "
import cv2,numpy as np,os,sys
L=[cv2.imread('/tmp/g4/%s.png'%c) for c in sys.argv[1:]]
if len(L)%2: L.append(L[0]*0)
cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))" $@
