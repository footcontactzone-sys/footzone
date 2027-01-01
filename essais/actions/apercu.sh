# apercu.sh plan… : brouillons rapides (début, fin) -> /tmp/act_vue.jpg
F=""; rm -rf /tmp/pa; mkdir /tmp/pa; cd /home/claude/footzone/semaine1; pkill -f "anim.py /tmp/pa"; setsid nohup python3 anim.py /tmp/pa city > /tmp/pa.log 2>&1 < /dev/null &
sleep 1; for p in $*; do rm -f /tmp/pa/fait; echo '{"plans":[{"plan":"x_'$p'","d":1.05,"vt":[0,1]}],"images24":[0,24],"vue":1,"taille":432,"ech":4,"oublie":["jordan","enzo","ibrahim","karim","sofiane","yanis","moussa","lucas","theo","rayan","bilal","ancien"],"plus":["/home/claude/footzone/essais/actions/plans_actions.py"]}' > /tmp/pa/t; mv /tmp/pa/t /tmp/pa/job.json; for i in $(seq 120); do [ -f /tmp/pa/fait ] && break; sleep 2; done; echo $p $(cat /tmp/pa/fait); done; pkill -f "anim.py /tmp/pa"; grep "VERIF\|Error" /tmp/pa.log | cut -c1-260
python3 - $* <<'P'
import cv2,numpy as np,sys,os
L=[cv2.imread('/tmp/pa/vue_x_%s.jpg'%n) for n in sys.argv[1:] if os.path.exists('/tmp/pa/vue_x_%s.jpg'%n)]; L=[i[:,:864] for i in L]
R=[np.hstack(L[i:i+4]+[L[0]*0]*(4-len(L[i:i+4]))) for i in range(0,len(L),4)]; i=np.vstack(R); cv2.imwrite('/tmp/act_vue.jpg',cv2.resize(i,None,fx=.6,fy=.6,interpolation=3))
P
