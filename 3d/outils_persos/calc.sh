# calc.sh dossier job : calcul seul (garde les npz), dans /tmp/pb puis copié
V='/home/claude/footzone/3d/scenes/parle_essai.py'; pkill -f "anim.py /tmp/pb"; sleep 1; rm -rf /tmp/pb; mkdir /tmp/pb; echo "$2" | sed "s#PLUS#\"plus\":[\"$V\"]#" > /tmp/pb/job.json
cd /home/claude/footzone/semaine1; setsid nohup python3 anim.py /tmp/pb city > /tmp/pb_an.log 2>&1 < /dev/null &
while [ ! -f /tmp/pb/fait ] && ! grep -q "ERREUR\|Error" /tmp/pb_an.log; do sleep 3; done; cat /tmp/pb/fait; pkill -f "anim.py /tmp/pb"; rm -rf $1; cp -r /tmp/pb $1
