cd /home/claude/footzone/3d/persos/groupe5; python3 corps5.py calcul petit_frere 2>&1 | grep -v "render  \|^00:" | tail -12; ECH=5 LG=900 python3 visages5.py calcul petit_frere 2>&1 | grep -v render|tail -3; python3 -c "
import cv2,numpy as np
a=cv2.imread('/tmp/g5c/petit_frere.png')[400:1500,150:750];b=cv2.imread('/tmp/g5/petit_frere.png');b=cv2.resize(b,None,fx=.8,fy=.8);h=max(a.shape[0],b.shape[0]);p=lambda i:cv2.copyMakeBorder(i,0,h-i.shape[0],0,8,0);cv2.imwrite('/tmp/a.png',np.hstack([p(a),p(b)]))"
