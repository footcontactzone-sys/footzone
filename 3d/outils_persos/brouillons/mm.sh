cd /tmp; for q in daron recruteur; do timeout 280 python3 mst.py $q /tmp/m_ap_$q.png 2>&1 | grep -B3 -A3 "Error"; done; python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/a.png',np.vstack([cv2.imread('/tmp/m_ap_daron.png'),cv2.imread('/tmp/m_ap_recruteur.png')]))"
