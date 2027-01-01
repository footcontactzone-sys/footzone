# rendu.sh plan… : images finales 1080 x 1920 (début et fin) -> /tmp/af/x_<plan>_000.jpg et _024.jpg
mkdir -p /tmp/af; cd /home/claude/footzone/semaine1; pkill -f "anim.py /tmp/af"; rm -f /tmp/af/FINI
setsid nohup python3 anim.py /tmp/af city > /tmp/af.log 2>&1 < /dev/null & 
for p in $*; do rm -f /tmp/af/fait /tmp/af/x_$p*; echo '{"plans":[{"plan":"x_'$p'","d":1.05,"images24":[0,24],"milieu":0}],"w":1080,"ech":8,"oublie":["jordan","enzo","sofiane","yanis","moussa","lucas","theo","rayan","bilal","ancien"],"plus":["/home/claude/footzone/essais/actions/plans_actions.py"]}' > /tmp/af/t; mv /tmp/af/t /tmp/af/job.json; while [ ! -f /tmp/af/fait ]; do sleep 2; done; echo $p $(cat /tmp/af/fait); done; pkill -f "anim.py /tmp/af city"
touch /tmp/af/FINI; PETIT=1080 GARDE=1 python3 anim.py /tmp/af style 0/1 > /tmp/af_s.log 2>&1; grep "VERIF\|Error" /tmp/af.log | grep -v ok | cut -c1-200; tail -3 /tmp/af_s.log; echo TERMINE
