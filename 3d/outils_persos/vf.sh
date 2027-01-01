pkill -f "anim.py /tmp/pb"; rm -rf /tmp/pb; mkdir /tmp/pb; echo '{"plans":[{"plan":"v_lever","d":0.05,"images24":[0]},{"plan":"v_volee","d":0.05,"images24":[0]}],"w":1080,"ech":8,"plus":["/home/claude/footzone/essais/volee/plans_volee.py"]}' > /tmp/pb/job.json
cd /home/claude/footzone/semaine1; setsid nohup python3 anim.py /tmp/pb city > /tmp/pb_an.log 2>&1 < /dev/null &
for i in $(seq 1 150); do [ -f /tmp/pb/fait ] && break; sleep 3; done; cat /tmp/pb/fait; echo; pkill -f "anim.py /tmp/pb"; grep "VERIF\|Error" /tmp/pb_an.log | cut -c1-300; rm -rf /tmp/vol; cp -r /tmp/pb /tmp/vol; bash /tmp/sty.sh /tmp/vol; cd /home/claude/footzone/essais/volee; python3 compose.py /tmp/vol_s .
python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/a.png',np.hstack([cv2.imread('image-%s.png'%n) for n in('1-debut','2-volee')]))"
