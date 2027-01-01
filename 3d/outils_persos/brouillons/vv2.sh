bash /tmp/vp2.sh; for i in $(seq 1 180); do [ -f /tmp/pb/fait ] && break; sleep 3; done; cat /tmp/pb/fait; echo; grep "PIED\|VERIF\|Error\|Trace" /tmp/pb_an.log | tail -12; python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/a.png',np.hstack([cv2.imread('/tmp/pb/vue_%s.jpg'%n)[:,:540] for n in('v_lever','v_volee')]))"
