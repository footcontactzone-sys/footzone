V='/home/claude/footzone/3d/scenes/parle_essai.py'
un(){ bash /tmp/go.sh "$1"; for i in $(seq 1 50); do grep -q "ERREUR\|Error" /tmp/pb_an.log /tmp/pb_st.log && break; [ -f /tmp/pb/$2 ] && break; sleep 5; done; sleep 2; grep -i "erreur\|Error" -B3 -A3 /tmp/pb_an.log /tmp/pb_st.log| tail; cp /tmp/pb/*.jpg /tmp/ret2/; }
rm -rf /tmp/ret2; mkdir /tmp/ret2
un "{\"plan\":\"p_gardien\",\"tout24\":1,\"images24\":[34,56,68],\"w\":1080,\"d\":4.2,\"voix\":\"/tmp/parle_gardien.json\",\"plus\":[\"$V\"]}" p_gardien_068.jpg
un "{\"plan\":\"p_parle\",\"tout24\":1,\"images24\":[30,66],\"w\":1080,\"d\":3.0,\"plus\":[\"$V\"]}" p_parle_066.jpg
pkill -f "anim.py /tmp/pb"
python3 - <<'E'
import cv2,numpy as np
L=[cv2.resize(cv2.imread('/tmp/ret2/'+n)[150:1350],(900,1000),interpolation=3) for n in('p_parle_030.jpg','p_parle_066.jpg','p_gardien_056.jpg','p_gardien_068.jpg')]
cv2.imwrite('/tmp/a.png',np.vstack([np.hstack(L[:2]),np.hstack(L[2:])]))
E
