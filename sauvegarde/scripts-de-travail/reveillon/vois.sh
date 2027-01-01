# vois.sh DOSSIER monde style + planche : bash vois.sh DOS SORTIE.jpg P2 J6 …
D=$1; O=$2; shift 2; python3 /tmp/studio/concours3d/atelier.py $D style > /dev/null 2>&1; python3 - "$D" "$O" "$@" <<'P'
import sys,cv2,numpy as np
D,O,*N=sys.argv[1:]; L=[cv2.resize(cv2.imread(D+'/%s.jpg'%n),(540,960),interpolation=cv2.INTER_AREA) for n in N]; r=[np.hstack(L[i:i+5]+[np.zeros_like(L[0])]*(min(5,len(L))-len(L[i:i+5]) if len(L)>5 or i else 0)) for i in range(0,len(L),5)]; cv2.imwrite(O,np.vstack(r))
P
